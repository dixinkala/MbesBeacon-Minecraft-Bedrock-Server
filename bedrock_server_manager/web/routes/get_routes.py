"""
GET 路由处理方法 mixin。
包含所有 GET 请求的路由处理方法，从 handler.py 的 do_GET 中迁移而来。
"""

import contextlib
import os
import time

from ... import remote
from ...app_context import AppContext
from ...backup import get_backup_root, list_backups
from ...config import (
    FULL_PROP_META,
    PROP_META,
    load_properties,
    properties_to_dict,
)
from ...constants import APP_MARKER, APP_TITLE, APP_VERSION, IS_WINDOWS
from ...install import (
    DOWNLOAD_SOURCES,
    FALLBACK_VERSIONS,
    detect_server_version,
    get_cached_version_groups,
    get_latest_server_info,
    sort_version_list,
)
from ...performance import get_server_performance_full
from ...players import (
    parse_online_players,
    read_allowlist,
    read_banlist,
    read_permissions,
    send_command_capture,
)
from ...server import get_server_proc, server_running
from ...utils import (
    browse_directory,
    detect_servers,
    get_lan_ip,
    get_ui_lang,
    installed,
    load_theme,
    props_path,
    resolve_server_dir,
    resolve_server_exe,
    safe_log_exception,
    save_settings,
    sync_log_file,
)
from ..route_decorator import register_get_route


