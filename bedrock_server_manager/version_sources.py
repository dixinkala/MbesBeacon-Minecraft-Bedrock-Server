"""BDS 版本清单来源链。

优先级（逐层兜底）：

1. **自建清单**：``dixinkala/mbesbeacon-bds-versions``（GitHub Actions 定时更新，实际约 6 小时；外部定时触发补足每小时）
2. **社区清单**：``Bedrock-OSS/BDS-Versions``（自建清单不可达时的备份数据源）
3. **内置快照**：``builtin_versions.BUILTIN_VERSIONS``（完全离线时使用，随版本同步更新）

自建仓库是主来源；社区仓库只作为兜底，程序不再"依赖"它。
"""

from __future__ import annotations

import json
import ssl
import threading
import urllib.error
import urllib.request

from .app_logger import safe_log_exception
from .builtin_versions import BUILTIN_VERSIONS, BUILTIN_VERSIONS_SNAPSHOT
from .constants import FALLBACK_VERSIONS_JSON_URL, IS_WINDOWS, VERSIONS_JSON_URL

#: 依次尝试的清单地址（顺序即优先级）
MANIFEST_URLS = (VERSIONS_JSON_URL, FALLBACK_VERSIONS_JSON_URL)
#: per-version 元数据根地址（与上游 Bedrock-OSS 目录结构一致）
METADATA_BASE_URL = "https://raw.githubusercontent.com/dixinkala/mbesbeacon-bds-versions/main"

_USER_AGENT = "Mozilla/5.0 MbesBeacon"
_METADATA_CACHE: dict[tuple[str, str, bool], tuple[dict, str]] = {}
_METADATA_CACHE_LOCK = threading.Lock()


def clear_version_metadata_cache() -> None:
    """清空 per-version 元数据缓存（测试或需要强制刷新时使用）。"""
    with _METADATA_CACHE_LOCK:
        _METADATA_CACHE.clear()


def _ssl_context(ignore_ssl: bool):
    ctx = ssl.create_default_context()
    if ignore_ssl:
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
    return ctx


def _valid_manifest(data: dict) -> bool:
    """清单必须同时包含 Windows/Linux，且两边都有非空 versions。"""
    for platform in ("windows", "linux"):
        info = data.get(platform)
        if not isinstance(info, dict):
            return False
        versions = info.get("versions")
        if not isinstance(versions, list) or not versions:
            return False
    return True


def platform_key() -> str:
    """当前平台在清单中的键名。"""
    return "windows" if IS_WINDOWS else "linux"


def fetch_manifest(ignore_ssl: bool = False, timeout: int = 20, urls: tuple = MANIFEST_URLS) -> tuple[dict, str]:
    """按顺序请求版本清单。

    Args:
        ignore_ssl: 网络异常时跳过 SSL 校验（用户可在界面上勾选）
        timeout: 单次请求超时（秒）
        urls: 覆盖默认来源链（测试用）

    Returns:
        tuple: ``(manifest, source_url)``；全部失败时返回 ``({}, "")``
    """
    ctx = _ssl_context(ignore_ssl)
    for url in urls:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                data = json.loads(resp.read().decode("utf-8", "ignore"))
            if isinstance(data, dict) and _valid_manifest(data):
                return data, url
            safe_log_exception("version_sources", f"清单格式异常，跳过: {url}", "warning")
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError, OSError) as exc:
            safe_log_exception("version_sources", f"获取清单失败 {url}: {exc}", "warning")
        except Exception as exc:
            safe_log_exception("version_sources", f"获取清单异常 {url}: {exc}", "warning")
    return {}, ""


def fetch_version_metadata(
    version: str,
    ignore_ssl: bool = False,
    timeout: int = 10,
) -> tuple[dict, str]:
    """读取某个版本的 per-version 元数据。

    自建清单按上游同构目录保存 ``windows/<version>.json`` 与
    ``windows_preview/<version>.json``（Linux 同理）；先试稳定版目录，再试
    预览版目录。失败时返回 ``({}, "")``，调用方继续用 CDN 模板兜底。
    """
    platform = platform_key()
    cache_key = (platform, version, bool(ignore_ssl))
    with _METADATA_CACHE_LOCK:
        cached = _METADATA_CACHE.get(cache_key)
    if cached is not None:
        return json.loads(json.dumps(cached[0])), cached[1]
    ctx = _ssl_context(ignore_ssl)
    for folder in (platform, f"{platform}_preview"):
        url = f"{METADATA_BASE_URL}/{folder}/{version}.json"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                data = json.loads(resp.read().decode("utf-8", "ignore"))
            if (
                isinstance(data, dict)
                and str(data.get("version") or "") == version
                and str(data.get("platform") or "") == platform
                and isinstance(data.get("download_url"), str)
                and data["download_url"].startswith("https://")
            ):
                with _METADATA_CACHE_LOCK:
                    _METADATA_CACHE[cache_key] = (data, url)
                return json.loads(json.dumps(data)), url
            safe_log_exception("version_sources", f"版本元数据格式异常，跳过: {url}", "warning")
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError, OSError) as exc:
            safe_log_exception("version_sources", f"获取版本元数据失败 {url}: {exc}", "debug")
        except Exception as exc:
            safe_log_exception("version_sources", f"获取版本元数据异常 {url}: {exc}", "warning")
    return {}, ""


def builtin_manifest() -> dict:
    """内置快照的深拷贝（调用方可以安全修改）。"""
    return json.loads(json.dumps(BUILTIN_VERSIONS))


def builtin_snapshot_date() -> str:
    """内置快照的生成日期（YYYY-MM-DD）。"""
    return BUILTIN_VERSIONS_SNAPSHOT


def platform_info(manifest: dict) -> dict:
    """取出当前平台那一段，缺失时返回空字典。"""
    info = manifest.get(platform_key())
    return info if isinstance(info, dict) else {}


def manifest_stats(manifest: dict) -> dict:
    """清单统计信息（用于日志/界面展示）。"""
    stats = {}
    for platform in ("windows", "linux"):
        info = manifest.get(platform) or {}
        stats[platform] = {
            "stable": str(info.get("stable") or ""),
            "preview": str(info.get("preview") or ""),
            "versions": len(info.get("versions") or []),
            "preview_versions": len(info.get("preview_versions") or []),
        }
    return stats
