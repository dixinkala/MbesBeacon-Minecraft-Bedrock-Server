# MbesBeacon

<div align="center">

**Minecraft Bedrock Edition Server Beacon — Minecraft Bedrock Server Manager**

[![GitHub stars](https://img.shields.io/github/stars/dixinkala/MbesBeacon-Minecraft-Bedrock-Server?style=for-the-badge&logo=github&color=yellow)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/dixinkala/MbesBeacon-Minecraft-Bedrock-Server?style=for-the-badge&logo=github&color=green)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/network/members)
[![GitHub release](https://img.shields.io/github/v/release/dixinkala/MbesBeacon-Minecraft-Bedrock-Server?style=for-the-badge&logo=github&color=blue)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/releases)
[![CI](https://img.shields.io/github/actions/workflow/status/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/actions/workflows/ci.yml)
[![CodeQL](https://img.shields.io/github/actions/workflow/status/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/codeql.yml?branch=main&style=for-the-badge&logo=github&logoColor=white&label=CodeQL)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/actions/workflows/codeql.yml)
[![GitHub license](https://img.shields.io/github/license/dixinkala/MbesBeacon-Minecraft-Bedrock-Server?style=for-the-badge&logo=opensourceinitiative&color=orange)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/blob/main/LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Windows](https://img.shields.io/badge/Windows-10/11-0078D6?style=for-the-badge&logo=windows&logoColor=white)](https://www.microsoft.com/windows)

**One-click Setup · GUI Management · Secure & Reliable · Out-of-the-box**

</div>

**Languages: [中文](README.md) | English**

---

MbesBeacon is a full-featured management tool for Minecraft Bedrock Edition dedicated servers (BDS), built on a "system tray + web management UI" hybrid architecture. It makes installing, configuring, and operating a Bedrock server simple and intuitive.

> ⭐ **If this project helps you, please give it a Star! Your support keeps me updating!**

---

## 📸 UI Preview

> First-run wizard · Set up your server in three steps

<p align="center">
  <img src="docs/screenshot_en.png" alt="MbesBeacon UI Preview (English)" width="680">
</p>

> Live demo (recorded from the real app · looping)

<p align="center">
  <img src="docs/demo.gif" alt="MbesBeacon Live Demo" width="480">
</p>

---

## ✨ Highlights

| 🚀 One-click Install | ⚙️ GUI Configuration | 🎮 Player Management | 💾 World Backup |
|------------|-------------|------------|------------|
| Automatic download of the official server, all historical versions supported | 17 common / 46 advanced config items with visual editing, config history rollback | Online player list, permission/kick/ban/allow-list | Manual/automatic backup, one-click restore, retention policy |

| 🌐 Remote Management | 🔌 NAT Traversal | 🧩 LeviLamina Mods | 🧵 Parallel Instances |
|------------|-------------|------------|------------|
| LAN access with password + session login | UPnP auto-mapping, built-in playit / frp | Loader + mods management (Windows) | Run several servers at once |

| 📊 Performance Monitor | 📝 Live Console | 🕐 Scheduled Tasks | 🔒 Secure & Reliable |
|------------|-------------|------------|------------|
| Real-time CPU/memory/player count monitoring | SSE real-time log push, command auto-completion | Scheduled restart/backup/announcement, automated ops | API Token auth, download integrity verification, audit log |

---

## 📖 Table of Contents

- [Quick Start](#quick-start)
- [What Problem Does This Solve](#what-problem-does-this-solve)
- [Main Features](#main-features)
- [System Requirements](#system-requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Full Manual (Wiki)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki)
- [Input / Output Examples](#input--output-examples)
- [Project Structure](#project-structure)
- [Security Features](#security-features)
- [Contributing](#contributing)
- [FAQ](#faq)
- [License](#license)

---

## 🚀 Quick Start

### Start your Minecraft Bedrock server in 3 steps

```bash
# 1. Download MbesBeacon.exe
# Get the latest version from the Releases page

# 2. Double-click to run
# The program automatically opens the browser management UI (http://127.0.0.1:19100)

# 3. Install the server with one click
# Choose an install directory → choose a version → start install → auto start
```

That's it! No command line, no manual configuration — your server is up in 3 minutes.

---

## What Problem Does This Solve

The official Minecraft Bedrock dedicated server (BDS) is distributed only as a ZIP archive, forcing users to do everything manually:

1. **Hard to download**: You have to find the download link for a specific version on the official site; historical versions are hard to get
2. **Tedious configuration**: You must edit the `server.properties` text file by hand, and unfamiliar users make mistakes easily
3. **Complex operations**: Starting/stopping the server and managing players require command-line commands
4. **No backup**: There is no built-in world backup mechanism; mistakes can lose your world saves
5. **No monitoring**: No way to see server status, CPU/memory usage, or online player count at a glance

**MbesBeacon turns all of the above into a graphical, automated experience.** You only need a browser to access the local management UI to manage the server across its entire lifecycle.

---

## Main Features

### Core Features (10 management modules)

| Module | Description |
|------|----------|
| **① Install Server** | One-click download and install of the official server; all historical stable and preview versions supported; custom download URL; auto-detects installed servers; **LAN remote management** (password + session) and **public access** (UPnP auto-mapping / built-in playit, frp) |
| **② Server Config** | Graphical editing of `server.properties`, 17 common items; advanced mode edits all 46; config history rollback; numeric range validation |
| **③ Server Console** | SSE real-time log push (latency <300ms); start/stop/restart; command auto-completion; command history; log search/export/clear |
| **④ Player Management** | Online player list; permissions (visitor/member/operator); kick/ban; allow-list management; blacklist management; IP ban |
| **⑤ World Management** | Multi-world switching; world rename/copy/delete; world import/export (ZIP); world info display |
| **⑥ World Backup** | Manual backup; automatic backup (before delete/update); backup list management; one-click restore; retention policy (10 by default) |
| **⑦ Performance Monitor** | Real-time CPU/memory usage; online player count; running status; auto-refresh (5s); operation audit log |
| **⑧ Pack Management** | List resource/behavior packs (name/version/enabled state); enable/disable (writes to the active world config and registers in known-pack list, restart to apply); import .zip/.mcpack packs; delete packs (type DELETE to confirm); **LeviLamina** loader and mods management (Windows) |
| **⑨ Scheduled Tasks** | Scheduled server restart; scheduled world backup; scheduled announcements; task enable/disable/delete; catch-up execution |
| **⑩ Usage Help** | Built-in quick reference (start, UI & shortcuts, feature summary, FAQ); full manual on the [GitHub Wiki](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki) |

### Special Features

- **Bilingual UI (i18n)**: Detects the system language on first launch (Chinese system → Chinese UI, anything else → English UI); the language button in the header switches anytime and the choice is remembered; tray menu, balloon notifications and tooltip follow the chosen language
- **System tray integration**: Runs in the background; right-click menu for quick actions (open manager / start / stop / exit) with menu and balloon text following the UI language; the tray tooltip shows live server state (running / stopped)
- **Multiple themes**: 10 preset themes (Minecraft dark, grass green, redstone red, diamond blue, etc.) + custom accent colors
- **Parallel instances**: each server directory gets its own process and console, so several instances can run at once; the top "Instance" selector switches the active one and every page follows it
- **Server version update detection**: Auto-detects new server versions, one-click update (with automatic world backup)
- **App update detection**: Auto-detects new MbesBeacon releases, manual check supported, distinct from server updates
- **Download integrity verification**: ZIP integrity + self-hosted manifest SHA1 (falls back to SHA256 TOFU when unavailable) + official-release version check + signature check (WinVerifyTrust on Windows / ELF header on Linux) + file size check
- **Resumable downloads**: HTTP Range support, resume after interruption
- **Crash auto-restart**: Automatically restarts the server after an unexpected crash, exponential backoff + max retry count
- **Port conflict detection**: Automatically checks whether the target port is in use before starting

---

## System Requirements

| Item | Requirement |
|------|------|
| **OS** | Windows 10 / Windows 11 or Ubuntu 20.04+ (Linux) |
| **Memory** | 4GB or more recommended (the server needs it) |
| **Disk space** | At least 1200MB free (auto-checked during install; aborts if insufficient); 2GB+ recommended (downloaded ZIP, extraction staging, previous version) |
| **Network** | Internet needed for the first install; same Wi-Fi for LAN play |
| **Python** | Windows: 3.10+ only needed for development; the released EXE needs no Python. Linux: 3.10+ required to run from source |

### Key differences between Windows and Linux

See [Wiki 01 Install & update](docs/wiki/en-01-install-update.md) for the full comparison.

| Item | Windows | Linux |
|------|---------|-------|
| How it runs | `MbesBeacon.exe`, no install (bundles Python) | `python run.py` (Python 3.10+ and dependencies) |
| Server binary | `bedrock_server.exe` | `bedrock_server` (set to `chmod 700` during install) |
| Data directory | `%APPDATA%\MbesBeacon` | `$XDG_DATA_HOME/MbesBeacon`, defaulting to `~/.local/share/MbesBeacon` |
| System tray | Native Win32 tray, always available | Needs a desktop session plus `pystray`/`Pillow`, skipped when missing |
| Server verification | PE signature (WinVerifyTrust) | ELF header check (official Linux builds are unsigned) |
| LeviLamina loader | Supported (Windows x64) | Not supported |
| App update | Downloads and replaces the EXE directly | Releases ship the Windows EXE only; update the source manually |

---

## Installation

### Method 1: Run the EXE directly (Windows, recommended)

1. Download `MbesBeacon.exe`
2. Double-click to run. The program will automatically:
   - Create a system tray icon
   - Start the HTTP management server on local `127.0.0.1:19100`
   - Open the browser management UI
3. On first launch an interactive 3-step wizard appears:
   - Step 1: Choose an install directory
   - Step 2: Choose a server version
   - Step 3: Start the install
4. The server starts automatically after installation

> Each Release also ships `MbesBeacon.exe.sha256`. After downloading, compare it with `Get-FileHash .\MbesBeacon.exe -Algorithm SHA256` (Windows) or `sha256sum MbesBeacon.exe` (Linux).

> **Note**: On first run Windows SmartScreen may warn "Windows protected your PC". Click "More info" → "Run anyway". This is an open-source local tool that runs only on your machine and uploads nothing.

### Method 2: Run from source (Windows / Linux)

```bash
# Clone the repository
git clone <repository-url>
cd MbesBeacon-Minecraft-Bedrock-Server

# Install dependencies
pip install -r requirements.txt

# Run the program
python run.py
```

### Method 3: Linux (Ubuntu) specifics

```bash
# 1. System deps (optional: system tray needs a desktop session + pystray)
sudo apt install python3 python3-pip
pip install -r requirements.txt
pip install pystray pillow   # optional: enables the tray icon (skipped automatically on headless servers)

# 2. Run (checks deps and opens the browser automatically)
python run.py
```

- **Data directory**: user data lives in `~/.local/share/MbesBeacon/` (Windows: `%APPDATA%\MbesBeacon\`)
- **Server executable**: `bedrock_server` on Linux (no extension); exec permission is set automatically after extraction
- **Headless servers (no desktop)**: the program still runs; only the tray icon is auto-disabled; the Web UI keeps working
- **Firewall**: with `ufw`, allow `19132/udp`: `sudo ufw allow 19132/udp`
- **Find your IP**: run `hostname -I` or `ip addr`

### Method 4: Build the EXE yourself (Windows)

```bash
# Install PyInstaller
pip install pyinstaller

# Build (optionally set a certificate password for signing)
# The certificate is read from %USERPROFILE%\.mbesbeacon\certs\MbesBeacon.pfx
# (outside the repo; keep it in an encrypted folder). You can also point
# $env:MBES_CERT_PATH at it; otherwise it falls back to the repo root.
# set CERT_PASS=your_password
python -m PyInstaller --noconfirm --clean BedrockServerManager.spec

# The build output is at dist/MbesBeacon.exe
# You can also run .\build.ps1; it writes MbesBeacon.exe.sha256 next to the EXE
# CI: configure repo secrets MBES_CERT_PFX_BASE64 (Base64 PFX) and MBES_CERT_PASS to sign Release builds automatically
```

---

## Usage

> The full manual (parameter boundaries, failure handling, troubleshooting) lives in the
> **[GitHub Wiki](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki)**
> (source files in [`docs/wiki/`](docs/wiki/README.md)); the in-app "⑩ Help" tab keeps only a quick reference.

### Quick Start

1. **Launch**: Double-click `MbesBeacon.exe`; the browser opens the management UI automatically (`http://127.0.0.1:19100`)
2. **Install a server**: On the "① Install Server" page, choose a version and install directory, click "Download & Install"
3. **Configure**: On the "② Server Config" page, edit server name, port, max players, etc., click "Save Config"
4. **Start**: On the "③ Server Console" page, click "Start Server" and check the log to confirm startup
5. **Play**: use `127.0.0.1:19132` on the same machine; other devices/friends need the **LAN IP** of the host (e.g. `192.168.1.10:19132`, shown on the Performance page or via `ipconfig`/`hostname -I`)

### Switching the UI Language

- On first launch the program detects the system language: Chinese system → Chinese UI, any other language → English UI
- Click the language button in the header (shows "English" in the Chinese UI, "中文" in the English UI) to switch anytime
- The chosen language is remembered for the next launch
- The language choice also applies to the system tray: right-click menu, balloon notifications and the tray tooltip are shown in the same language

### System Tray

After launch, the program minimizes to the system tray:

- **Left-click the icon**: Open the management UI
- **Right-click the icon**: Show the menu (language matches the UI language)
  - Open management UI
  - Start server / Stop server (switches dynamically by state)
  - Exit program

> **Tip**: Closing the browser page does not stop the server; reopen the UI from the tray icon anytime.

### Parallel Instances

- On startup the program automatically scans common locations for installed servers (Windows: Desktop, Documents, Downloads, and C/D/E drives; Linux: common directories under the user's home)
- The top "Instance" dropdown lists registered folders: `●` running / `○` stopped / `✓` active / `:port`
- "➕ Add current folder" registers the current directory; "▶ Start / ■ Stop" act on the selected instance, and **several instances can run at the same time**
- Switching the active instance re-points config / worlds / backups / packs / console to it; it does not stop the others
- Each instance uses its own `server.properties` port; one UDP port cannot be bound twice

### Player Management

On the "④ Player Management" page:

- **Online players**: Click "Refresh Player List"; for each player you can set permissions, kick, or blacklist
- **Allow-list**: Type a player name to add; only effective when `allow-list` is enabled in config
- **Blacklist**: Shows banned players; you can pardon or add manually
- **IP ban**: Ban by IP address to handle players who harass by switching accounts

### World Backup

On the "⑥ World Backup" page:

- **Back up now**: Manually back up the current worlds folder
- **Restore**: Pick a historical backup to restore; the server stops and the current world is backed up first
- **Automatic backup**: Triggered automatically before deleting/updating the server
- **Backup location**: The `_worlds_backups` folder next to the server directory

---

## Input / Output Examples

### Example 1: Installing a server

**Input**:
- Install directory: `D:\MinecraftServer`
- Version: `1.21.0.03` (stable)
- Option: auto-start the server after install

**Output** (sample install log, Chinese UI; the actual download source and hash depend on the request):
```
>>> Starting Minecraft Bedrock Server installation
Specified version: 1.21.0.03
Trying download source: Official API
Download URL: https://www.minecraft.net/bedrockdedicatedserver/bin-win/bedrock-server-1.21.0.03.zip
Download complete (source: Official API): bedrock-server-1.21.0.03.zip (85.3 MB)
Version 1.21.0.03 confirmed as an official release (current stable: 1.21.0.03)
Download integrity check passed (size: 85.3 MB, SHA256: a1b2c3d4...)
Extracting to staging dir: D:\MinecraftServer\.install_staging\extracted
Extraction complete
✔ Server installation complete! Version 1.21.0.03
  Server program: D:\MinecraftServer\bedrock_server.exe
>>> Auto-starting server...
```

### Example 2: Server console output

**Input**: Type the `list` command in the console and press Enter

**Output** (server log):
```
[10:35:20] [INFO] Starting Server
[10:35:21] [INFO] Loading properties
[10:35:21] [INFO] Default game type: SURVIVAL
[10:35:22] [INFO] Starting Minecraft server on 0.0.0.0:19132
[10:35:23] [INFO] IPv4 supported, port: 19132
[10:35:23] [INFO] IPv6 supported, port: 19133
[10:35:24] [INFO] Server started.
> list
[10:36:15] [INFO] There are 2/10 players online:
[10:36:15] [INFO] - Steve
[10:36:15] [INFO] - Alex
```

### Example 3: Player management

**Input**: On the "④ Player Management" page, click "Set Permission" on online player "Steve" → choose "Operator"

**Output**:
- Console log: `[10:40:00] [INFO] Steve has been made an operator`
- Player card permission display updates to: `Operator (operator)`
- Audit log entry (JSON line format in `audit.log` in the server directory):
  `{"time": "2026-09-03 10:40:00", "action": "PLAYER_PERMISSION", "detail": "Steve operator"}`

### Example 4: World backup

**Input**: Click "Back Up Now" on the "⑥ World Backup" page

**Output** (console log):
```
[System] World save auto-backed up to: D:\_worlds_backups\MyServer_worlds_20260903_104500
```

The backup list shows (keeps the latest 10 by default):

| Backup name | Time | Size | Actions |
|----------|------|------|----------|
| MyServer_worlds_20260903_104500 | 2026-09-03 10:45 | 12.5 MB | Restore / Delete |
| MyServer_worlds_20260902_203000 | 2026-09-02 20:30 | 12.3 MB | Restore / Delete |

### Example 5: API calls (advanced users)

**Request**: Get server status
```bash
curl -H "X-API-Token: <your-token>" http://127.0.0.1:19100/api/status
```

**Response** (JSON):
```json
{
  "app": "mbesbeacon",
  "title": "MbesBeacon",
  "version": "1.0.27",
  "server_dir": "D:\\MinecraftServer",
  "installed": true,
  "installed_version": "1.21.0.03",
  "server_running": true,
  "install": {
    "busy": false,
    "phase": "",
    "percent": 0,
    "text": "",
    "log": [],
    "done": false,
    "error": ""
  },
  "latest": null,
  "detected_servers": ["D:\\MinecraftServer"]
}
```

---

## Project Structure

```
MbesBeacon-Minecraft-Bedrock-Server/
├── bedrock_server_manager/     # Main source package
│   ├── __init__.py
│   ├── main.py                 # Program entry, single-instance check, HTTP server startup
│   ├── app_context.py          # AppContext application context (global state management)
│   ├── app_update.py           # App update detection
│   ├── constants.py            # Platform/path/command constants (data file names live in config.py)
│   ├── server.py               # ServerProcess, server process management
│   ├── console.py              # ConsoleBuffer, console log buffer
│   ├── install.py              # Download, install, version detection
│   ├── config.py               # server.properties read/write, settings management
│   ├── players.py              # Player management, ban, allow-list
│   ├── packs.py                # Resource/behavior pack management
│   ├── worlds.py               # World management, save import/export
│   ├── backup.py               # Backup/restore/delete
│   ├── performance.py          # Performance monitoring (CPU/memory/players)
│   ├── scheduler.py            # Scheduled task scheduling
│   ├── security.py             # Security validation, audit log
│   ├── verify.py               # Download integrity verification (ZIP/SHA1/SHA256/PE signature)
│   ├── tray.py                 # System tray icon
│   ├── ratelimit.py            # API rate limiting
│   ├── commands.py             # Command auto-completion
│   ├── remote.py               # Remote management (password hash, sessions, rate limit, host allowlist)
│   ├── upnp.py                 # UPnP IGD client (automatic port mapping)
│   ├── tunnel.py               # External tunnel clients (playit/ngrok/frp/custom)
│   ├── builtin_tunnel.py       # Built-in tunnels (download and supervise playit/frpc)
│   ├── levilamina.py           # LeviLamina loader and mods management
│   ├── version_sources.py      # Manifest chain (self-hosted manifest -> built-in snapshot)
│   ├── versioning.py           # Version parsing and ordering (single source of truth)
│   ├── builtin_versions.py     # Built-in version snapshot (offline fallback)
│   ├── state.py                # Lazy proxies to AppContext (backward compatible)
│   ├── utils.py                # Utility functions
│   ├── app_logger.py           # Application logging
│   ├── assets/                 # Packaged assets (tray icons .ico / .png)
│   └── web/
│       ├── __init__.py
│       ├── handler.py          # HTTP request handling
│       ├── app.py              # AppContext application context (web layer)
│       ├── route_decorator.py  # Route decorator
│       ├── index.html          # Front-end single page (HTML/CSS/JS)
│       └── routes/             # Route modules
│           ├── __init__.py
│           ├── get_routes.py   # GET routes
│           ├── post_extra.py   # POST routes (extended)
│           ├── misc.py         # Misc routes (exit, theme, etc.)
│           ├── console.py      # Console routes
│           ├── server.py       # Server routes
│           ├── worlds.py       # World management routes
│           ├── backups.py      # Backup management routes
│           ├── packs.py        # Pack management routes
│           ├── commands.py     # Command routes
│           ├── players.py      # Player management routes
│           └── config.py       # Config management routes
├── tests/                      # Test suite (pytest unit/integration/E2E + frontend node:test; count grows over time)
│   ├── __init__.py
│   ├── test_unit.py            # Unit tests (config/players/backup/install/utils)
│   ├── test_integration.py     # Integration tests (module cooperation, state sync)
│   ├── test_e2e.py             # End-to-end tests (full flow simulation)
│   ├── test_routes.py          # Route tests (registration, auth, 404, dangerous endpoints)
│   ├── test_scheduler_tray.py  # Scheduled task / tray tests
│   ├── test_crash_restart.py   # Crash restart tests (exponential backoff, max retries)
│   ├── test_app_context.py     # AppContext tests (singleton, state management)
│   ├── test_app_logger.py      # App log tests
│   ├── test_browse_dir.py      # Browse directory / server selection tests
│   ├── test_console.py         # Console tests (log buffer, SSE stream)
│   ├── test_install_staging.py # Install staging, version validation, world import isolation
│   ├── test_commands_completion.py # Command completion, dangerous-command consistency
│   ├── test_p2_hardening.py    # Rate limit, audit rotation, mutex, health
│   ├── test_p2_data_guards.py  # Pack overwrite, schedule time, restore rollback
│   ├── test_review_round3.py   # Review regressions: concurrent atomic writes, PE signature, audit generations
│   ├── test_review_round4.py   # Review round 5: scheduler state isolation, restart dir, port precheck, audit coverage
│   ├── test_gates_coverage.py # Install integrity gate + scheduler loop (previously 0 coverage)
│   ├── test_review_round3_tail.py # Official version list, exact signer lookup, stale-file pruning scope
│   ├── test_p3_regression.py   # P3 gate regression tests
│   ├── test_packs.py           # Pack management tests (resource/behavior pack enable/disable, import/delete)
│   ├── test_performance.py     # Performance monitoring tests
│   ├── test_ratelimit.py       # Rate limit tests (token bucket)
│   ├── test_review_fixes.py    # Full review fix regression tests
│   ├── test_security.py        # Security tests (command validation, API token generation)
│   ├── test_verify.py          # Verification tests (SHA1, SHA256, file size, ZIP integrity)
│   ├── test_worlds_export.py   # World save export tests
│   ├── test_modules.py         # Module tests (world management, commands, app log)
│   ├── test_version_sources.py # Version manifest chain and built-in snapshot
│   ├── test_remote.py          # Remote management (password/session/limit/host)
│   ├── test_upnp.py            # UPnP client (fake gateway add/query/delete)
│   ├── test_tunnel.py          # External tunnel client (address/command/lifecycle)
│   ├── test_builtin_tunnel.py  # Built-in tunnels (downloads/extraction/playit/frp)
│   ├── test_levilamina.py      # LeviLamina (enable/disable, mods management)
│   ├── test_instances.py       # Parallel instances (registry/switch/isolation)
│   ├── test_multi_instance_isolation.py # Instance isolation (restore/delete/port conflict/stop)
│   ├── test_multi_instance_restart.py   # Adopt still-running instances after app restart
│   ├── test_scheduler_resilience.py     # Scheduler thread survives malformed tasks
│   ├── test_tunnel_concurrency.py       # Concurrent tunnel start leaves no orphan process
│   ├── test_engineering_config.py # Engineering config: tray state, coverage gate, CI/dependabot consistency
│   ├── test_bugfixes_round4.py # Bug-fix regression suite (four defects)
│   ├── test_irreversible_ops.py         # Irreversible ops (server/backup deletion, world ops)
│   ├── test_regression_server_start.py  # Start failure returns JSON instead of dropping the connection
│   ├── test_core_coverage_a.py          # Core module coverage (install/utils/config/state)
│   ├── test_core_coverage_b.py          # Core module coverage (group B)
│   ├── test_core_coverage_c.py          # Core module coverage (group C)
│   ├── test_routes_coverage_a.py        # Route-layer coverage (group A)
│   ├── test_routes_coverage_b.py        # Route-layer coverage (group B)
│   ├── test_coverage_remaining.py       # Remaining branches: worlds/verify/scheduler
│   ├── test_coverage_small.py           # Small-module edge branches
│   ├── test_wiki_sync.py                # tools/sync_wiki.py (page mapping, link rewrite, sidebar)
│   └── js/
│       └── frontend.test.mjs   # Front-end pure-function tests (node:test, zero deps, runs web/index.html)
├── docs/                       # Screenshots, demo and wiki sources (12 Chinese + 12 English chapters)
├── tools/                      # Dev tools (check_coverage.py; sync_wiki.py; sync_builtin_versions.py)
├── .github/                    # GitHub Actions CI workflows
├── BedrockServerManager.spec   # PyInstaller build config
├── build.bat                   # Build launcher (calls build.ps1)
├── build.ps1                   # PowerShell build script (with auto-signing)
├── create_cert.ps1             # Self-signed certificate generation script (PowerShell)
├── sign_exe.ps1                # EXE digital signing tool (PowerShell)
├── version_info.txt            # Version info file
├── run.py                      # Development entry point
├── smoke_test.py               # Smoke test script
├── requirements.txt            # Python runtime dependencies
├── requirements-dev.txt        # Python dev/test dependencies
├── pyproject.toml              # Project config (pytest/ruff)
├── .pre-commit-config.yaml     # pre-commit config
├── .gitignore                  # Git ignore rules
├── CODE_OF_CONDUCT.md          # Code of conduct (EN: CODE_OF_CONDUCT_EN.md)
├── CONTRIBUTING.md             # Contributing guide (EN: CONTRIBUTING_EN.md)
├── SECURITY.md                 # Security policy (EN: SECURITY_EN.md)
├── README.md                   # This document (EN: README_EN.md)
└── LICENSE                     # MIT License
```

---

## Testing

```bash
# Python: pytest (coverage gate fail_under=85 — below it the run fails)
pip install -r requirements-dev.txt
pytest --cov

# Per-file coverage gate (important modules 85% / others 80%)
pytest --cov --cov-report=json:.coverage.json
python tools/check_coverage.py --strict

# Frontend: node:test, zero external deps; extracts scripts from web/index.html into a minimal DOM stub
node --test "tests/js/**/*.test.mjs"
```

CI ([.github/workflows/ci.yml](.github/workflows/ci.yml)) runs ruff format/lint, `pytest --cov`
(fails below the coverage threshold), frontend tests, and a real HTTP smoke test on Windows,
across a Windows / Ubuntu x Python 3.10-3.12 matrix.

---

## Security Features

MbesBeacon ships with multiple security mechanisms to keep your server and local data safe:

| Mechanism | Implementation |
|----------|----------|
| **API auth** | Random 32-character token (16 random bytes, constant-time comparison) + Origin/Referer validation (only loopback direct access can authenticate this way) + **Host header validation** (blocks DNS rebinding) |
| **Release artifact verification** | Every GitHub Release ships `MbesBeacon.exe` plus `.sha256`; CI only publishes from `v*` tags and verifies the tag, `APP_VERSION` and commit match |
| **Download integrity** | ZIP integrity + self-hosted per-version SHA1 (a mismatch fails; when metadata is unavailable it falls back to SHA256 TOFU or an expected hash supplied by the caller) + official-release version check + signature check (PE on Windows / ELF on Linux) + file size range |
| **Local data integrity** | `settings.json`, `server.properties`, allowlists and permissions are written with temp file + fsync + atomic replace, so a crash or power loss cannot leave a half-written file |
| **Download URL validation** | http/https only; localhost, cloud metadata and private/loopback/link-local addresses are rejected (SSRF), including IPv4-mapped IPv6; `user:pass@` disguises and over-long URLs are refused; redirect targets are re-checked |
| **Command injection protection** | Console commands reject newlines and control characters; a leading `/` is normalised before the dangerous-command check so it cannot be used to bypass |
| **Path traversal protection** | World names and backup paths are validated against the server directory boundary (real-path comparison); `..`, absolute paths and symlink escapes are refused |
| **Signature check** | Windows verifies the PE signature with WinVerifyTrust. **Tampered digests and distrusted certificates always abort the install.** Unsigned or non-official signers are advisory by default (so an unsigned official package does not block installation); set `MBES_REQUIRE_SIGNATURE=1` for strict mode. Linux validates the ELF header instead |
| **TOFU trust store** | The hash manifest is HMAC-signed; a rewritten manifest, or a deleted signature file (except legacy unsigned format), invalidates the cache. **Boundary**: key, mac and manifest live in the same directory, so this protects against accidental corruption and unprivileged processes, not malware running as the same user |
| **Confirm for dangerous actions** | Deleting a server, restoring a backup, etc. require confirmation to prevent accidents |
| **Operation audit log** | JSON-lines `audit.log` with size-based rotation: server start/stop/restart/delete/select, config saves, world switch/rename/delete/duplicate, player kick/op/deop/permission/ban/pardon, allow-list and IP bans, pack import/toggle/delete, backup create/zip/restore/delete, scheduled-task executions |
| **API rate limiting** | Token bucket algorithm, prevents front-end bugs or malicious scripts from hammering the API |
| **ZIP path traversal protection** | Checks target path boundaries before extraction to prevent Zip Slip |
| **Input validation** | Player name regex, IP address format, config numeric range validation |
| **Single-instance check** | Named mutex on Windows / file lock (flock) on Linux to prevent multiple instances |
| **Loopback by default** | Binds `127.0.0.1` unless Remote Management is enabled; enabling it binds `0.0.0.0` and requires a password login, session cookie and login rate limiting — trusted LAN only |
| **Remote authentication** | Password stored as PBKDF2-SHA256 (random salt, 200k iterations); sessions slide-expire after 12 h, at most 20; 5 failures from one IP within 5 minutes lock it for 10 minutes |
| **Remote CSRF defence** | `HttpOnly` + `SameSite=Strict` cookie; session requests with an Origin header must be same-origin |
| **Tunnel and plugin commands are local-only** | Tunnel clients and lip / LeviLamina installs or plugin actions can only run on the machine hosting the app |
| **Third-party tool verification** | lip / playit / frp are downloaded from official GitHub Releases and SHA256-verified; plugin archives are extracted with path-traversal checks |

> A reverse proxy makes forwarded requests appear to come from loopback. If you expose the app through a proxy, do not publish `/api/tunnel/*`, `/api/levilamina/*` or `/api/remote/*` to remote users.

---

## FAQ

### Q: On first run, Windows shows "Windows protected your PC". What do I do?
A: This is the Windows SmartScreen warning. Click "More info" → "Run anyway" to launch.

### Q: Is the server still running after I close the management page?
A: Yes. Closing the browser page does not stop the server. Double-click the exe again or use the tray icon to reopen the management UI.

### Q: How do I fully exit (including the server)?
A: Stop the server in the console first, then click "Exit Program" in the title bar, or right-click the tray icon and choose "Exit Program".

### Q: Can I run several servers at once?

A: Yes. Use the top "Instance" selector and "➕ Add current folder" to register several server directories, pick one and press "▶ Start" — they run in parallel. Each instance has its own port, console and config; switching the active instance re-points every page. The players/performance pages follow the active instance, and one UDP port cannot be used by two instances at the same time.

### Q: How do I manage the server from my phone or another PC?

A: On the machine running the app open the "🌐 Remote Management" card at the bottom of the Install tab, enable it and set a password, then **restart the app** and open `http://<LAN IP>:19100/` on the other device. Traffic is plain HTTP, so use it on a trusted LAN only; for internet access prefer a tunnel. If you use a reverse proxy, enable HTTPS and do not expose `/api/tunnel/*`, `/api/levilamina/*` or `/api/remote/*` to remote users.

### Q: How do internet friends join (NAT traversal)?

A: BDS uses UDP 19132, so TCP-only tunnels do not work. Either click "Auto-map port (UDP)" in the "Public Access" card (UPnP routers map it automatically and show the public IP), or use a built-in/external tunnel client (playit / frp). If the shown public IP is private, you are behind double NAT / carrier NAT — use a tunnel client instead.

### Q: How do I install LeviLamina mods?

A: At the bottom of the Packs tab: download lip, enable LeviLamina (server files are reinstalled for the compatible BDS version; configs are backed up automatically), then install a .zip mod or type a lip package. Windows x64 only.

### Q: Friends can't join my server?
A: Check the following:
1. Is the firewall allowing UDP 19132?
2. Are you on the same LAN / is port forwarding correct?
3. Is the server started?
4. Does online mode need to be disabled (required for offline accounts)?

### Q: Server download fails / SSL error?
A:
1. Enable "Skip SSL verification when network is abnormal" and retry
2. Paste a third-party link as a "custom download URL"
3. Check whether the network can reach minecraft.net

### Q: The version list won't load / shows very few versions?
A: The version list comes from the [self-hosted manifest](https://github.com/dixinkala/mbesbeacon-bds-versions) (an external cron dispatches GitHub Actions hourly, while GitHub's own schedule is only a daily fallback; nothing is committed when the official versions do not change). The self-hosted manifest is the **only remote source**; if it cannot be reached the app uses the built-in snapshot, so the list stays at the version bundled with the release. Check GitHub connectivity, or enter a version number manually.

### Q: Config changes have no effect?
A: Config takes effect after a server restart. Click "Stop" then "Start" in the console.

### Q: Where are the world saves? How do I back them up?
A: They are in the worlds folder of the server directory. Before deleting/updating the server, the program automatically backs them up to `_worlds_backups` (keeping the latest 10); you can also back up manually on the "⑥ World Backup" page.

### Q: Port already in use?
A: Change server-port on the "② Server Config" page (e.g., to 19133), save, and restart. The program checks for port conflicts before starting.

### Q: How do I update the server to the latest version?
A: Select the server and updates are detected automatically, or click "Server Update" in the title bar to check manually. When a new version is found, click "Update Now"; the program stops the server, cleans the old program (keeping world saves and config), downloads, and installs the new version.

### Q: How do I update MbesBeacon to the latest version?
A: Click "Software Update" in the title bar to check for new MbesBeacon releases manually. Note: software updates and server updates are two independent features; a software update never affects installed servers.

### Q: The system tray icon is missing?
A: Check the Windows tray overflow area (arrow at the bottom-right of the taskbar); you can drag the MbesBeacon icon onto the taskbar to pin it.

### Q: No system tray icon on Linux?
A: The Linux tray needs `pystray`, Pillow and a desktop tray area (e.g. GNOME extensions / AppIndicator). Make sure you ran `pip install pystray pillow` and are in a graphical session (not a plain SSH). On headless servers the tray is auto-disabled; the Web UI still works.

### Q: "Permission denied" when starting the server on Linux?
A: Exec permission is set automatically after extraction; if you copied files manually, run `chmod +x bedrock_server`.

### Q: LAN friends cannot join on Linux?
A: Allow UDP 19132 in the firewall: `sudo ufw allow 19132/udp`; find your IP with `hostname -I`.

---

## 🤝 Contributing

We welcome contributions of any kind! Bug reports, feature suggestions, and code submissions are all appreciated.

### How to contribute

1. **Fork this repository**
2. **Create a feature branch**: `git checkout -b feature/AmazingFeature`
3. **Commit your changes**: `git commit -m 'Add some AmazingFeature'`
4. **Push to the branch**: `git push origin feature/AmazingFeature`
5. **Open a Pull Request**

### Setting up the dev environment

```bash
# Clone the project
git clone https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server.git
cd MbesBeacon-Minecraft-Bedrock-Server

# Install dependencies
pip install -r requirements.txt

# Run the dev version
python run.py

# Run tests (with coverage gate)
pytest --cov

# Frontend tests (node:test, zero external deps)
node --test "tests/js/**/*.test.mjs"

# Format code
ruff format .

# Lint
ruff check .
```

### Code standards

- Follow [PEP 8](https://peps.python.org/pep-0008/) style
- Use `ruff` for formatting and linting
- All new features must include unit tests
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/)

### Reporting bugs

When filing a bug report, please include:
- OS version (Windows 10/11 or Ubuntu version; include `uname -a` on Linux)
- MbesBeacon version
- Reproduction steps
- Expected vs. actual behavior
- Screenshots/logs (if any)

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guide.

---

## ⭐ Support the Project

If you find this project helpful, you can support it in these ways:

- ⭐ **Star the repo**
- 🔀 **Fork and contribute**
- 🐛 **File bug reports and feature requests**
- 💬 **Share the project in your community**
- ☕ **Buy the developer a coffee** (optional)

Every Star keeps me updating!

---

## License

This project is open-sourced under the [MIT License](LICENSE).

---

## Acknowledgements

- [Minecraft](https://www.minecraft.net/): Official Minecraft Bedrock dedicated server (BDS)
- All contributors and users for their feedback and support
