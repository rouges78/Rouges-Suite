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

<!-- apps -->

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | App | |
|:-:|---|---|
| <img src="assets/icons/ftp.svg" width="48" alt=""> | **Rouges-FTP**<br><sub>v0.3.5 · 2026-12-26 · 9.4 MB</sub> | FTP, FTPS and SFTP file transfer: dual pane, parallel queue with resume, saved sites with passwords in the Windows Credential Manager, and sites imported from or exported to FileZilla. |
| <img src="assets/icons/mail.svg" width="48" alt=""> | **Rouges-LightMail**<br><sub>v0.2.22 · 2026-12-26 · 4.8 MB</sub> | Lightweight email: a fast, minimal desktop client. |
| <img src="assets/icons/browser.svg" width="48" alt=""> | **Rouges-Browser**<br><sub>v0.7.4 · 2026-12-26 · 4.6 MB</sub> | Light, tracker-free browsing: vertical tabs, spaces, a native tracker shield, split view. |
| <img src="assets/icons/futurenote.svg" width="48" alt=""> | **Rouges-FutureNote**<br><sub>v0.3.4 · 2026-12-21 · 8.9 MB</sub> | Text editor and notes: a session that is never lost, multi-cursor, fluid Markdown, local AI. |
| <img src="assets/icons/pdfking.svg" width="48" alt=""> | **Rouges-PDFKing**<br><sub>v0.1.22 · 2026-12-26 · 29 MB</sub> | PDF reader and editor: instant opening, a light table to reorder pages, OCR. |
| <img src="assets/icons/db.svg" width="48" alt=""> | **Rouges-DB**<br><sub>v0.2.6 · 2026-12-26 · 3.2 MB</sub> | Lightweight database client: PostgreSQL and SQLite, fast grid, safe edits with SQL review. |
| <img src="assets/icons/pc2pc.svg" width="48" alt=""> | **Rouges-Pc2Pc**<br><sub>v0.7.8 · 2026-12-21 · 13 MB</sub> | Lightweight remote desktop: ID and password, no account, hardware encoding at 60 FPS. |
| <img src="assets/icons/kalc.svg" width="48" alt=""> | **Rouges-Kalc+**<br><sub>v0.2.0 · 2026-12-17 · 7.5 MB</sub> | Tape calculator: an editable tape that recalculates as you type, exact calculations. |
| <img src="assets/icons/playvideo.svg" width="48" alt=""> | **Rouges-PlayVideo**<br><sub>v0.1.7 · 2026-11-28 · 47 MB</sub> | Video player: any format up to 4K HDR with hardware decoding, seek-bar previews, subtitles and A-B loop. |
| <img src="assets/icons/scanlan.svg" width="48" alt=""> | **Rouges-ScanLanPc**<br><sub>v0.2.15 · 2026-11-29 · 4.4 MB</sub> | LAN scanner and PC diagnostics: finds the devices on the network in seconds, recognises their role and audits Windows PCs: hardware, software to update and health. |
| <img src="assets/icons/videoenhancer.svg" width="48" alt=""> | **Rouges-VideoEnhancer**<br><sub>v0.1.8 · 2026-12-26 · 113 MB</sub> | AI video upscaling and frame interpolation: Real-ESRGAN and RIFE on the GPU, a live before/after preview. |
| <img src="assets/icons/montage.svg" width="48" alt=""> | **Rouges-Montage**<br><sub>v0.5.10 · 2026-12-26 · 90 MB</sub> | Video editor: a magnetic timeline that turns into tracks with one key, editing from a script transcribed on your PC, node-based colour and export to several formats at once. |
| <img src="assets/icons/snap.svg" width="48" alt=""> | **Rouges-Snap**<br><sub>v0.4.4 · 2026-12-24 · 7.9 MB</sub> | Screenshots, annotations and recording: capture a region, a window or the full screen with PrtSc and mark it up with arrows, text, numbered steps and pixelation; record the screen as MP4 or GIF. |
| <img src="assets/icons/optimizer.svg" width="48" alt=""> | **Rouges-Optimizer** `PREVIEW`<br><sub>v0.1.6 · 2026-12-16 · 12 MB</sub> | Batch image and texture optimizer: drop hundreds of images or whole folders and convert them in parallel on every CPU core to WebP, AVIF, JPEG or PNG, with power-of-two resizing and a before/after view. |
| <img src="assets/icons/mixer.svg" width="48" alt=""> | **Rouges-Mixer**<br><sub>v0.1.9 · 2026-12-18 · 5.5 MB</sub> | Per-app volume and quick device switch: volume and mute for every app, the default speakers, headphones or microphone in one click, audio profiles and global hotkeys, from the notification area. |
| <img src="assets/icons/twinfinder.svg" width="48" alt=""> | **Rouges-TwinFinder**<br><sub>v0.2.4 · 2026-12-26 · 3.0 MB</sub> | Duplicate files and orphan assets: finds bit-for-bit identical files with BLAKE3 on every core, even across several drives, and the textures, models and videos no project uses; frees space with the Recycle Bin or hardlinks. |
| <img src="assets/icons/unpack.svg" width="48" alt=""> | **Rouges-Unpack**<br><sub>v0.1.3 · 2026-12-10 · 9.1 MB</sub> | Archive extractor and compressor: opens ZIP, 7Z, RAR, TAR, GZ, ZST, XZ and BZ2 with no licence pop-ups, extracts without scattering files around, previews the tree and compresses to .zip or .tar.zst. |
| <img src="assets/icons/clipvault.svg" width="48" alt=""> | **Rouges-ClipVault**<br><sub>v0.1.10 · 2026-12-17 · 11 MB</sub> | Clipboard history and snippet vault: everything you copy, text, code, paths, colors and images, one shortcut away, with instant fuzzy search, text read in images and a vault of named snippets. |
| <img src="assets/icons/env.svg" width="48" alt=""> | **Rouges-Env**<br><sub>v0.1.2 · 2026-12-17 · 8.7 MB</sub> | Environment variables, PATH and links: edit user and system variables and the PATH one folder at a time, with broken entries and duplicates highlighted; create junctions and symlinks without mklink. |
| <img src="assets/icons/grid.svg" width="48" alt=""> | **Rouges-Grid**<br><sub>v0.2.2 · 2026-12-26 · 5.9 MB</sub> | Per-monitor grids and window workspaces: snap windows into zones with Shift + drag or from the keyboard, put every window back in its place in one click, and keep any window on top, see-through or borderless, from the notification area. |
| <img src="assets/icons/call.svg" width="48" alt=""> | **Rouges-Call**<br><sub>v0.6.13 · 2026-12-20 · 15 MB</sub> | Calls from PC to PC, up to 5 people: send a code and you are talking, with voice, screen sharing at 60 FPS, webcam, files and local recording going straight between the computers, no account and no server in the middle. |
| <img src="assets/icons/docuextract.svg" width="48" alt=""> | **Rouges-DocuExtract**<br><sub>v2.0.5 · 2026-12-26 · 43 MB</sub> | Data from Italian identity documents to CSV: reads identity cards, driving licences, passports and health cards from images and PDFs with OCR on your PC, shows the confidence of every field and exports to CSV or to the Alloggiati Web file. |
| <img src="assets/icons/ccard.svg" width="48" alt=""> | **Rouges-CCard**<br><sub>v0.2.4 · 2026-12-20 · 13 MB</sub> | Subscriptions and recurring charges: finds your subscriptions in CSV and PDF bank statements, sums them per month and per year, flags price increases and helps you cancel them, with a check on the next statements. All local and encrypted. |
| <img src="assets/icons/market.svg" width="48" alt=""> | **Rouges-Market**<br><sub>v0.1.2 · 2026-12-26 · 4.7 MB</sub> | Weekly radar of product and channel ideas: every week it reads YouTube, Reddit and Product Hunt, keeps the signals that stand out and asks the AI engine you choose, on your PC or in the cloud, for up to 5 concrete ideas with demand, competition and effort scores. |
| <img src="assets/icons/studiomok.svg" width="48" alt=""> | **Rouges-StudioMok**<br><sub>v0.1.5 · 2026-12-26 · 4.0 MB</sub> | AI images, 3D models and video on a node canvas: from a prompt or a picture to multi-views, props extracted one per node, 3D models and clips, with your own fal.ai, Google or OpenAI keys or locally with ComfyUI. Every file stays on your PC. |
| <img src="assets/icons/aveditor.svg" width="48" alt=""> | **Rouges-AVEditor**<br><sub>v0.1.1 · 2026-12-26 · 84 MB</sub> | AI video editing on your PC: paint a mask or track a subject, then repaint it, widen the frame, sharpen distant faces or give a speaker new lines with LTX-2.5, and outside the mask every pixel stays the original. MAGI-2 clips through Higgsfield with your own key, and Edit with AI from Rouges-Montage. |
| <img src="assets/icons/gameledger.svg" width="48" alt=""> | **Rouges-GameLedger**<br><sub>v0.1.4 · web</sub> | Video game production, in the browser: design docs, assets, roadmap, sprints and bugs linked together, separated by project. |
| <img src="assets/icons/recoveryall.svg" width="48" alt=""> | **Rouges-RecoVeryAll** `PREVIEW`<br><sub>v0.1.2 · 2026-12-12 · 2.2 MB</sub> | Deleted file recovery: finds the deleted files still described in the $MFT of NTFS disks, with their original folder, tells how much of each is still intact (TRIM on SSDs included), previews them and recovers them to another disk, never writing to the one it scans. |
| <img src="assets/icons/mocap.svg" width="48" alt=""> | **Rouges-MoCap**<br><sub>v0.1.2 · 2026-12-26 · 87 MB</sub> | Motion capture and motion cleanup: opens BVH and SMPL-X / SMPL-H motions, shows them in 3D next to the video, stops feet and hands from sliding, and exports to BVH or GLB for Blender and Unreal Engine, also retargeted onto your own rig. Motion capture from a single video is on its way. |
| <img src="assets/icons/gamebook.svg" width="48" alt=""> | **Rouges-GamebookStudio**<br><sub>v2.0.2 · 2026-12-26 · 3.5 MB</sub> | Gamebooks and visual novels: write gamebooks with numbered paragraphs linked by choices, see the story as a map, give the reader a character sheet, play the book inside the app and export it to PDF, EPUB or playable HTML. |
| <img src="assets/icons/calen.svg" width="48" alt=""> | **Rouges-Calen**<br><sub>v0.3.3 · 2026-12-24 · 11 MB</sub> | Calendar with events, tasks, notes, reminders and anniversaries: month, week and agenda views, search, .ics import and export, and Windows notifications even when the window is closed. |
| <img src="assets/app-icons/wallet-7041d35a.svg" width="48" alt=""> | **Rouges-Budget**<br><sub>v0.1.1 · 2026-12-29 · 12 MB</sub> | Personal and family finance, offline: accounts, budgets, savings and the balance expected for the next 90 days, from CSV bank statements. In Italian only. |

