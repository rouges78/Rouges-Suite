# Rouges-Launcher - one-command install, without the browser (so no SmartScreen warning):
#
#   irm https://raw.githubusercontent.com/rouges78/Rouges-Suite/main/install.ps1 | iex
#
# With apps too (ids from the catalog), either form:
#
#   & ([scriptblock]::Create((irm https://raw.githubusercontent.com/rouges78/Rouges-Suite/main/install.ps1))) -Apps pdfking,ftp
#   $env:ROUGES_APPS = 'pdfking,ftp'; irm https://raw.githubusercontent.com/rouges78/Rouges-Suite/main/install.ps1 | iex
#
# Reads the latest launcher from the catalog, downloads RougesSetup.exe, checks its size and SHA-256 and runs it:
# the launcher installs itself in %LOCALAPPDATA%\Rouges\Launcher and opens. The download shows its progress (BITS,
# through the system proxy); when something fails, the likely cause is shown with the direct download link.
# The catalog comes from the same repository as this script, so it is trusted as much as the script itself;
# its signature is checked by the launcher, which refuses a catalog that is not signed.
# (ASCII only: "irm | iex" does not always keep the encoding.)

param([string[]]$Apps = @())

$ErrorActionPreference = 'Stop'
if (-not $Apps -and $env:ROUGES_APPS) { $Apps = $env:ROUGES_APPS -split ',' }
$Apps = @($Apps | ForEach-Object { $_ -split ',' } | ForEach-Object { $_.Trim() } | Where-Object { $_ })
$ProgressPreference = 'SilentlyContinue'   # PowerShell 5's progress bar slows Invoke-WebRequest down a lot
$directLink = 'https://github.com/rouges78/Rouges-Suite/releases/latest/download/RougesSetup.exe'

# The likely cause of a failure, in plain words.
function Get-Cause($failure) {
    $e = $failure.Exception
    while ($e.InnerException -and -not ($e -is [Net.WebException])) { $e = $e.InnerException }
    $text = "$($failure.Exception.Message) $($e.Message)"
    $status = if ($e -is [Net.WebException]) { [string]$e.Status } else { '' }
    $code = 0
    if ($e -is [Net.WebException] -and $e.Response) { $code = [int]$e.Response.StatusCode }
    if ($status -eq 'NameResolutionFailure' -or $text -match 'remote name could not be resolved|No such host') {
        return 'The address could not be found: no internet connection, or the DNS does not answer.' }
    if ($status -match 'ProxyNameResolutionFailure' -or $code -eq 407 -or $text -match 'proxy') {
        return 'The proxy of this network refused the connection: it may need a sign-in, or block downloads.' }
    if ($status -match 'TrustFailure|SecureChannelFailure' -or $text -match 'SSL|TLS|secure channel|trust relationship') {
        return 'The secure connection failed: check the date and time of this PC; an antivirus that scans HTTPS or an old Windows can cause it too.' }
    if ($status -match 'ConnectFailure|Timeout|ConnectionClosed|ReceiveFailure' -or $text -match 'timed out|actively refused|unable to connect') {
        return 'The connection was blocked or timed out: a firewall or a web filter may block GitHub.' }
    if ($code -ge 400) { return "The server answered with error $code." }
    return $failure.Exception.Message
}

# RougesSetup.exe with a progress bar: BITS when it works here (it uses the system proxy), otherwise Invoke-WebRequest.
function Get-Setup([string]$url, [string]$file, [long]$bytes) {
    $mb = [math]::Round($bytes / 1MB, 1)
    if (Get-Command Start-BitsTransfer -ErrorAction SilentlyContinue) {
        try {
            $ProgressPreference = 'Continue'
            Start-BitsTransfer -Source $url -Destination $file -DisplayName 'Rouges-Launcher' -Description "RougesSetup.exe, $mb MB" -ErrorAction Stop
            return
        } catch { Remove-Item $file -Force -ErrorAction SilentlyContinue }
    }
    Write-Host "  $mb MB, without a progress bar: this can take a minute on a slow line."
    Invoke-WebRequest -Uri $url -OutFile $file -UseBasicParsing
}

