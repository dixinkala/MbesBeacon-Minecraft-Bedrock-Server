"""
常量模块：集中管理所有应用常量，避免循环导入。
其他模块通过 `from .constants import *` 或具体导入访问常量。
此模块不依赖任何其他业务模块，是最底层的模块。
"""

import contextlib
import os
import sys

# ---------------- 应用常量 ----------------
APP_TITLE = "MbesBeacon"
APP_VERSION = "1.0.26"
APP_MARKER = "mbesbeacon"
DEFAULT_PORT = 19100

# ---------------- 平台检测 ----------------
# 支持 Windows 与 Linux（Ubuntu 等）平台
IS_WINDOWS = sys.platform == "win32"
# 官方 CDN URL 中的平台标识：bin-win / bin-linux
PLATFORM_TAG = "win" if IS_WINDOWS else "linux"

# 服务器可执行文件名（平台相关）
# Windows: bedrock_server.exe；Linux: bedrock_server（无扩展名，官方 Linux 产物）
SERVER_EXE = "bedrock_server.exe" if IS_WINDOWS else "bedrock_server"

# 下载源 API（官方下载链接 API，返回各平台下载地址）
LINKS_API = "https://net-secondary.web.minecraft-services.net/api/v1.0/download/links"
# 版本清单的主来源：自建仓库（GitHub Actions 定时更新，实际约 6 小时；外部定时触发补足每小时）。
# 清单结构兼容 Bedrock-OSS，只有版本号，不含哈希。
VERSIONS_JSON_URL = "https://raw.githubusercontent.com/dixinkala/mbesbeacon-bds-versions/main/versions.json"
# 兜底来源 1：Bedrock-OSS 社区清单（仅当自建仓库不可达时使用）
# 兜底来源 2：内置快照 builtin_versions.BUILTIN_VERSIONS（完全离线时使用）
FALLBACK_VERSIONS_JSON_URL = "https://raw.githubusercontent.com/Bedrock-OSS/BDS-Versions/main/versions.json"
# 旧名保留（等价于兜底来源），避免外部脚本/旧代码引用时断掉
BDS_VERSIONS_JSON_URL = FALLBACK_VERSIONS_JSON_URL
# 版本信息缓存时长（秒）
VERSION_CACHE_TTL = 3600
# 官方 CDN 模板（bin-win / bin-linux 平台路径）
CDN_TEMPLATE = f"https://www.minecraft.net/bedrockdedicatedserver/bin-{PLATFORM_TAG}/bedrock-server-{{version}}.zip"

# 应用数据目录（统一所有用户数据到此目录）
# Windows: %APPDATA%\MbesBeacon；Linux: $XDG_DATA_HOME 或 ~/.local/share/MbesBeacon
if IS_WINDOWS:
    APP_DATA_DIR = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "MbesBeacon")
else:
    _xdg_data = os.environ.get("XDG_DATA_HOME", "") or os.path.join(os.path.expanduser("~"), ".local", "share")
    APP_DATA_DIR = os.path.join(_xdg_data, "MbesBeacon")

# 子目录定义
LOGS_DIR = os.path.join(APP_DATA_DIR, "logs")
CACHE_DIR = os.path.join(APP_DATA_DIR, "cache")

# ---------------- 危险命令清单（单一事实来源） ----------------
# 服务器控制台指令层面需要二次确认的危险命令
# security.py（校验）、commands.py（命令元数据）、前端（确认弹窗）统一引用此处
DANGEROUS_SINGLE_COMMANDS = frozenset({"stop", "kill", "ban", "pardon", "deop", "restart"})
# 多词危险指令前缀（含子命令级别，如 whitelist remove <玩家>）
DANGEROUS_MULTI_COMMANDS = ("whitelist remove", "allowlist remove")
# 汇总集合
DANGEROUS_COMMANDS = DANGEROUS_SINGLE_COMMANDS | frozenset(DANGEROUS_MULTI_COMMANDS)


# 确保目录存在（显式初始化；导入本模块不应产生文件系统副作用）
def ensure_app_dirs() -> None:
    """创建应用数据目录；由应用启动/AppContext 显式调用。"""
    for _d in (APP_DATA_DIR, LOGS_DIR, CACHE_DIR):
        with contextlib.suppress(Exception):
            os.makedirs(_d, exist_ok=True)


__all__ = [
    "APP_TITLE",
    "APP_VERSION",
    "APP_MARKER",
    "DEFAULT_PORT",
    "SERVER_EXE",
    "IS_WINDOWS",
    "PLATFORM_TAG",
    "LINKS_API",
    "VERSIONS_JSON_URL",
    "FALLBACK_VERSIONS_JSON_URL",
    "BDS_VERSIONS_JSON_URL",
    "VERSION_CACHE_TTL",
    "CDN_TEMPLATE",
    "APP_DATA_DIR",
    "LOGS_DIR",
    "CACHE_DIR",
    "ensure_app_dirs",
    "DANGEROUS_SINGLE_COMMANDS",
    "DANGEROUS_MULTI_COMMANDS",
    "DANGEROUS_COMMANDS",
]