<!-- /apps -->

## Screenshots

<details>
<summary><b>See the apps in action</b></summary>

<!-- gallery -->

### Rouges-FTP

<p>
  <img src="assets/screenshots/ftp-1-d5802608.png" width="440" alt="Local and remote panes, with the transfer queue" title="Local and remote panes, with the transfer queue">
</p>

### Rouges-FutureNote

<p>
  <img src="assets/screenshots/futurenote-1-286da627.png" width="440" alt="A Markdown file open, with the drawer" title="A Markdown file open, with the drawer">
</p>

### Rouges-PDFKing

<p>
  <img src="assets/screenshots/pdfking-1-90ae1797.png" width="440" alt="A PDF in reading mode, with the page thumbnails" title="A PDF in reading mode, with the page thumbnails">
</p>

### Rouges-DB

<p>
  <img src="assets/screenshots/db-1-1f33e992.png" width="440" alt="The demo SQLite database and the query editor" title="The demo SQLite database and the query editor">
</p>

### Rouges-Pc2Pc

<p>
  <img src="assets/screenshots/pc2pc-1-05c3bb26.png" width="440" alt="ID and password of this PC, and the connection to another one" title="ID and password of this PC, and the connection to another one">
</p>

### Rouges-Kalc+

<p>
  <img src="assets/screenshots/kalc-1-ee737fbf.png" width="440" alt="Tape, Quick-Bar and keypad" title="Tape, Quick-Bar and keypad">
