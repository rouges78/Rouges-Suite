<p align="center">
  <img src="assets/launcher-icon.png" width="112" alt="Rouges-Launcher">
</p>

<h1 align="center">Rouges Suite</h1>

<p align="center">
  <b>Small, fast apps for Windows.</b><br>
  Install one launcher, pick your apps, and they stay up to date by themselves.
</p>

<p align="center">
  <a href="https://github.com/rouges78/Rouges-Suite/releases/latest/download/RougesSetup.exe">
    <img src="https://img.shields.io/badge/Download-Rouges--Launcher-ff3b4a?style=for-the-badge&logo=windows&logoColor=white" height="44" alt="Download Rouges-Launcher">
  </a>
</p>
<p align="center"><sub>Windows 10 and 11 · English, Italiano, Español, Français, Deutsch, Português, Polski, 日本語</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/screenshot-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/screenshot-light.png">
    <img src="assets/screenshot-dark.png" width="900" alt="Rouges-Launcher: installed apps and apps to install">
  </picture>
</p>

## Get started

1. **Download** `RougesSetup.exe` with the button above.
2. **Open it.** The launcher installs itself and opens. No wizard, no admin rights.
3. **Pick your apps** and click **INSTALL**. That's it.

> [!TIP]
> **"Windows protected your PC"?** Windows shows this for programs from small independent developers it has not seen
> often. Click **More info → Run anyway**, once: the apps and every update then come through the launcher, which
> checks each file against the signed catalog. Or use the PowerShell command below, which shows no warning.

<details>
<summary><b>Prefer no warning at all?</b> Install from PowerShell</summary>

```powershell
irm https://raw.githubusercontent.com/rouges78/Rouges-Suite/main/install.ps1 | iex
```

It downloads the same `RougesSetup.exe`, checks its SHA-256 and runs it.
</details>

## The apps

