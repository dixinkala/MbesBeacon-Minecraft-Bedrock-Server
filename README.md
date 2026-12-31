# MbesBeacon

**Languages: 中文 | [English](README_EN.md)**

<div align="center">

**Minecraft Bedrock Edition Server Beacon — Minecraft 基岩版服务器管理器**

[![GitHub stars](https://img.shields.io/github/stars/dixinkala/MbesBeacon-Minecraft-Bedrock-Server?style=for-the-badge&logo=github&color=yellow)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/dixinkala/MbesBeacon-Minecraft-Bedrock-Server?style=for-the-badge&logo=github&color=green)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/network/members)
[![GitHub release](https://img.shields.io/github/v/release/dixinkala/MbesBeacon-Minecraft-Bedrock-Server?style=for-the-badge&logo=github&color=blue)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/releases)
[![CI](https://img.shields.io/github/actions/workflow/status/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/actions/workflows/ci.yml)
[![CodeQL](https://img.shields.io/github/actions/workflow/status/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/codeql.yml?branch=main&style=for-the-badge&logo=github&logoColor=white&label=CodeQL)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/actions/workflows/codeql.yml)
[![GitHub license](https://img.shields.io/github/license/dixinkala/MbesBeacon-Minecraft-Bedrock-Server?style=for-the-badge&logo=opensourceinitiative&color=orange)](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/blob/main/LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Windows](https://img.shields.io/badge/Windows-10/11-0078D6?style=for-the-badge&logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![Linux](https://img.shields.io/badge/Linux-Ubuntu%2020.04%2B-FCC624?style=for-the-badge&logo=ubuntu&logoColor=black)](https://ubuntu.com/)

**一键搭建 · 图形化管理 · 安全可靠 · 开箱即用**

</div>

---

MbesBeacon 是一款功能完整的 Minecraft 基岩版（Bedrock Edition）专用服务器管理工具，采用"系统托盘 + Web 管理界面"混合架构，让服务器的安装、配置、运维变得简单直观。

> ⭐ **如果这个项目对你有帮助，请给一个 Star！你的支持是我持续更新的动力！**

---

## 📸 界面预览

> 首次启动引导 · 三步快速搭建服务器

<p align="center">
  <img src="docs/screenshot.png" alt="MbesBeacon 界面预览" width="680">
</p>

> 操作演示（实机录制 · 循环播放）

<p align="center">
  <img src="docs/demo.gif" alt="MbesBeacon 操作演示" width="480">
</p>

---

## ✨ 特性亮点

| 🚀 一键安装 | ⚙️ 图形化配置 | 🎮 玩家管理 | 💾 世界备份 |
|------------|-------------|------------|------------|
| 自动下载官方服务端，支持所有历史版本 | 常用 17 项 / 高级 46 项配置可视化编辑，配置历史回滚 | 在线玩家列表，权限/踢出/封禁/白名单 | 手动/自动备份，一键恢复，保留策略 |

| 🌐 远程管理 | 🔌 内网穿透 | 🧩 LeviLamina | 🧵 多实例并行 |
|------------|-------------|------------|------------|
| 局域网密码登录，会话认证 | UPnP 自动映射，内置 playit / frp | 加载器与 mods 插件管理 | 多个服务器同时运行 |

| 📊 性能监控 | 📝 实时控制台 | 🕐 计划任务 | 🌐 中英双语 |
|------------|-------------|------------|------------|
| 实时CPU/内存/玩家数监控 | SSE实时日志推送，命令自动补全 | 定时重启/备份/公告，自动化运维 | 跟随系统语言自动切换，支持手动切换中/英文 |

---

## 📖 目录

- [快速开始](#快速开始)
- [项目解决什么问题](#项目解决什么问题)
- [主要功能](#主要功能)
- [系统要求](#系统要求)
- [安装方法](#安装方法)
- [使用方法](#使用方法)
- [完整使用说明（Wiki）](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki)
- [输入输出示例](#输入输出示例)
- [项目结构](#项目结构)
- [安全特性](#安全特性)
- [贡献指南](#贡献指南)
- [常见问题](#常见问题)
- [许可证](#许可证)

---

## 🚀 快速开始

### 3步启动你的 Minecraft 基岩版服务器

```bash
# 1. 下载 MbesBeacon.exe
# 从 Releases 页面下载最新版本

# 2. 双击运行
# 程序自动打开浏览器管理界面 (http://127.0.0.1:19100)

# 3. 一键安装服务器
# 选择安装目录 → 选择版本 → 开始安装 → 自动启动
```

就是这么简单！无需命令行，无需手动配置，3分钟即可开服。

---

## 项目解决什么问题

Minecraft 基岩版专用服务器（BDS）的官方发布形式仅为一个 ZIP 压缩包，用户需要手动完成以下操作：

1. **下载困难**：需要从官网找到对应版本的下载链接，历史版本难以获取
2. **配置繁琐**：需要手动编辑 `server.properties` 文本文件，不熟悉的用户容易出错
3. **运维复杂**：需要通过命令行启动/停止服务器，手动输入指令管理玩家
4. **备份缺失**：没有内置的世界备份机制，误操作可能导致存档丢失
5. **监控缺失**：无法直观查看服务器运行状态、CPU/内存占用、在线玩家数

**MbesBeacon 将以上所有操作图形化、自动化**，用户只需通过浏览器访问本地管理界面，即可完成服务器的全生命周期管理。

---

## 主要功能

### 核心功能（10 大管理模块）

| 模块 | 功能说明 |
|------|----------|
| **① 安装服务器** | 一键下载安装官方服务端，支持所有历史稳定版和预览版；自定义下载地址；自动检测已安装服务器；**局域网远程管理**（密码 + 会话登录）与**公网联机**（UPnP 自动映射 / 内置 playit、frp） |
| **② 服务器配置** | 图形化编辑 `server.properties`，常用 17 项；高级模式可编辑全部 46 项；配置历史回滚；数值范围校验 |
| **③ 服务器控制台** | SSE 实时日志推送（延迟<300ms）；启动/停止/重启；命令自动补全；命令历史记录；日志搜索/导出/清空 |
| **④ 玩家管理** | 在线玩家列表；权限设置（访客/成员/管理员）；踢出/封禁；白名单管理；黑名单管理；IP 封禁 |
| **⑤ 世界管理** | 多世界切换；世界重命名/复制/删除；存档导入/导出（ZIP 格式）；世界信息展示 |
| **⑥ 世界备份** | 手动备份；自动备份（删除/更新前触发）；备份列表管理；一键恢复；备份保留策略（默认10个） |
| **⑦ 性能监控** | 实时 CPU/内存占用；在线玩家数；运行状态；自动刷新（5秒）；操作审计日志 |
| **⑧ 包管理** | 资源包/行为包列表查看（名称/版本/启用状态）；启用/禁用（写入活动世界配置并登记已知包列表，重启生效）；导入 .zip/.mcpack 包；删除包（输入 DELETE 确认）；**LeviLamina** 加载器与 mods 插件管理（Windows） |
| **⑨ 计划任务** | 定时重启服务器；定时备份世界；定时发送公告；任务启用/禁用/删除；补执行机制 |
| **⑩ 使用帮助** | 内置常用操作速查（快速开始、界面与快捷键、功能摘要、常见问题）；完整说明见 [GitHub Wiki](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki) |

### 特色功能

- **中英双语界面**：首次启动自动检测系统语言（中文→中文界面，其他→英文界面）；点击标题栏语言按钮可随时切换，选择会记住；系统托盘右键菜单与气泡通知同步跟随所选语言
- **系统托盘集成**：后台运行，右键菜单快速操作（打开界面/启动/停止/退出），菜单与气泡语言和界面一致；托盘提示文字实时显示服务器运行状态（运行中 / 已停止）
- **多主题支持**：10 套预设主题（Minecraft 暗色、草方块绿、红石红、钻石蓝等）+ 自定义强调色
- **多实例并行**：每个服务器目录拥有独立进程与控制台，可同时运行多个实例；顶部「实例」切换器随时切换，配置/世界/备份/包管理/控制台跟随当前实例
- **服务器版本更新检测**：自动检测服务器新版本，一键更新（自动备份存档）
- **应用程序更新检测**：自动检测 MbesBeacon 软件新版本，支持手动检查更新，与服务器更新区分
- **下载完整性校验**：ZIP 完整性 + 自建清单 SHA1（缺失时回退 SHA256 TOFU）+ 版本号官方发行核对 + 数字签名校验（Windows：WinVerifyTrust；Linux：ELF 头）+ 文件大小校验
- **断点续传下载**：支持 HTTP Range 请求，大文件中断后可续传
- **崩溃自动重启**：服务器意外崩溃时自动重启，指数退避 + 最大重试次数
- **端口占用检测**：启动前自动检测目标端口是否被占用

---

## 系统要求

| 项目 | 要求 |
|------|------|
| **操作系统** | Windows 10 / Windows 11 或 Ubuntu 20.04+（Linux） |
| **内存** | 建议 4GB 以上（服务器运行需要） |
| **磁盘空间** | 至少 1200MB 可用空间（安装时自动检查，不足则中止）；建议 2GB 以上（含下载的 ZIP、解压暂存与旧版本） |
| **网络** | 首次安装需要联网下载服务端；局域网联机需要同一 WiFi |
| **Python** | Windows 发布版 EXE 无需安装；Linux 从源码运行需要 Python 3.10+ |

### Windows 与 Linux 的主要差异

完整对照见 [Wiki 01 安装与更新](docs/wiki/01-install-update.md)。

| 项目 | Windows | Linux |
|------|---------|-------|
| 运行方式 | `MbesBeacon.exe`，免安装（自带 Python） | `python run.py`（需 Python 3.10+ 与依赖） |
| 服务端程序 | `bedrock_server.exe` | `bedrock_server`（安装时自动 `chmod 700`） |
| 数据目录 | `%APPDATA%\MbesBeacon` | `$XDG_DATA_HOME/MbesBeacon`，默认 `~/.local/share/MbesBeacon` |
| 系统托盘 | 原生 Win32 托盘，始终可用 | 需桌面环境 + `pystray`/`Pillow`，缺失时自动降级为无托盘 |
| 服务端校验 | PE 数字签名（WinVerifyTrust） | ELF 头校验（官方 Linux 包无数字签名） |
| LeviLamina 加载器 | 支持（Windows x64） | 不支持 |
| 软件更新 | 可直接下载新 EXE | Release 仅提供 Windows EXE，需手动更新源码 |

---

## 安装方法

### 方式一：直接运行 EXE（Windows 推荐）

1. 下载 `MbesBeacon.exe`
2. 双击运行，程序会自动：
   - 创建系统托盘图标
   - 在本地 `127.0.0.1:19100` 启动 HTTP 管理服务器
   - 自动打开浏览器管理界面
3. 首次启动会弹出交互式三步向导：
   - 第一步：选择安装目录
   - 第二步：选择服务器版本
   - 第三步：开始安装
4. 安装完成后自动启动服务器

> Release 同时提供 `MbesBeacon.exe.sha256`。下载后可用 `Get-FileHash .\MbesBeacon.exe -Algorithm SHA256`（Windows）或 `sha256sum MbesBeacon.exe`（Linux）比对，确认文件未被篡改。

> **注意**：首次运行可能弹出 Windows SmartScreen 警告，点击「更多信息」->「仍要运行」即可。本工具为开源本地工具，仅在本机运行，不会上传任何数据。

### 方式二：从源码运行（Windows / Linux 通用）

```bash
# 克隆项目
git clone <repository-url>
cd MbesBeacon-Minecraft-Bedrock-Server

# 安装依赖
pip install -r requirements.txt

# 运行程序
python run.py
```

### 方式三：Linux (Ubuntu) 专用说明

```bash
# 1. 安装系统依赖（可选：系统托盘需要桌面环境 + pystray）
sudo apt install python3 python3-pip
pip install -r requirements.txt
pip install pystray pillow   # 可选：启用系统托盘图标（无桌面环境可跳过，自动降级为无托盘）

# 2. 运行（首次运行会检查依赖并自动打开浏览器）
python run.py
```

- **数据目录**：用户数据统一保存在 `~/.local/share/MbesBeacon/`（Windows 为 `%APPDATA%\MbesBeacon\`）
- **服务端可执行文件**：Linux 下为 `bedrock_server`（无扩展名），下载解压后自动赋予可执行权限
- **无桌面环境（纯命令行服务器）**：程序正常运行，仅系统托盘自动禁用，Web 管理界面仍可访问
- **防火墙**：如使用 `ufw`，放行 `19132/udp`：`sudo ufw allow 19132/udp`
- **查本机 IP**：终端执行 `hostname -I` 或 `ip addr`

### 方式四：自行打包 EXE（Windows）

```bash
# 安装 PyInstaller
pip install pyinstaller

# 打包（可选：设置证书密码进行数字签名）
# 证书默认从 %USERPROFILE%\.mbesbeacon\certs\MbesBeacon.pfx 读取（位于仓库外，
# 建议放在加密目录）；也可用 $env:MBES_CERT_PATH 指定，都没有时回退到仓库根目录
# set CERT_PASS=你的密码
python -m PyInstaller --noconfirm --clean BedrockServerManager.spec

# 打包产物在 dist/MbesBeacon.exe
# 也可直接运行 .\build.ps1；成功后会在同目录生成 MbesBeacon.exe.sha256
# CI：在仓库 Secrets 配置 MBES_CERT_PFX_BASE64（PFX 的 Base64）与 MBES_CERT_PASS 后，Release 构建会自动签名
```

---

## 使用方法

> 完整说明（含每个参数的边界条件、失败处理与排错）见 **[GitHub Wiki](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki)**
> （源文件在仓库 [`docs/wiki/`](docs/wiki/README.md)）；软件内置「⑩ 使用帮助」只保留常用功能速查。

### 快速开始

1. **启动程序**：双击 `MbesBeacon.exe`，浏览器自动打开管理界面（`http://127.0.0.1:19100`）
2. **安装服务器**：在「① 安装服务器」页面选择版本和安装目录，点击「开始下载并安装」
3. **配置服务器**：在「② 服务器配置」页面修改服务器名称、端口、最大玩家数等，点击「保存配置」
4. **启动服务器**：在「③ 服务器控制台」页面点击「启动服务器」，查看日志确认启动成功
5. **联机游玩**：本机测试填 `127.0.0.1:19132`；其他设备/好友填服务器所在电脑的**局域网 IP**（如 `192.168.1.10:19132`，可在「性能监控」页或 `ipconfig`/`hostname -I` 查看）

### 切换界面语言

- 首次启动时程序自动检测系统语言：系统为中文时使用中文界面，其他语言时使用英文界面
- 点击标题栏的语言按钮（中文界面显示「English」，英文界面显示「中文」）可随时切换
- 切换后语言选择会被记住，下次启动不再询问
- 语言选择同样作用于系统托盘：右键菜单与气泡通知会以相同语言显示

### 系统托盘操作

程序启动后最小化到系统托盘：

- **左键单击图标**：打开管理界面
- **右键单击图标**：显示菜单（语言与界面语言保持一致）
  - 打开管理界面
  - 启动服务器 / 停止服务器（根据状态动态切换）
  - 退出程序

> **提示**：关闭浏览器页面不影响服务器运行，可通过托盘图标重新打开管理界面。

### 多实例并行

- 程序启动时自动扫描常见位置查找已安装服务器（Windows：桌面、文档、下载及 C/D/E 盘等；Linux：用户主目录下常见目录）
- 顶部「实例」下拉列出已收录的服务器目录：`●` 运行中 / `○` 未运行 / `✓` 当前实例 / `:端口`
- 「➕ 收录当前目录」把当前目录加入列表；「▶ 启动 / ■ 停止」只作用于选中的实例，可**同时运行多个实例**
- 切换实例后，配置 / 世界 / 备份 / 包管理 / 控制台都跟随该实例；切换不会停止其他实例
- 每个实例使用各自的 `server.properties` 端口，同一 UDP 端口不能被两个实例同时占用

### 玩家管理

在「④ 玩家管理」页面：

- **在线玩家**：点击「刷新玩家列表」，对每个玩家可设置权限、踢出、加入黑名单
- **白名单**：输入玩家名直接加入，需在配置中开启 `allow-list` 才生效
- **黑名单**：显示已封禁玩家，可解封或手动添加
- **IP 封禁**：按 IP 地址封禁，应对恶意玩家换号骚扰

### 世界备份

在「⑥ 世界备份」页面：

- **立即备份**：手动备份当前 worlds 文件夹
- **恢复备份**：选择历史备份恢复，恢复前自动停止服务器并备份当前世界
- **自动备份**：删除/更新服务器前自动触发
- **备份位置**：服务器同级目录的 `_worlds_backups` 文件夹

---

## 输入输出示例

### 示例 1：安装服务器

**输入**：
- 安装目录：`D:\MinecraftServer`
- 版本：`1.21.0.03`（稳定版）
- 选项：安装完成后自动启动服务器

**输出**（示例安装日志，界面语言为中文；具体下载源与哈希以实际请求为准）：
```
>>> 开始安装 Minecraft 基岩版服务器
指定版本: 1.21.0.03
尝试下载源: 官方 API
下载地址: https://www.minecraft.net/bedrockdedicatedserver/bin-win/bedrock-server-1.21.0.03.zip
下载完成 (源: 官方 API): bedrock-server-1.21.0.03.zip (85.3 MB)
版本 1.21.0.03 确认为官方发行版（当前稳定版 1.21.0.03）
下载完整性校验通过（文件大小: 85.3 MB, SHA256: a1b2c3d4...）
正在解压到暂存目录: D:\MinecraftServer\.install_staging\extracted
解压完成
✔ 服务器安装完成！版本 1.21.0.03
  服务器程序: D:\MinecraftServer\bedrock_server.exe
>>> 自动启动服务器...
```

### 示例 2：服务器控制台输出

**输入**：在控制台输入 `list` 命令，按回车发送

**输出**（服务器日志）：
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

### 示例 3：玩家管理操作

**输入**：在「④ 玩家管理」页面，对在线玩家 "Steve" 点击「设置权限」-> 选择「管理员」

**输出**：
- 控制台日志：`[10:40:00] [INFO] Steve has been made an operator`
- 玩家卡片权限显示更新为：`管理员 (operator)`
- 操作审计日志（服务器目录下 `audit.log`，JSON 行格式）：
  `{"time": "2026-09-03 10:40:00", "action": "PLAYER_PERMISSION", "detail": "Steve operator"}`

### 示例 4：世界备份

**输入**：在「⑥ 世界备份」页面点击「立即备份」

**输出**（控制台日志）：
```
[系统] 已自动备份世界存档到: D:\_worlds_backups\MyServer_worlds_20260903_104500
```

备份列表显示（默认保留最近 10 个备份）：

| 备份名称 | 时间 | 大小 | 操作 |
|----------|------|------|------|
| MyServer_worlds_20260903_104500 | 2026-09-03 10:45 | 12.5 MB | 恢复 / 删除 |
| MyServer_worlds_20260902_203000 | 2026-09-02 20:30 | 12.3 MB | 恢复 / 删除 |

### 示例 5：API 接口调用（高级用户）

**请求**：获取服务器状态
```bash
curl -H "X-API-Token: <your-token>" http://127.0.0.1:19100/api/status
```

**响应**（JSON）：
```json
{
  "app": "mbesbeacon",
  "title": "MbesBeacon",
  "version": "1.0.26",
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

## 项目结构

```
MbesBeacon-Minecraft-Bedrock-Server/
├── bedrock_server_manager/     # 主源码包
│   ├── __init__.py
│   ├── main.py                 # 程序入口，单实例检测，HTTP 服务器启动
│   ├── app_context.py          # AppContext 应用上下文（全局状态管理）
│   ├── app_update.py           # 应用程序更新检测
│   ├── constants.py            # 平台/路径/命令常量（数据文件名在 config.py）
│   ├── server.py               # ServerProcess，服务器进程管理
│   ├── console.py              # ConsoleBuffer，控制台日志缓冲
│   ├── install.py              # 下载、安装、版本检测
│   ├── config.py               # server.properties 读写，设置管理
│   ├── players.py              # 玩家管理、封禁、白名单
│   ├── packs.py                # 资源包/行为包管理
│   ├── worlds.py               # 世界管理、存档导入导出
│   ├── backup.py               # 备份/恢复/删除
│   ├── performance.py          # 性能监控（CPU/内存/玩家数）
│   ├── scheduler.py            # 计划任务调度（执行状态持久化）
│   ├── security.py             # 安全校验、审计日志、下载地址校验
│   ├── verify.py               # 下载完整性校验（ZIP/SHA1/SHA256/签名/TOFU）
│   ├── tray.py                 # 系统托盘图标
│   ├── ratelimit.py            # API 速率限制（令牌桶）
│   ├── commands.py             # 命令自动补全
│   ├── remote.py               # 远程管理（密码哈希、会话、登录限速、Host 白名单）
│   ├── upnp.py                 # UPnP IGD 客户端（自动端口映射）
│   ├── tunnel.py               # 外部穿透客户端管理（playit/ngrok/frp/自定义）
│   ├── builtin_tunnel.py       # 内置穿透工具（下载 playit/frpc 并托管进程）
│   ├── levilamina.py           # LeviLamina 加载器与 mods 插件管理
│   ├── version_sources.py      # 版本清单来源链（自建清单 → 内置快照）
│   ├── versioning.py           # 版本号解析与排序（单一事实来源）
│   ├── builtin_versions.py     # 内置版本快照（离线兜底，由 tools 生成）
│   ├── state.py                # AppContext 的惰性代理（向后兼容）
│   ├── utils.py                # 通用工具函数（含原子写入、路径边界校验）
│   ├── app_logger.py           # 应用日志
│   ├── assets/                 # 打包资源（托盘图标 .ico / .png）
│   └── web/
│       ├── __init__.py
│       ├── handler.py          # HTTP 请求处理（Host/Token/Origin 校验、SSE）
│       ├── app.py              # Web 层门面（实时转发到全局 AppContext）
│       ├── route_decorator.py  # 路由装饰器
│       ├── index.html          # 前端单页面（HTML/CSS/JS）
│       └── routes/             # 路由模块
│           ├── __init__.py
│           ├── get_routes.py   # GET 路由
│           ├── post_extra.py   # POST 路由（扩展）
│           ├── misc.py         # 杂项路由（退出、主题等）
│           ├── console.py      # 控制台路由
│           ├── server.py       # 服务器路由
│           ├── worlds.py       # 世界管理路由
│           ├── backups.py      # 备份管理路由
│           ├── packs.py        # 包管理路由
│           ├── commands.py     # 命令路由
│           ├── players.py      # 玩家管理路由
│           └── config.py       # 配置管理路由
├── tests/                      # 测试套件（pytest 单元/集成/E2E + 前端 node:test，数量随迭代增长）
│   ├── __init__.py
│   ├── test_unit.py            # 单元测试（配置/玩家/备份/安装/工具函数）
│   ├── test_integration.py     # 集成测试（原子写入、Host 校验、端口检测）
│   ├── test_e2e.py             # 端到端测试（完整流程模拟）
│   ├── test_routes.py          # 路由测试（路由注册、认证、404、危险端点）
│   ├── test_scheduler_tray.py  # 计划任务/托盘测试（含调度状态持久化）
│   ├── test_crash_restart.py   # 崩溃重启测试（指数退避、最大重试）
│   ├── test_app_context.py     # AppContext 测试（单例、状态管理）
│   ├── test_app_logger.py      # 应用日志测试
│   ├── test_browse_dir.py      # 浏览目录/服务器选择测试
│   ├── test_engineering_config.py # 工程配置：托盘状态、覆盖率门禁、CI/dependabot 一致性
│   ├── test_console.py         # 控制台测试（日志缓冲、SSE流）
│   ├── test_install_staging.py # 安装暂存目录、版本号净化、世界导入隔离
│   ├── test_commands_completion.py # 命令补全、危险判定一致性、/index.html 路由
│   ├── test_p2_hardening.py    # 限流/审计轮转/互斥量/健康检查/调度停止
│   ├── test_p2_data_guards.py  # 包导入覆盖、调度时间校验、恢复回滚、玩家解析
│   ├── test_review_round3.py   # 复查回归：并发原子写、PE 签名、审计代际、暂存合并原子性
│   ├── test_review_round4.py   # 第五轮复查：调度状态隔离、重启目录、端口预检、审计覆盖
│   ├── test_gates_coverage.py # 安装完整性门禁与调度循环（原 0 覆盖）
│   ├── test_review_round3_tail.py # 官方版本清单、签名者精确定位、旧文件清理边界
│   ├── test_p3_regression.py   # P3 门禁回归测试
│   ├── test_packs.py           # 包管理测试（资源包/行为包启用禁用、导入删除）
│   ├── test_performance.py     # 性能监控测试
│   ├── test_ratelimit.py       # 速率限制测试（令牌桶算法）
│   ├── test_review_fixes.py    # 全面复查修复回归测试（路径越界、删除模式等）
│   ├── test_security.py        # 安全测试（命令校验、下载地址 SSRF、API Token）
│   ├── test_verify.py          # 验证测试（SHA1、SHA256、文件大小、ZIP、签名、TOFU）
│   ├── test_worlds_export.py   # 世界存档导出测试
│   ├── test_modules.py         # 模块测试（世界管理、命令模块、应用日志）
│   ├── test_version_sources.py # 版本清单来源链与内置快照
│   ├── test_remote.py          # 远程管理（密码/会话/限速/Host 白名单）
│   ├── test_upnp.py            # UPnP 客户端（假网关增删查全流程）
│   ├── test_tunnel.py          # 外部穿透客户端（地址识别/命令构建/启停）
│   ├── test_builtin_tunnel.py  # 内置穿透工具（下载校验/解压/playit/frp）
│   ├── test_levilamina.py      # LeviLamina（加载器启用/禁用、mods 管理）
│   ├── test_instances.py       # 多实例（注册表/切换/进程与控制台隔离）
│   ├── test_multi_instance_isolation.py # 多实例隔离（恢复/删除/端口冲突/停止互不影响）
│   ├── test_multi_instance_restart.py   # 重启后识别仍运行的实例（PID/路径校验）
│   ├── test_scheduler_resilience.py     # 调度线程健壮性（坏任务不退出）
│   ├── test_tunnel_concurrency.py       # 穿透客户端并发启动（不产生孤儿进程）
│   ├── test_bugfixes_round4.py # 缺陷修复回归（4 项缺陷）
│   ├── test_irreversible_ops.py         # 不可逆操作回归（删除服务器/备份、世界增删改）
│   ├── test_regression_server_start.py  # 启动失败时返回 JSON 而非断连
│   ├── test_core_coverage_a.py          # 核心模块覆盖率（install/utils/config/state）
│   ├── test_core_coverage_b.py          # 核心模块覆盖率（B 组）
│   ├── test_core_coverage_c.py          # 核心模块覆盖率（C 组）
│   ├── test_routes_coverage_a.py        # 路由层覆盖率（A 组）
│   ├── test_routes_coverage_b.py        # 路由层覆盖率（B 组）
│   ├── test_coverage_remaining.py       # 补齐 worlds/verify/scheduler 分支
│   ├── test_coverage_small.py           # 小模块边界分支
│   ├── test_wiki_sync.py                # tools/sync_wiki.py（页面映射、链接转换、侧边栏）
│   └── js/
│       └── frontend.test.mjs   # 前端纯函数测试（node:test，零依赖，直接测 web/index.html）
├── docs/                       # 界面截图与操作演示（README 引用）
│   └── wiki/                   # 完整使用说明（中文 12 章 + English 12 章）
├── tools/                      # 开发工具（check_coverage.py 逐文件覆盖率；sync_wiki.py 同步 Wiki；sync_builtin_versions.py 生成内置版本快照）
├── .github/                    # GitHub Actions CI 工作流、Issue/PR 模板
├── BedrockServerManager.spec   # PyInstaller 打包配置
├── build.bat                   # 构建启动器（调用 build.ps1）
├── build.ps1                   # PowerShell 构建脚本（含自动签名）
├── create_cert.ps1             # 自签名证书生成脚本（PowerShell）
├── sign_exe.ps1                # EXE 数字签名工具（PowerShell）
├── version_info.txt            # 版本信息文件
├── run.py                      # 开发环境运行入口
├── smoke_test.py               # 冒烟测试脚本
├── requirements.txt            # Python 运行时依赖
├── requirements-dev.txt        # Python 开发/测试依赖
├── pyproject.toml              # 项目配置（pytest 收集范围、ruff、覆盖率门禁）
├── .pre-commit-config.yaml     # pre-commit 配置
├── .gitignore                  # Git 忽略文件
├── CODE_OF_CONDUCT.md          # 行为准则（EN: CODE_OF_CONDUCT_EN.md）
├── CONTRIBUTING.md             # 贡献指南（EN: CONTRIBUTING_EN.md）
├── SECURITY.md                 # 安全政策（EN: SECURITY_EN.md）
├── README.md                   # 本文档（EN: README_EN.md）
└── LICENSE                     # MIT 许可证
```

---

## 测试

```bash
# Python：pytest（含覆盖率门禁 fail_under=85，低于阈值即失败）
pip install -r requirements-dev.txt
pytest --cov

# 逐文件覆盖率门槛（重要模块 85% / 其余 80%）
pytest --cov --cov-report=json:.coverage.json
python tools/check_coverage.py --strict

# 前端：node:test，零外部依赖，直接从 web/index.html 抽取脚本到最小 DOM 桩中执行
node --test "tests/js/**/*.test.mjs"
```

CI([.github/workflows/ci.yml](.github/workflows/ci.yml)) 在 Windows / Ubuntu × Python 3.10–3.12 矩阵上运行
ruff 格式与 Lint、`pytest --cov`（覆盖率低于阈值即失败）、前端测试，以及 Windows 真实 HTTP 冒烟测试。

---

## 安全特性

MbesBeacon 内置多项安全机制，确保服务器和本地数据安全：

| 安全机制 | 实现方式 |
|----------|----------|
| **API 认证** | 随机 32 字符 Token（16 字节随机，常量时间比较）+ Origin/Referer 校验（仅回环直连可作为认证依据）+ **Host 头校验**（防 DNS rebinding） |
| **发布产物校验** | GitHub Release 同时提供 `MbesBeacon.exe` 与 `.sha256`；CI 仅允许 `v*` tag 发布，并校验 tag、`APP_VERSION` 与 commit 一致 |
| **本地数据完整性** | `settings.json`、`server.properties`、权限/白名单等以「临时文件 + fsync + 原子替换」写入，避免崩溃/断电造成半文件 |
| **下载地址校验** | 仅允许 http/https；拒绝 localhost、云元数据与内网/回环/链路本地地址（SSRF）；拒绝 `user:pass@` 伪装与超长 URL；重定向后按最终地址复核 |
| **下载完整性校验** | ZIP 完整性 + 自建清单 per-version SHA1（提供时不匹配即失败；取不到元数据时回退 SHA256 TOFU，或使用调用方显式提供的期望哈希）+ 版本号是否为官方发行版核对 + 数字签名（Windows：WinVerifyTrust + 签名者校验；Linux：ELF 头校验）+ 文件大小范围 |
| **TOFU 信任库防篡改** | 哈希清单附 HMAC 签名；清单被改写、或签名文件被删除（旧版格式除外）都会校验失败并重新建立信任。**防护边界**：密钥/签名/清单同目录，能防"意外损坏"和"无权写缓存的进程"，但**不防**以当前用户身份运行的恶意程序（它可同时改写三者或删密钥重置信任） |
| **签名验证** | Windows 用 WinVerifyTrust 校验 PE 签名：**摘要不匹配（被篡改）、证书被显式 distrust、基本约束不满足 → 无条件中止**。未签名/签名者非官方默认**告警放行**（避免未签名官方包中断安装）；设 `MBES_REQUIRE_SIGNATURE=1` 可切换为严格模式（未签名即失败） |
| **危险操作二次确认** | 删除服务器、恢复备份、删除世界/包等需输入确认词 |
| **命令注入防护** | 控制台指令拒绝换行/控制字符；前导 `/` 归一化后再判危险，避免绕过 |
| **路径越界防护** | 世界名/备份路径统一做目录边界校验（真实路径比对），拒绝 `..`、绝对路径与符号链接逃逸 |
| **操作审计日志** | 服务器目录下的 JSON 行格式 `audit.log`（按大小轮转）：服务器启停/重启/删除/切换、配置保存、世界切换/重命名/删除/复制、玩家踢出/op/deop/权限/封禁/解封、白名单与 IP 封禁、包导入/启停/删除、备份创建/打包/恢复/删除、计划任务执行 |
| **API 速率限制** | 令牌桶算法，按端点独立配额（如重启 1 次/15 秒），桶数量有上限 |
| **ZIP 路径遍历防护** | 解压前检查目标路径边界，防止 Zip Slip 攻击 |
| **输入校验** | 玩家名正则校验、IP 地址格式校验、配置项数值范围校验 |
| **单实例检测** | Windows 命名互斥量 / Linux 文件锁（flock），启动前通过 `/api/health` 探测已有实例 |
| **默认仅本机** | 默认只绑定 `127.0.0.1`；启用「远程管理」后监听 `0.0.0.0`，需密码登录 + 会话 Cookie + 登录限速，仅建议可信局域网使用 |
| **远程访问认证** | 密码 PBKDF2-SHA256（随机盐、20 万次迭代）只存哈希；会话 12 小时滑动过期、最多 20 个；同 IP 5 分钟 5 次失败锁定 10 分钟 |
| **远程会话防 CSRF** | Cookie `HttpOnly` + `SameSite=Strict`；带 Origin 的会话请求必须同源 |
| **穿透与插件命令仅本机** | 穿透客户端、lip / LeviLamina 安装与插件操作只能在运行程序的机器上执行 |
| **第三方工具校验** | lip / playit / frp 只从官方 GitHub Releases 下载并校验 SHA256；插件包解压拒绝路径穿越 |

> 反向代理会让程序把代理转发的请求视为来自本机。若使用反向代理暴露到公网，请不要把 `/api/tunnel/*`、`/api/levilamina/*`、`/api/remote/*` 等本机专用端点开放给远程用户。

---

## 常见问题

### Q：首次运行弹出"Windows 已保护你的电脑"怎么办？
A：这是 Windows SmartScreen 警告。点击「更多信息」->「仍要运行」即可启动。

### Q：关闭管理页面后服务器还在运行吗？
A：在。关闭浏览器页面不影响服务器。重新打开管理界面的方式：右键系统托盘图标选「打开管理界面」，或在浏览器访问 `http://127.0.0.1:19100`。

### Q：如何彻底退出（含服务器）？
A：先在控制台「停止服务器」，再点标题栏「退出程序」，或右键托盘图标选择「退出程序」。

### Q：可以同时开多个服务器吗？

A：可以。顶部「实例」下拉 + 「➕ 收录当前目录」把多个服务器目录加入列表，选中后点「▶ 启动」即可并行运行；
每个实例有独立的端口、控制台与配置，切换实例后各页面（配置/世界/备份/包管理/控制台）都跟随该实例。
注意：玩家与性能页只作用于当前实例；同一端口不能被两个实例同时使用。

### Q：怎么在手机或另一台电脑上管理服务器？

A：在运行程序的电脑上打开「① 安装服务器」页底部的「🌐 远程管理」，勾选启用并设置密码后**重启程序**，
然后在其他设备浏览器访问 `http://<局域网IP>:19100/` 用密码登录。
传输是明文 HTTP，仅建议在可信局域网使用；公网访问请优先使用内网穿透。若使用反向代理，请启用 HTTPS，并且不要把 `/api/tunnel/*`、`/api/levilamina/*`、`/api/remote/*` 等本机专用端点暴露给远程用户。
详见 [Wiki 联机与网络](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki/09-network)。

### Q：怎么让互联网上的玩家连进来（内网穿透）？

A：BDS 走 UDP 19132，纯 TCP 隧道不可用。两种方式：
① 安装页「🌐 公网联机」里点「自动开启端口映射（UDP）」，UPnP 路由器会自动映射并显示公网 IP；
② 路由器不支持 UPnP 或显示的是内网 IP（双重 NAT / 运营商 NAT）时，用外部穿透客户端（playit / ngrok / frp），
在界面里填好命令即可一键启动并自动识别公网地址。详见
[Wiki 联机与网络](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki/09-network)。

### Q：怎么安装 LeviLamina 插件？

A：在「⑧ 包管理」页底部：下载 lip → 启用 LeviLamina（会按兼容版本重装服务端文件，配置自动备份）→
安装 .zip 插件或填 lip 包名安装。仅 Windows x64，详见
[Wiki 包管理](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki/07-packs)。

### Q：别人进不来服务器？
A：检查以下几点：
1. 防火墙是否放行 UDP 19132
2. 是否同一局域网 / 端口映射是否正确
3. 服务器是否已启动
4. 在线模式是否需要关闭（离线账号需要）

### Q：下载服务端失败 / 报 SSL 错误？
A：
1. 勾选"网络异常时跳过 SSL 校验"后重试
2. 使用"自定义下载地址"粘贴第三方链接
3. 检查网络是否能访问 minecraft.net

### Q：版本列表加载不出来 / 显示版本很少？
A：版本列表来自[自建清单仓库](https://github.com/dixinkala/mbesbeacon-bds-versions)（外部定时器每小时触发 GitHub Actions 更新，GitHub 自带定时只做每日兜底；官方版本没变时不产生提交）。自建清单是**唯一的远程来源**；取不到时直接使用内置快照，版本列表会停在随包快照的时点。可检查网络是否能访问 GitHub，或直接手动输入版本号。

### Q：修改配置后不生效？
A：配置需重启服务器后生效。在控制台点「停止」再「启动」即可。

### Q：世界存档在哪？怎么备份？
A：在服务器目录的 worlds 文件夹。删除/更新服务器前程序会自动备份到 `_worlds_backups` 文件夹（保留最近 10 个），也可在「⑥ 世界备份」页手动备份。

### Q：端口被占用怎么办？
A：在「② 服务器配置」修改 server-port 为其他端口（如 19133），保存后重启。启动前程序会自动检测端口占用情况。

### Q：如何更新服务器到最新版本？
A：选择服务器后自动检测更新，或点标题栏「服务器更新」手动检测。发现新版本后点「立即更新」，程序自动停服、清理旧程序（保留世界存档和配置）、下载安装新版本。

### Q：如何更新 MbesBeacon 软件到最新版本？
A：点标题栏「软件更新」手动检测 MbesBeacon 软件新版本。注意：软件更新与服务器更新是两个独立的功能，软件更新不会影响已安装的服务器。

### Q：系统托盘图标不显示怎么办？
A：检查 Windows 托盘隐藏区域（任务栏右下角箭头），可将 MbesBeacon 图标拖到任务栏固定显示。

### Q：Linux 下系统托盘不显示？
A：Linux 托盘依赖 `pystray` 与 Pillow 以及桌面环境托盘区（如 GNOME 扩展 / AppIndicator）。请确认：已安装 `pip install pystray pillow`、当前处于图形桌面会话（非纯 SSH）。无桌面环境时程序自动降级为无托盘，不影响 Web 管理界面。

### Q：Linux 下提示 `Permission denied` 无法启动服务器？
A：下载的服务端解压后已自动赋予 `bedrock_server` 可执行权限；若手动拷贝过文件，请执行 `chmod +x bedrock_server`。

### Q：Linux 下局域网好友进不来服务器？
A：检查防火墙放行 UDP 19132：`sudo ufw allow 19132/udp`；查看本机 IP：`hostname -I`。

---

## 🤝 贡献指南

我们欢迎任何形式的贡献！无论是提交 Bug 报告、功能建议，还是直接提交代码，都非常感谢。

### 如何贡献

1. **Fork 本仓库**
2. **创建功能分支**：`git checkout -b feature/AmazingFeature`
3. **提交更改**：`git commit -m 'Add some AmazingFeature'`
4. **推送到分支**：`git push origin feature/AmazingFeature`
5. **开启 Pull Request**

### 开发环境搭建

```bash
# 克隆项目
git clone https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server.git
cd MbesBeacon-Minecraft-Bedrock-Server

# 安装依赖
pip install -r requirements.txt

# 运行开发版本
python run.py

# 运行测试（含覆盖率门禁）
pytest --cov

# 前端测试（node:test，零外部依赖）
node --test "tests/js/**/*.test.mjs"

# 代码格式化
ruff format .

# 代码检查
ruff check .
```

### 代码规范

- 遵循 [PEP 8](https://peps.python.org/pep-0008/) 代码风格
- 使用 `ruff` 进行代码格式化和检查
- 所有新功能必须包含单元测试
- 提交信息遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范

### 报告 Bug

提交 Bug 时请包含：
- 操作系统版本（Windows 10/11 或 Ubuntu 版本，Linux 请附 `uname -a`）
- MbesBeacon 版本号
- 复现步骤
- 预期行为 vs 实际行为
- 截图/日志（如有）

详细指南请查看 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

## ⭐ 支持项目

如果你觉得这个项目对你有帮助，可以通过以下方式支持：

- ⭐ **给项目点个 Star**
- 🔀 **Fork 项目并参与贡献**
- 🐛 **提交 Bug 报告和功能建议**
- 💬 **在社区中分享这个项目**
- ☕ **请开发者喝杯咖啡**（可选）

你的每一个 Star 都是我持续更新的动力！

---

## 许可证

本项目采用 [MIT 许可证](LICENSE) 开源。

---

## 致谢

- [playit.gg](https://github.com/playit-cloud/playit-agent)：内置穿透工具（BSD-2-Clause，按需下载）
- [frp](https://github.com/fatedier/frp)：内置穿透工具（Apache-2.0，按需下载）
- [LeviLamina](https://github.com/LiteLDev/LeviLamina)：BDS 模组加载器（LGPL-3.0，按需下载）
- [lip](https://github.com/LiteLDev/lip)：LeviLamina 包管理器（按需下载）
- [Minecraft](https://www.minecraft.net/)：基岩版专用服务器（BDS）官方发布
- 所有贡献者和用户的反馈与支持