</p>

### Rouges-PlayVideo

<p>
  <img src="assets/screenshots/playvideo-1-ddf9a42b.png" width="440" alt="Start screen: drop a video or open a file" title="Start screen: drop a video or open a file">
</p>

### Rouges-ScanLanPc

<p>
  <img src="assets/screenshots/scanlan-1-26360bbe.png" width="440" alt="The device list, before the first scan" title="The device list, before the first scan">
</p>

### Rouges-VideoEnhancer

<p>
  <img src="assets/screenshots/videoenhancer-1-eee9e914.png" width="440" alt="AI model, scale and frame interpolation" title="AI model, scale and frame interpolation">
</p>

### Rouges-Montage

<p>
  <img src="assets/screenshots/montage-1-06155851.png" width="440" alt="The magnetic timeline" title="The magnetic timeline">
  <img src="assets/screenshots/montage-2-b16bbeaa.png" width="440" alt="Script with pauses and fillers to clean up" title="Script with pauses and fillers to clean up">
  <img src="assets/screenshots/montage-3-b2748dee.png" width="440" alt="Colour nodes on a clip" title="Colour nodes on a clip">
</p>

### Rouges-Snap

<p>
  <img src="assets/screenshots/snap-1-8dc60a52.png" width="440" alt="Capture, record and what happens after" title="Capture, record and what happens after">