| | App | |
|:-:|---|---|
| <img src="assets/icons/ftp.svg" width="40" alt=""> | **Rouges-FTP** | FTP, FTPS and SFTP file transfer: dual pane, parallel queue with resume, saved sites with passwords in the Windows Credential Manager, and sites imported from or exported to FileZilla. |
| <img src="assets/icons/mail.svg" width="40" alt=""> | **Rouges-LightMail** | Lightweight email: a fast, minimal desktop client. |
| <img src="assets/icons/browser.svg" width="40" alt=""> | **Rouges-Browser** | Light, tracker-free browsing: vertical tabs, spaces, a native tracker shield, split view. |
| <img src="assets/icons/futurenote.svg" width="40" alt=""> | **Rouges-FutureNote** | Text editor and notes: a session that is never lost, multi-cursor, fluid Markdown, local AI. |
| <img src="assets/icons/pdfking.svg" width="40" alt=""> | **Rouges-PDFKing** | PDF reader and editor: instant opening, a light table to reorder pages, OCR. |
| <img src="assets/icons/db.svg" width="40" alt=""> | **Rouges-DB** | Lightweight database client: PostgreSQL and SQLite, fast grid, safe edits with SQL review. |
| <img src="assets/icons/pc2pc.svg" width="40" alt=""> | **Rouges-Pc2Pc** | Lightweight remote desktop: ID and password, no account, hardware encoding at 60 FPS. |
| <img src="assets/icons/kalc.svg" width="40" alt=""> | **Rouges-Kalc+** | Tape calculator: an editable tape that recalculates as you type, exact calculations. |
| <img src="assets/icons/playvideo.svg" width="40" alt=""> | **Rouges-PlayVideo** | Video player: any format up to 4K HDR with hardware decoding, seek-bar previews, subtitles and A-B loop. |
| <img src="assets/icons/videoenhancer.svg" width="40" alt=""> | **Rouges-VideoEnhancer** | AI video upscaling and frame interpolation: Real-ESRGAN and RIFE on the GPU, a live before/after preview. |
| <img src="assets/icons/montage.svg" width="40" alt=""> | **Rouges-Montage** | Video editor: a magnetic timeline that turns into tracks with one key, editing from a script transcribed on your PC, node-based colour and export to several formats at once. |
| <img src="assets/icons/scanlan.svg" width="40" alt=""> | **Rouges-ScanLanPc** | LAN scanner and PC diagnostics: finds the devices on the network in seconds, recognises their role and audits Windows PCs: hardware, software to update and health. |
| <img src="assets/icons/snap.svg" width="40" alt=""> | **Rouges-Snap** | Screenshots, annotations and recording: capture a region, a window or the full screen with PrtSc and mark it up with arrows, text, numbered steps and pixelation; record the screen as MP4 or GIF. |
| <img src="assets/icons/optimizer.svg" width="40" alt=""> | **Rouges-Optimizer** | Batch image and texture optimizer: drop hundreds of images or whole folders and convert them in parallel on every CPU core to WebP, AVIF, JPEG or PNG, with power-of-two resizing and a before/after view. |
| <img src="assets/icons/mixer.svg" width="40" alt=""> | **Rouges-Mixer** | Per-app volume and quick device switch: volume and mute for every app, the default speakers, headphones or microphone in one click, audio profiles and global hotkeys, from the notification area. |
| <img src="assets/icons/twinfinder.svg" width="40" alt=""> | **Rouges-TwinFinder** | Duplicate files and orphan assets: finds bit-for-bit identical files with BLAKE3 on every core, even across several drives, and the textures, models and videos no project uses; frees space with the Recycle Bin or hardlinks. |
| <img src="assets/icons/unpack.svg" width="40" alt=""> | **Rouges-Unpack** | Archive extractor and compressor: opens ZIP, 7Z, RAR, TAR, GZ, ZST, XZ and BZ2 with no licence pop-ups, extracts without scattering files around, previews the tree and compresses to .zip or .tar.zst. |
| <img src="assets/icons/clipvault.svg" width="40" alt=""> | **Rouges-ClipVault** | Clipboard history and snippet vault: everything you copy, text, code, paths, colors and images, one shortcut away, with instant fuzzy search, text read in images and a vault of named snippets. |
| <img src="assets/icons/env.svg" width="40" alt=""> | **Rouges-Env** | Environment variables, PATH and links: edit user and system variables and the PATH one folder at a time, with broken entries and duplicates highlighted; create junctions and symlinks without mklink. |
| <img src="assets/icons/grid.svg" width="40" alt=""> | **Rouges-Grid** | Per-monitor grids and window workspaces: snap windows into zones with Shift + drag or from the keyboard, put every window back in its place in one click, and keep any window on top, see-through or borderless, from the notification area. |
| <img src="assets/icons/call.svg" width="40" alt=""> | **Rouges-Call** | Calls from PC to PC, up to 5 people: send a code and you are talking, with voice, screen sharing at 60 FPS, webcam, files and local recording going straight between the computers, no account and no server in the middle. |
| <img src="assets/icons/docuextract.svg" width="40" alt=""> | **Rouges-DocuExtract** | Data from Italian identity documents to CSV: reads identity cards, driving licences, passports and health cards from images and PDFs with OCR on your PC, shows the confidence of every field and exports to CSV or to the Alloggiati Web file. |
| <img src="assets/icons/ccard.svg" width="40" alt=""> | **Rouges-CCard** | Subscriptions and recurring charges: finds your subscriptions in CSV and PDF bank statements, sums them per month and per year, flags price increases and helps you cancel them, with a check on the next statements. All local and encrypted. |
| <img src="assets/icons/market.svg" width="40" alt=""> | **Rouges-Market** | Weekly radar of product and channel ideas: every week it reads YouTube, Reddit and Product Hunt, keeps the signals that stand out and asks the AI engine you choose, on your PC or in the cloud, for up to 5 concrete ideas with demand, competition and effort scores. |
| <img src="assets/icons/studiomok.svg" width="40" alt=""> | **Rouges-StudioMok** | AI images, 3D models and video on a node canvas: from a prompt or a picture to multi-views, props extracted one per node, 3D models and clips, with your own fal.ai, Google or OpenAI keys or locally with ComfyUI. Every file stays on your PC. |
| <img src="assets/icons/aveditor.svg" width="40" alt=""> | **Rouges-AVEditor** | AI video editing on your PC: paint a mask or track a subject, then repaint it, widen the frame, sharpen distant faces or give a speaker new lines with LTX-2.5, and outside the mask every pixel stays the original. MAGI-2 clips through Higgsfield with your own key, and Edit with AI from Rouges-Montage. |
| <img src="assets/icons/gameledger.svg" width="40" alt=""> | **Rouges-GameLedger** | Video game production, in the browser: design docs, assets, roadmap, sprints and bugs linked together, separated by project. |
| <img src="assets/icons/recoveryall.svg" width="40" alt=""> | **Rouges-RecoVeryAll** | Deleted file recovery: finds the deleted files still described in the $MFT of NTFS disks, with their original folder, tells how much of each is still intact (TRIM on SSDs included), previews them and recovers them to another disk, never writing to the one it scans. |
| <img src="assets/icons/mocap.svg" width="40" alt=""> | **Rouges-MoCap** | Motion capture and motion cleanup: opens BVH and SMPL-X / SMPL-H motions, shows them in 3D next to the video, stops feet and hands from sliding, and exports to BVH or GLB for Blender and Unreal Engine, also retargeted onto your own rig. Motion capture from a single video is on its way. |
| <img src="assets/icons/gamebook.svg" width="40" alt=""> | **Rouges-GamebookStudio** | Gamebooks and visual novels: write gamebooks with numbered paragraphs linked by choices, see the story as a map, give the reader a character sheet, play the book inside the app and export it to PDF, EPUB or playable HTML. |
| <img src="assets/icons/calen.svg" width="40" alt=""> | **Rouges-Calen** | Calendar with events, tasks, notes, reminders and anniversaries: month, week and agenda views, search, .ics import and export, and Windows notifications even when the window is closed. |