class GetRoutesMixin:
    """GET 路由处理方法 mixin。"""

    @register_get_route("/")
    def _get_index(self, q):
        self._serve_index()

    @register_get_route("/index.html")
    def _get_index_html(self, q):
        """与 ``/`` 等价的显式入口。

        早期白名单里放行了 /index.html 却没有对应路由，访问会得到 404，
        现在补上实际路由，两个入口行为一致。
        """
        self._serve_index()

    def _serve_index(self):
        """渲染并返回单页前端（回环注入 API token；远程依赖会话 Cookie）。"""
        from ..handler import get_index_html  # 必要的延迟导入，避免循环依赖

        loopback = remote.is_loopback_value(str(self.client_address[0])) if self.client_address else True
        if remote.enabled() and not loopback and not self._check_auth():
            # 远程未登录：先去登录页，避免把页面结构暴露给匿名访问者
            self.send_response(302)
            self.send_header("Location", "/login")
            self.send_header("Content-Length", "0")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            return
        # 只有回环请求才下发 token；远程会话不接触 token，靠 Cookie 认证
        token = AppContext.instance().api_token if loopback else ""
        html = get_index_html().replace("__API_TOKEN__", token)
        # 平台信息注入：帮助文本平台化（数据目录显示文案 / Windows 平台标志）
        if IS_WINDOWS:
            html = html.replace("__IS_WINDOWS__", "true").replace("__DATA_DIR_TEXT__", "%APPDATA%\\MbesBeacon")
        else:
            html = html.replace("__IS_WINDOWS__", "false").replace("__DATA_DIR_TEXT__", "~/.local/share/MbesBeacon")
        self._send(200, html, "text/html; charset=utf-8")

    @register_get_route("/api/health")
    def _get_health(self, q):
        """健康检查（免认证）。

        注意：本端点无需 token 即可访问，因此**不能返回绝对路径**。
        早期版本返回了 server_dir，等于向本机任意进程泄露用户目录结构；
        需要完整状态请用需认证的 /api/status。
        """
        mem_mb = 0
        cpu_percent = 0
        try:
            import psutil as _psutil

            proc = _psutil.Process(os.getpid())
            mem_mb = proc.memory_info().rss / (1024 * 1024)
            cpu_percent = proc.cpu_percent(interval=0.1)
        except ImportError:
            # psutil 未安装时使用默认值（健康检查降级）
            pass
        except Exception as e:
            # 获取进程信息失败时使用默认值
            safe_log_exception("get_routes", f"_get_health 忽略异常: {e}", "warning")
        uptime = time.time() - AppContext.instance().app_start_time

        self._json(
            {
                "ok": True,
                "status": "healthy",
                "app": APP_MARKER,
                "version": APP_VERSION,
                "uptime_seconds": round(uptime, 2),
                "uptime_human": f"{int(uptime // 3600)}:{int((uptime % 3600) // 60):02d}:{int(uptime % 60):02d}",
                "memory_mb": round(mem_mb, 2),
                "cpu_percent": round(cpu_percent, 2),
                "server_running": server_running(),
                "installed": installed(),
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            }
        )

    @register_get_route("/api/status")
    def _get_status(self, q):

        d = resolve_server_dir()
        sync_log_file()
        inst_ver = AppContext.instance().settings.get("installed_version", "")
        if not inst_ver and d and installed():
            inst_ver = detect_server_version(d)
            if inst_ver:
                AppContext.instance().settings["installed_version"] = inst_ver
                save_settings()
        self._json(
            {
                "app": APP_MARKER,
                "title": APP_TITLE,
                "version": APP_VERSION,
                "server_dir": d,
                "installed": installed(),
                "installed_version": inst_ver,
                "server_running": server_running(),
                "install": AppContext.instance().install_state.snapshot(),
                "latest": AppContext.instance().settings.get("_latest"),
                "detected_servers": detect_servers(),
            }
        )

    @register_get_route("/api/servers/detect")
    def _get_servers_detect(self, q):

        servers = detect_servers()
        self._json({"ok": True, "servers": servers, "count": len(servers)})

    @register_get_route("/api/browse-dir")
    def _get_browse_dir(self, q):

        initial = q.get("initial", [""])[0]
        title = "选择文件夹" if get_ui_lang() == "zh" else "Select Folder"
        try:
            selected = browse_directory(initial, title)
        except Exception as e:
            # 对话框不可用（无图形环境等）：返回失败，前端据此回退到内置目录弹窗
            safe_log_exception("get_routes", f"浏览目录失败: {e}", "warning")
            self._json({"ok": False, "error": str(e), "dir": None})
            return
        if selected:
            self._json({"ok": True, "dir": selected})
        else:
            # 用户取消或未选择：cancelled=true 供前端区分"取消"与"调用失败"
            self._json({"ok": True, "dir": None, "cancelled": True})

    @register_get_route("/api/theme")
    def _get_theme(self, q):

        self._json({"ok": True, "theme": AppContext.instance().settings.get("theme") or load_theme()})

    @register_get_route("/api/lang")
    def _get_lang(self, q):
        """返回当前 UI 语言（zh / en）：手动选择优先，否则跟随 Windows 系统语言。"""

        self._json({"ok": True, "lang": get_ui_lang()})

    @register_get_route("/api/latest")
    def _get_latest(self, q):

        try:
            info = get_latest_server_info(ignore_ssl=AppContext.instance().settings.get("ignore_ssl", False))
            AppContext.instance().settings["_latest"] = info
            AppContext.instance().settings["_latest_checked_at"] = time.time()
            self._json({"ok": True, "info": info})
        except Exception as e:
            safe_log_exception("get_routes", f"_get_latest 忽略异常: {e}", "warning")
            self._json({"ok": False, "error": str(e)})

    @register_get_route("/api/versions")
    def _get_versions(self, q):

        try:
            include_preview = q.get("preview", ["0"])[0] in ("1", "true", "yes")
            stable, preview, from_cache = get_cached_version_groups(include_preview=include_preview)
            versions = sort_version_list(stable + (preview if include_preview else []))
            self._json(
                {
                    "ok": True,
                    "versions": versions,
                    "stable_versions": stable,
                    "preview_versions": preview if include_preview else [],
                    "count": len(versions),
                    "preview": include_preview,
                    "from_cache": from_cache,
                }
            )
        except Exception as e:
            safe_log_exception("get_routes", f"_get_versions 忽略异常: {e}", "warning")
            self._json(
                {
                    "ok": False,
                    "error": str(e),
                    "versions": FALLBACK_VERSIONS,
                    "stable_versions": FALLBACK_VERSIONS,
                    "preview_versions": [],
                }
            )

    @register_get_route("/api/sources")
    def _get_sources(self, q):

        self._json(
            {
                "ok": True,
                "sources": [{"index": i, "name": s["name"], "type": s["type"]} for i, s in enumerate(DOWNLOAD_SOURCES)],
            }
        )

    @register_get_route("/api/progress")
    def _get_progress(self, q):

        self._json(AppContext.instance().install_state.snapshot())

    @register_get_route("/api/console")
    def _get_console(self, q):
        try:
            since = int(q.get("since", ["0"])[0])
        except (TypeError, ValueError):
            since = 0
        console = AppContext.instance().console
        # 在读取前判断游标是否已落后于保留窗口（否则重置标志永远为假）
        reset = since > 0 and console.dropped_since(since)
        text, count = console.read_since(since)
        self._json({"lines": text, "count": count, "running": server_running(), "reset": reset})

    @register_get_route("/api/console/export")
    def _get_console_export(self, q):

        text, _ = AppContext.instance().console.read_since(0)
        filename = "bedrock_console_{}.txt".format(time.strftime("%Y%m%d_%H%M%S"))
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Disposition", f"attachment; filename={filename}")
        self.send_header("Content-Length", str(len(text.encode("utf-8"))))
        self.end_headers()
        self.wfile.write(text.encode("utf-8"))

    @register_get_route("/api/performance")
    def _get_performance(self, q):

        p = get_server_proc()
        perf = get_server_performance_full(server_proc=p, console=AppContext.instance().console)
        self._json(perf)

    @register_get_route("/api/backups")
    def _get_backups(self, q):

        d = resolve_server_dir()
        if not d:
            self._json({"ok": False, "error": "未设置服务器目录"})
            return
        backups = list_backups(d)
        self._json({"ok": True, "backups": backups, "count": len(backups), "backup_root": get_backup_root(d)})

    @register_get_route("/api/laninfo")
    def _get_laninfo(self, q):
        """获取服务器局域网连接信息（IP + 端口）。"""

        lan_ip = get_lan_ip()
        port = 19132
        p = props_path()
        if p and os.path.exists(p):
            with contextlib.suppress(Exception):
                items = load_properties(p)
                data = properties_to_dict(items)
                port = int(data.get("server-port", "19132"))
        self._json(
            {
                "ok": True,
                "lan_ip": lan_ip,
                "port": port,
                "address": f"{lan_ip}:{port}",
            }
        )

    @register_get_route("/api/config")
    def _get_config(self, q):

        p = props_path()
        if not p or not os.path.exists(p):
            self._json({"ok": False, "error": "尚未安装服务器", "path": p})
            return
        items = load_properties(p)
        data = properties_to_dict(items)
        d = resolve_server_dir()
        port = 19132
        if d:
            with contextlib.suppress(Exception):
                port = int(data.get("server-port", "19132"))
        lan_ip = get_lan_ip()
        self._json(
            {
                "ok": True,
                "path": p,
                "data": data,
                "meta": PROP_META,
                "lan_ip": lan_ip,
                "port": port,
                "address": f"{lan_ip}:{port}",
            }
        )

    @register_get_route("/api/config/full")
    def _get_config_full(self, q):

        p = props_path()
        if not p or not os.path.exists(p):
            self._json({"ok": False, "error": "尚未安装服务器"})
            return
        items = load_properties(p)
        data = properties_to_dict(items)
        for key, _label, _typ, default in FULL_PROP_META:
            if key not in data:
                data[key] = str(default) if not isinstance(default, list) else default[0]
        self._json({"ok": True, "path": p, "data": data, "meta": FULL_PROP_META})

    @register_get_route("/api/listdir")
    def _get_listdir(self, q):

        base = q.get("path", [""])[0]
        if ".." in base.replace("\\", "/").split("/"):
            self._json({"ok": False, "error": "非法路径", "path": base, "parent": "", "dirs": [], "is_server": False})
            return
        # 当前系统可访问的盘符（Windows 专属；Linux 无盘符概念）
        drives = []
        if IS_WINDOWS:
            for _i in range(ord("A"), ord("Z") + 1):
                p = f"{chr(_i)}:\\"
                if os.path.exists(p):
                    drives.append(p)
        # 空路径 = "我的电脑"视图：Windows 列出全部盘符；Linux 从文件系统根 "/" 开始
        if not base:
            if IS_WINDOWS:
                self._json(
                    {
                        "ok": True,
                        "path": "",
                        "parent": "",
                        "dirs": drives,
                        "drives": drives,
                        "is_server": False,
                    }
                )
                return
            base = "/"
        base = os.path.abspath(base)
        if IS_WINDOWS:
            _system_dirs = [
                "C:\\Windows",
                "C:\\Program Files",
                "C:\\Program Files (x86)",
                "C:\\ProgramData",
                "C:\\System Volume Information",
            ]
        else:
            _system_dirs = [
                "/etc",
                "/usr",
                "/root",
                "/proc",
                "/sys",
                "/boot",
                "/var",
                "/bin",
                "/sbin",
                "/lib",
                "/lib64",
                "/dev",
                "/run",
                "/snap",
            ]
        base_lower = base.lower()
        for sd in _system_dirs:
            if base_lower.startswith(sd.lower()):
                self._json(
                    {
                        "ok": False,
                        "error": "无权访问系统目录",
                        "path": base,
                        "parent": "",
                        "dirs": [],
                        "is_server": False,
                    }
                )
                return
        if IS_WINDOWS:
            _sensitive_user_dirs = (
                ".ssh",
                ".aws",
                ".gnupg",
                ".kube",
                "AppData\\Roaming\\Microsoft\\Credentials",
                "AppData\\Local\\Microsoft\\Credentials",
                "AppData\\Roaming\\Microsoft\\Crypto",
                "AppData\\Roaming\\Microsoft\\SystemCertificates",
            )
        else:
            _sensitive_user_dirs = (
                ".ssh",
                ".aws",
                ".gnupg",
                ".kube",
                ".config/git",
                ".local/share/keyrings",
                ".gnupg/private-keys-v1.d",
            )
        home_lower = os.path.expanduser("~").lower()
        for sd in _sensitive_user_dirs:
            sensitive = os.path.normcase(os.path.join(home_lower, sd))
            if base_lower == sensitive or base_lower.startswith(sensitive + os.sep):
                self._json(
                    {
                        "ok": False,
                        "error": "无权访问敏感目录",
                        "path": base,
                        "parent": "",
                        "dirs": [],
                        "is_server": False,
                    }
                )
                return
        result = {
            "ok": True,
            "path": base,
            "parent": os.path.dirname(base) if base else "",
            "dirs": [],
            "drives": drives,
            "is_server": False,
        }
        try:
            subdirs = []
            for name in sorted(os.listdir(base)):
                full = os.path.join(base, name)
                if os.path.isdir(full):
                    subdirs.append(name)
            # Windows：盘根目录（如 D:\）时，把其他盘符置于列表顶部，方便跨盘切换
            is_drive_root = IS_WINDOWS and len(base) == 3 and base[1:3] == ":\\"
            if is_drive_root:
                other = [d for d in drives if os.path.normcase(d) != os.path.normcase(base)]
                result["dirs"] = other + subdirs
            else:
                result["dirs"] = subdirs
            result["is_server"] = bool(resolve_server_exe(base))
            result["has_exe"] = result["is_server"]
        except Exception as e:
            safe_log_exception("get_routes", f"_get_listdir 忽略异常: {e}", "warning")
            result["ok"] = False
            result["error"] = str(e)
        self._json(result)

    @register_get_route("/api/players")
    def _get_players(self, q):

        d = resolve_server_dir()
        if not server_running():
            self._json({"ok": True, "running": False, "players": [], "permissions": read_permissions(d)})
            return
        text = send_command_capture("list", timeout=2.5)
        players = parse_online_players(text)
        self._json(
            {"ok": True, "running": True, "players": players, "permissions": read_permissions(d), "raw": text or ""}
        )

    @register_get_route("/api/players/banlist")
    def _get_players_banlist(self, q):

        d = resolve_server_dir()
        self._json({"ok": True, "banned": read_banlist(d)})

    @register_get_route("/api/players/allowlist")
    def _get_players_allowlist(self, q):

        d = resolve_server_dir()
        self._json({"ok": True, "allowed": read_allowlist(d)})

    @register_get_route("/api/remote/config")
    def _get_remote_config(self, q):
        """远程管理配置（仅回环可查看，避免向远程会话泄露主机信息）。"""
        from ...web.handler import _handler_server_port, _is_loopback_client

        if not _is_loopback_client(self):
            self._json({"ok": False, "error": "只能在运行本程序的机器上查看远程设置"}, code=403)
            return
        settings = AppContext.instance().settings
        port = _handler_server_port(self)
        lan_ip = remote.primary_lan_ip()
        self._json(
            {
                "ok": True,
                "enabled": remote.enabled(),
                "configured": remote.configured(),
                "min_password_length": remote.MIN_PASSWORD_LENGTH,
                "port": port,
                "lan_ip": lan_ip,
                "url": f"http://{lan_ip}:{port}/" if port else "",
                "hosts": sorted(remote.extra_hosts()),
                "sessions": remote.sessions.count(),
                "bind_host": "0.0.0.0" if settings.get("remote_enabled") else "127.0.0.1",
            }
        )

    @register_get_route("/api/tunnel/status")
    def _get_tunnel_status(self, q):
        """穿透状态：UPnP 映射状态（可能较慢）与外部客户端进程状态。"""
        from ... import remote, tunnel, upnp
        from ...server import get_server_port

        port = get_server_port(resolve_server_dir())
        want_upnp = q.get("upnp", ["0"])[0] in ("1", "true", "yes")
        upnp_state = {"available": False, "mapped": False, "external_ip": "", "error": ""}
        if want_upnp:
            try:
                upnp_state = upnp.mapping_state(port)
            except Exception as e:
                safe_log_exception("get_routes", f"UPnP 状态查询失败: {e}", "warning")
                upnp_state = {"available": False, "mapped": False, "external_ip": "", "error": str(e)}
        self._json(
            {
                "ok": True,
                "port": port,
                "lan_ip": remote.primary_lan_ip(),
                "upnp": upnp_state,
                "tunnel": tunnel.manager.status(),
                "config": tunnel.config(),
                "providers": list(tunnel.PROVIDERS),
                "default_commands": dict(tunnel.DEFAULT_COMMANDS),
            }
        )

    @register_get_route("/api/tunnel/builtin")
    def _get_builtin_tunnel(self, q):
        """内置穿透工具状态（playit / frp）。"""
        from ... import builtin_tunnel

        self._json(
            {
                "ok": True,
                "platform": builtin_tunnel.platform_tag(),
                "playit": builtin_tunnel.playit.status(),
                "frp": builtin_tunnel.frp.status(),
            }
        )

    @register_get_route("/api/levilamina/status")
    def _get_levilamina_status(self, q):
        """LeviLamina 状态 + 后台任务进度。"""
        from ... import levilamina
        from ...server import server_running

        d = resolve_server_dir()
        try:
            info = levilamina.state(d)
        except Exception as e:
            safe_log_exception("get_routes", f"LeviLamina 状态查询失败: {e}", "warning")
            info = {"supported": levilamina.supported(), "error": str(e), "mods": []}
        self._json(
            {
                "ok": True,
                "state": info,
                "job": levilamina.job.status(),
                "server_running": bool(server_running()),
            }
        )

    @register_get_route("/api/instances")
    def _get_instances(self, q):
        """多实例列表（含运行状态/端口/版本）。"""
        from ...server import list_instances

        self._json({"ok": True, "instances": list_instances()})