</p>

### Rouges-Optimizer

<p>
  <img src="assets/screenshots/optimizer-1-2ff6384e.png" width="440" alt="A batch of photos and textures converted to WebP at power-of-two sizes, with the before/after crop" title="A batch of photos and textures converted to WebP at power-of-two sizes, with the before/after crop">
  <img src="assets/screenshots/optimizer-2-484c6ea5.png" width="440" alt="ABOUT: installed version and what&#x27;s new" title="ABOUT: installed version and what&#x27;s new">
</p>

### Rouges-Mixer

<p>
  <img src="assets/screenshots/mixer-1-7c1090c9.png" width="440" alt="Output and input devices, and the volume of each app" title="Output and input devices, and the volume of each app">
</p>

### Rouges-TwinFinder

<p>
  <img src="assets/screenshots/twinfinder-1-fff83212.png" width="440" alt="Groups of identical files: keep one copy, the others to the Recycle Bin or as hardlinks" title="Groups of identical files: keep one copy, the others to the Recycle Bin or as hardlinks">
  <img src="assets/screenshots/twinfinder-2-cfbc0b73.png" width="440" alt="Assets no project mentions, ready for the quarantine" title="Assets no project mentions, ready for the quarantine">
</p>

### Rouges-Unpack

<p>
  <img src="assets/screenshots/unpack-1-289618af.png" width="440" alt="An archive opened as a tree: tick what to extract and see what will be created" title="An archive opened as a tree: tick what to extract and see what will be created">
</p>

### Rouges-ClipVault

<p>
  <img src="assets/screenshots/clipvault-1-40e60c5f.png" width="440" alt="History with text, a color, a screenshot read by OCR and code" title="History with text, a color, a screenshot read by OCR and code">
</p>

### Rouges-Env

<p>
  <img src="assets/screenshots/env-1-b0bd6a2b.png" width="440" alt="The user PATH with missing folders, a duplicate and an empty entry, before APPLY" title="The user PATH with missing folders, a duplicate and an empty entry, before APPLY">
</p>

### Rouges-Grid

<p>
  <img src="assets/screenshots/grid-1-219e631f.png" width="440" alt="An ultrawide with 1 2 1 and a second monitor with main + stack" title="An ultrawide with 1 2 1 and a second monitor with main + stack">
  <img src="assets/screenshots/grid-2-0a5fbc39.png" width="440" alt="Workspaces with their hotkeys" title="Workspaces with their hotkeys">
</p>

### Rouges-Call

<p>
  <img src="assets/screenshots/call-1-c0b1083c.png" width="440" alt="A call of five, with a file offered to the call" title="A call of five, with a file offered to the call">
</p>

### Rouges-DocuExtract

<p>
  <img src="assets/screenshots/docuextract-1-a0de5052.png" width="440" alt="A page read: document type, fields with their confidence, picture and raw text" title="A page read: document type, fields with their confidence, picture and raw text">
</p>

### Rouges-CCard