## Why a launcher

- **One click per app.** Install, open, update and uninstall each app from its card. Web apps, like
  Rouges-GameLedger, simply open in your browser: there is nothing to install.
- **Always up to date.** A new version shows up as **UPDATE**; the launcher updates itself too.
- **Clean.** Apps live in `%LOCALAPPDATA%\Rouges`, with a Start menu shortcut and a normal entry in
  *Settings → Apps → Installed apps*. No admin rights, no services, nothing running in the background.
- **Safe.** The app catalog is signed and every package is checked (see below).
- **Yours.** Eight languages and 11 themes, high contrast included.

## Security

The app catalog (`catalog.json`) is signed: the launcher accepts it only with a valid signature
(`catalog.json.sig`) and only if it is not older than the one it already has. Each package is installed only if its
SHA-256 matches the catalog, and only from `https://` addresses.

## Privacy

The launcher has no account, no telemetry, no ads and no analytics. It connects only to GitHub
(`raw.githubusercontent.com` and `github.com` releases) to read the catalog, download the apps and their pictures, and
check for updates; you can turn the automatic check off in Settings. Nothing about you or your PC is sent. Settings,
logs and downloaded pictures stay in `%APPDATA%\RougesLauncher\config`. **Report a problem** in Settings opens a GitHub
issue with only the launcher and Windows versions filled in; you choose what to add.

## Support the suite

The apps are free. If they save you time, you can buy me a coffee on Ko-fi: it keeps the suite going, and it tells
me the work is worth continuing. The launcher has the same link, **♥ SUPPORT**, next to its settings.

<a href="https://ko-fi.com/rouges78"><img src="https://img.shields.io/badge/Support_on-Ko--fi-ff5e5b?style=for-the-badge&logo=ko-fi&logoColor=white" height="36" alt="Support on Ko-fi"></a>

## Custom work

Every app in this suite is designed, written and released by one developer, most of them native Rust programs with a
[Slint](https://slint.dev) interface. Need a tool like these for your team or your business, or help with a Windows
desktop app in Rust? Get in touch through [GitHub](https://github.com/rouges78).

## Made with Slint

Rouges-Launcher, Rouges-FTP, Rouges-FutureNote, Rouges-PDFKing, Rouges-Pc2Pc, Rouges-Kalc+, Rouges-Snap, Rouges-Mixer,
Rouges-Unpack, Rouges-ClipVault, Rouges-Env, Rouges-Grid, Rouges-Call, Rouges-DocuExtract, Rouges-CCard and Rouges-Calen are built with
[Slint](https://slint.dev), used under the Slint Royalty-free License.

<a href="https://slint.dev"><img src="https://github.com/slint-ui/slint/raw/master/logo/MadeWithSlint-logo-whitebg.png" height="60" alt="Made with Slint"></a>