try {
    $catalogUrl = 'https://raw.githubusercontent.com/rouges78/Rouges-Suite/main/catalog.json'
    $testing = $false
    if ($env:ROUGES_CATALOG) {
        # Tests only: a catalog served by this PC.
        $catalogUrl = $env:ROUGES_CATALOG
        $testing = $true
    }

    function Test-Address([string]$url) {
        $uri = $null
        if (-not [Uri]::TryCreate($url, [UriKind]::Absolute, [ref]$uri)) { return $false }
        if ($uri.Scheme -eq 'https') { return $true }
        # Plain http only for tests, and only from this PC.
        return $testing -and $uri.Scheme -eq 'http' -and ($uri.Host -eq '127.0.0.1' -or $uri.Host -eq 'localhost')
    }

    if (-not (Test-Address $catalogUrl)) { throw "Invalid catalog address: $catalogUrl" }
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

    Write-Host 'Rouges-Launcher: reading the catalog...'
    $catalog = Invoke-RestMethod -Uri $catalogUrl -UseBasicParsing
    $launcher = $catalog.launcher
    if (-not $launcher -or -not $launcher.url -or -not $launcher.sha256 -or -not $launcher.size) { throw 'The catalog does not list the launcher.' }
    if (-not (Test-Address $launcher.url)) { throw "Invalid launcher address: $($launcher.url)" }
    $version = [string]$launcher.version
    if ($version -notmatch '^\d+(\.\d+){1,3}$') { throw "Invalid launcher version: $version" }
    $size = [long]$launcher.size

    $setup = Join-Path $env:TEMP "RougesSetup-$version.exe"
    try {
        Write-Host "Downloading Rouges-Launcher $version..."
        Get-Setup $launcher.url $setup $size

        if ((Get-Item $setup).Length -ne $size) { throw 'The size does not match the catalog: install cancelled.' }
        $hash = (Get-FileHash -Path $setup -Algorithm SHA256).Hash
        if ($hash -ne $launcher.sha256.ToUpperInvariant()) { throw 'The SHA-256 does not match the catalog: install cancelled.' }

        Write-Host 'Installing...'
        $installed = Join-Path $env:LOCALAPPDATA 'Rouges\Launcher\RougesLauncher.exe'
        # Only the setup: "-Wait" would also wait for the launcher the setup opens at the end.
        $process = Start-Process -FilePath $setup -ArgumentList '--install' -PassThru
        $process.WaitForExit()
        # The setup reports its own errors in a window and always exits with 0: the installed launcher
        # must be this very file.
        $ok = $process.ExitCode -eq 0 -and (Test-Path $installed) -and (Get-FileHash -Path $installed -Algorithm SHA256).Hash -eq $hash
        if (-not $ok) { throw 'The setup did not finish: the launcher is not in its folder.' }
    } finally {
        Remove-Item $setup -Force -ErrorAction SilentlyContinue
    }
    Write-Host 'Done: Rouges-Launcher is in the Start menu and on the desktop.'

    # The setup has opened the launcher: each app is handed to it (it installs them, with their progress).
    foreach ($id in $Apps) {
        if ($id -notmatch '^[a-z0-9-]+$') { Write-Host "Skipped, not an app id: $id"; continue }
        if (-not ($catalog.apps | Where-Object { $_.id -eq $id })) { Write-Host "Skipped, not in the catalog: $id"; continue }
        Write-Host "Asking the launcher to install $id..."
        Start-Process -FilePath $installed -ArgumentList '--install-app', $id -Wait
    }
} catch {
    Write-Host ''
    Write-Host 'Rouges-Launcher was not installed.' -ForegroundColor Red
    Write-Host "  Cause: $(Get-Cause $_)" -ForegroundColor Red
    Write-Host "  You can download it from the browser instead: $directLink"
}