<p>
  <img src="assets/screenshots/ccard-1-0563d068.png" width="440" alt="The overview: what your subscriptions cost per month, the next charges, a price increase and a cancellation confirmed" title="The overview: what your subscriptions cost per month, the next charges, a price increase and a cancellation confirmed">
  <img src="assets/screenshots/ccard-2-4dc0e58f.png" width="440" alt="A subscription: an Apple charge explained by the receipt found in the mailbox, and how to cancel it" title="A subscription: an Apple charge explained by the receipt found in the mailbox, and how to cancel it">
  <img src="assets/screenshots/ccard-3-6aaf9c6c.png" width="440" alt="After an import: new transactions, the ones already there, the subscriptions found and what to check" title="After an import: new transactions, the ones already there, the subscriptions found and what to check">
</p>

### Rouges-StudioMok

<p>
  <img src="assets/screenshots/studiomok-1-276da405.png" width="440" alt="The animated game character workflow in demo mode: background removed, low-poly 3D model, then skeleton and animations" title="The animated game character workflow in demo mode: background removed, low-poly 3D model, then skeleton and animations">
</p>

### Rouges-AVEditor

<p>
  <img src="assets/screenshots/aveditor-1-86e56838.png" width="440" alt="Repaint on a sci-fi corridor: the mask over the lamp and the prompt that changes it" title="Repaint on a sci-fi corridor: the mask over the lamp and the prompt that changes it">
</p>

### Rouges-RecoVeryAll

<p>
  <img src="assets/screenshots/recoveryall-1-54955f4f.png" width="440" alt="Deleted files with their original folder and condition, and the preview of a photo before recovering it" title="Deleted files with their original folder and condition, and the preview of a photo before recovering it">
</p>

### Rouges-MoCap

<p>
  <img src="assets/screenshots/mocap-1-3738af8c.png" width="440" alt="A walk in the 3D viewport, with the left foot held still by the contact lock and the foot contacts on the timeline" title="A walk in the 3D viewport, with the left foot held still by the contact lock and the foot contacts on the timeline">
</p>

### Rouges-GamebookStudio

<p>
  <img src="assets/screenshots/gamebook-1-bca5952b.png" width="440" alt="The editor: the paragraphs of the example book, the text, and the Choices panel with where each choice leads" title="The editor: the paragraphs of the example book, the text, and the Choices panel with where each choice leads">
</p>

### Rouges-Calen

<p>
  <img src="assets/screenshots/calen-1-9a2a91ff.png" width="440" alt="Month view with the day&#x27;s agenda on the side" title="Month view with the day&#x27;s agenda on the side">
  <img src="assets/screenshots/calen-2-8c423c5c.png" width="440" alt="New item: event, task, note, reminder or anniversary" title="New item: event, task, note, reminder or anniversary">
</p>

### Rouges-Budget

<p>
  <img src="assets/screenshots/budget-1-0e09edd0.png" width="440" alt="The overview: what you can spend, the month and the balance expected for the next 90 days" title="The overview: what you can spend, the month and the balance expected for the next 90 days">
  <img src="assets/screenshots/budget-2-bb310318.png" width="440" alt="The forecast: each dot is a payment you can drag to another date" title="The forecast: each dot is a payment you can drag to another date">
  <img src="assets/screenshots/budget-3-18e3c649.png" width="440" alt="The movements, with categories, split expenses and what the bank has confirmed" title="The movements, with categories, split expenses and what the bank has confirmed">
</p>

<!-- /gallery -->

</details>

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

<!-- slint -->Rouges-Launcher, Rouges-FTP, Rouges-FutureNote, Rouges-PDFKing, Rouges-Pc2Pc, Rouges-Kalc+, Rouges-Snap, Rouges-Mixer, Rouges-Unpack, Rouges-ClipVault, Rouges-Env, Rouges-Grid, Rouges-Call, Rouges-DocuExtract, Rouges-CCard, Rouges-Calen and Rouges-Budget<!-- /slint --> are built with
[Slint](https://slint.dev), used under the Slint Royalty-free License.

<a href="https://slint.dev"><img src="https://github.com/slint-ui/slint/raw/master/logo/MadeWithSlint-logo-whitebg.png" height="60" alt="Made with Slint"></a>
