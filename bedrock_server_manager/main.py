"""
入口模块：main、_main、open_browser_with_retry。
程序启动入口，负责单实例检测、HTTP服务器启动、系统托盘、浏览器打开。
"""

import contextlib
import io
import json
import os
import sys
import threading
import time
import urllib.request
import webbrowser
from http.server import ThreadingHTTPServer

from .app_context import AppContext
from .app_logger import get_app_logger, safe_log_exception
from .app_update import check_app_update_async
from .constants import (
    APP_DATA_DIR,
    APP_MARKER,
    APP_TITLE,
    APP_VERSION,
    DEFAULT_PORT,
    IS_WINDOWS,
    LOGS_DIR,
    ensure_app_dirs,
)
from .scheduler import start_scheduler, stop_scheduler
from .server import get_server_proc, server_running
from .state import migrate_legacy_data
from .tray import SystemTray
from .utils import get_ui_lang, installed, load_settings, open_browser_with_retry, resolve_server_dir, tr_msg
from .web.handler import Handler


def _acquire_single_instance():
    """获取单实例锁（平台相关）。

    Windows: 当前会话命名互斥量 ``Local\\MbesBeacon_Mutex``。
        早期用 ``Global\\`` 前缀，创建它需要 SeCreateGlobalPrivilege，
        普通（未提升）账户会失败返回 NULL，结果"单实例保护"静默失效。
        ``Local\\`` 只需当前会话权限，覆盖正常使用场景（同一登录会话重复双击）。
    Linux: 锁文件 flock（fcntl），随进程退出自动释放，无残留问题。

    Returns:
        tuple: (lock_handle, kernel32_or_None, stale_handle_or_None)
            - lock_handle: 成功持有的锁句柄；获取失败时为 None
            - kernel32: Windows 下的 kernel32 模块（用于释放），Linux 为 None
            - stale_handle: Windows 下互斥量已存在时的旧句柄（用于释放），其余情况为 None
    """
    if IS_WINDOWS:
        try:
            import ctypes

            kernel32 = ctypes.windll.kernel32
            mutex = kernel32.CreateMutexW(None, False, "Local\\MbesBeacon_Mutex")
            last_error = kernel32.GetLastError()
            if not mutex:
                # 创建失败（权限/资源问题）：返回 None 交由端口探测兜底
                safe_log_exception(
                    "main",
                    f"单实例互斥量创建失败（GetLastError={last_error}），将退回端口探测",
                    "warning",
                )
                return None, None, None
            if last_error == 183:  # ERROR_ALREADY_EXISTS：已有实例或残留互斥量
                return None, kernel32, mutex
            return mutex, kernel32, None
        except Exception as e:
            safe_log_exception("main", f"单实例互斥量创建失败: {e}", "warning")
            return None, None, None
    # Linux: 使用文件锁（flock），随进程退出自动释放，无残留问题
    try:
        import fcntl

        lock_path = os.path.join(APP_DATA_DIR, "single_instance.lock")
        # 锁文件仅属主可读写（0o600），避免 world-readable 权限面
        fd = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return fd, None, None
        except OSError:
            os.close(fd)
            return None, None, None
    except Exception as e:
        safe_log_exception("main", f"单实例文件锁创建失败: {e}", "warning")
        return None, None, None


def _release_single_instance(lock_handle, kernel32):
    """释放单实例锁（平台相关）。"""
    if not lock_handle:
        return
    try:
        if IS_WINDOWS:
            kernel32.ReleaseMutex(lock_handle)
            kernel32.CloseHandle(lock_handle)
        else:
            import fcntl

            fcntl.flock(lock_handle, fcntl.LOCK_UN)
            os.close(lock_handle)
    except Exception as e:
        safe_log_exception("main", f"释放单实例锁失败: {e}", "warning")


def _probe_running_instance():
    """探测是否已有实例在运行；若在运行则打开其管理界面并返回 True。

    注意：必须使用免认证端点 ``/api/health``（``/api/status`` 需要 API token，
    匿名探测恒返回 403，会导致单实例检测永远失败并让第二个实例继续启动）。
    """
    for probe_port in range(DEFAULT_PORT, DEFAULT_PORT + 20):
        try:
            probe = urllib.request.urlopen(f"http://127.0.0.1:{probe_port}/api/health", timeout=1)
            data = json.loads(probe.read().decode("utf-8", "ignore"))
            if data.get("app") == APP_MARKER:
                open_browser_with_retry(f"http://127.0.0.1:{probe_port}/")
                return True
        except Exception as e:
            safe_log_exception("main", f"_probe_running_instance 忽略异常: {e}", "warning")
            continue
    return False


def _main():
    """程序主入口：单实例检测、启动HTTP服务器、系统托盘、浏览器打开。"""
    ensure_app_dirs()
    # 迁移旧版本分散的数据到统一目录（仅首次启动执行）
    try:
        migrated = migrate_legacy_data()
        if migrated:
            get_app_logger().info(f"已迁移旧数据: {', '.join(migrated)}")
    except Exception as e:
        # 日志记录失败时静默，避免掩盖主流程
        safe_log_exception("main", f"_main 忽略异常: {e}", "warning")

    # 应用初始化状态：port 与初始化标记
    # 说明：api_token / console / install_state / settings 等状态在
    # AppContext.__init__ 与包 __init__ 中已与 state 保持同步，此处无需重复赋值
    with contextlib.suppress(Exception):
        ctx = AppContext.instance()
        ctx.port = DEFAULT_PORT
        ctx.mark_initialized()
        # 加载磁盘设置（迁移完成后从 APP_DATA_DIR/settings.json 恢复上次状态：
        # server_dir、installed_version、历史目录、ignore_ssl 等）
        load_settings()
        # 多实例：注册表为空时收录当前目录，并让 ctx 指向当前实例的进程/控制台
        from .server import restore_running_instances, sync_active_instance

        sync_active_instance()
        restore_running_instances()

    # windowed(exe无控制台)模式下 stdout/stderr 为 None，需重定向
    if sys.stdout is None:
        sys.stdout = io.StringIO()
    if sys.stderr is None:
        sys.stderr = io.StringIO()

    # 单实例检测（Windows: 命名互斥量；Linux: 文件锁）
    lock_handle, kernel32, stale_handle = _acquire_single_instance()
    if stale_handle is not None:
        # Windows：互斥量已存在——先等待让首个实例完成 HTTP 服务器绑定（防止竞态条件）
        time.sleep(1.5)
        # 多次探测是否真有实例在运行（每次间隔 0.5 秒，共 3 次）
        found = False
        for retry in range(3):
            if _probe_running_instance():
                found = True
                break
            if retry < 2:
                time.sleep(0.5)
        if found:
            # 已有实例在运行：释放旧互斥量句柄并退出（由首个实例持有锁）
            with contextlib.suppress(Exception):
                kernel32.CloseHandle(stale_handle)
            return
        # 多次探测后仍未找到运行中的实例，说明是残留互斥量：
        # 释放旧句柄（系统回收互斥量）后重新创建，继续本次启动
        with contextlib.suppress(Exception):
            kernel32.CloseHandle(stale_handle)
        lock_handle, kernel32, stale_handle = _acquire_single_instance()
        with contextlib.suppress(Exception):
            get_app_logger().info("检测到残留互斥量，已清理并重新创建")
    elif lock_handle is None:
        # Linux：锁被占用（已有实例运行）；或 Windows 创建异常
        time.sleep(1.5)
        found = False
        for retry in range(3):
            if _probe_running_instance():
                found = True
                break
            if retry < 2:
                time.sleep(0.5)
        if found:
            return
        # 未探测到运行实例：Linux 文件锁随进程退出自动释放，正常不会到此；
        # 若确实无法获取锁，回退到端口探测兜底
        if _probe_running_instance():
            return
        safe_log_exception("main", "无法获取单实例锁，继续启动（风险：可能多实例运行）", "warning")

    # 兜底：探测默认端口（锁获取异常时）
    if lock_handle is None:
        try:
            probe = urllib.request.urlopen(f"http://127.0.0.1:{DEFAULT_PORT}/api/health", timeout=2)
            data = json.loads(probe.read().decode("utf-8", "ignore"))
            if data.get("app") == APP_MARKER:
                open_browser_with_retry(f"http://127.0.0.1:{DEFAULT_PORT}/")
                return
        except Exception as e:
            safe_log_exception("main", f"操作失败: {e}", "warning")

    # 绑定端口：远程管理启用且已设置密码时监听 0.0.0.0，否则保持仅本机
    from . import remote as remote_mod

    bind_host = "0.0.0.0" if remote_mod.enabled() else "127.0.0.1"
    httpd = None
    port = DEFAULT_PORT
    for port in range(DEFAULT_PORT, DEFAULT_PORT + 20):
        try:
            httpd = ThreadingHTTPServer((bind_host, port), Handler)
            break
        except OSError:
            continue
    if httpd is None:
        print("无法绑定端口，程序退出")
        return
    if bind_host == "0.0.0.0":
        print(f"远程管理已启用：http://{remote_mod.primary_lan_ip()}:{port}/")
    else:
        settings = AppContext.instance().settings
        if settings.get("remote_enabled") and not remote_mod.configured():
            print("远程管理开关已打开但未设置密码，已回退为仅本机监听")

    # 保存到全局状态

    AppContext.instance().httpd = httpd

    # 启动定时任务调度器（定时重启/备份/公告）
    with contextlib.suppress(Exception):
        start_scheduler()

    # 异步检查软件更新（不阻塞启动，结果缓存供前端使用）
    with contextlib.suppress(Exception):
        check_app_update_async(force=False, ignore_ssl=AppContext.instance().settings.get("ignore_ssl", False))

    url = f"http://127.0.0.1:{port}/"
    print(f"管理界面: {url}")

    # 系统托盘
    tray = None
    try:

        def _tray_toggle():
            try:
                p = get_server_proc()
                if p.running:
                    p.stop()
                else:
                    p.server_dir = resolve_server_dir()
                    p.start()
            except Exception as e:
                safe_log_exception("main", f"操作失败: {e}", "warning")
                # 托盘是"无窗口"入口，失败必须用气泡告知，否则用户只会看到
                # "点了没反应"（例如端口被占用、服务器未安装）
                with contextlib.suppress(Exception):
                    if tray is not None:
                        tray.notify(tr_msg("启动服务器失败", "Failed to start server"), str(e))

        def _tray_exit():
            """系统托盘退出：停止服务器、停止托盘、关闭 HTTP 服务器、退出程序。"""
            import os

            try:
                # 1. 停止定时任务调度器
                with contextlib.suppress(Exception):
                    stop_scheduler()

                # 2. 停止服务器进程
                try:
                    from .server import get_server_proc, server_running, stop_all_instances

                    if server_running():
                        p = get_server_proc()
                        if p:
                            p.stop(wait=8)
                    stop_all_instances(wait=8)
                except Exception as e:
                    print(f"停止服务器进程失败: {e}")

                # 3. 停止系统托盘
                try:
                    if tray:
                        tray.stop()
                except Exception as e:
                    print(f"停止系统托盘失败: {e}")

                # 4. 关闭 HTTP 服务器
                try:
                    if httpd:
                        httpd.shutdown()
                except Exception as e:
                    print(f"关闭 HTTP 服务器失败: {e}")

                # 5. 强制退出程序
                os._exit(0)

            except Exception as e:
                safe_log_exception("main", f"关闭程序失败: {e}", "error")
                os._exit(1)

        tray = SystemTray(url, on_open=lambda: webbrowser.open(url), on_toggle=_tray_toggle, on_exit=_tray_exit)
        tray.start()
        threading.Timer(0.8, lambda: open_browser_with_retry(url)).start()
        if get_ui_lang() == "en":
            notify_title = "MbesBeacon — Minecraft Bedrock Server Manager"
            notify_body = f"Manager is running: {url}"
        else:
            notify_title = "Minecraft 基岩版服务器管理器"
            notify_body = f"管理界面已启动：{url}"
        threading.Timer(1.5, lambda: tray.notify(notify_title, notify_body) if tray else None).start()
    except Exception as e:
        safe_log_exception("main", f"_main 忽略异常: {e}", "warning")
        tray = None
        threading.Timer(0.8, lambda: open_browser_with_retry(url)).start()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        # 用户按 Ctrl+C 退出，走 finally 清理流程
        pass
    finally:
        if tray:
            with contextlib.suppress(Exception):
                tray.stop()
        with contextlib.suppress(Exception):
            stop_scheduler()
        try:
            p = get_server_proc()
            if p.running:
                p.stop(wait=8)
            from .server import stop_all_instances

            stop_all_instances(wait=8)
        except Exception as e:
            safe_log_exception("main", f"操作失败: {e}", "warning")
        # 释放单实例锁（Windows: 互斥量；Linux: 文件锁）
        _release_single_instance(lock_handle, kernel32)


def main():
    """程序入口，带崩溃日志和错误提示。"""

    try:
        _main()
    except Exception:
        import traceback

        log_path = os.path.join(LOGS_DIR, "crash.log")
        try:
            with open(log_path, "a", encoding="utf-8") as f:
                f.write("\n===== {} =====\n".format(time.strftime("%Y-%m-%d %H:%M:%S")))
                f.write(f"App: {APP_TITLE} v{APP_VERSION}\n")
                f.write("Python: {}\n".format(sys.version.replace("\n", " ")))
                f.write(f"OS: {sys.platform} / {os.name}\n")
                f.write("Server dir: %s\n" % (AppContext.instance().settings.get("server_dir", "") or "(未设置)"))
                f.write(f"Installed: {installed()}\n")
                f.write(f"Server running: {server_running()}\n")
                f.write("---- Traceback ----\n")
                f.write(traceback.format_exc())
        except Exception as e:
            safe_log_exception("main", f"操作失败: {e}", "warning")
        try:
            err_msg = traceback.format_exc()
            err_lines = [line for line in err_msg.strip().split("\n") if line.strip()]
            err_summary = err_lines[-1] if err_lines else "未知错误"
            if IS_WINDOWS:
                # Windows：弹出原生消息框
                import ctypes

                ctypes.windll.user32.MessageBoxW(
                    0,
                    f"程序启动失败：{err_summary}\n\n崩溃日志已保存至：\n{log_path}\n\n请将日志反馈给开发者。",
                    "Minecraft 基岩版服务器管理器 - 启动失败",
                    0x10,
                )
            else:
                # Linux（无桌面环境或终端启动）：输出到 stderr 与日志
                print(f"[MbesBeacon] 程序启动失败：{err_summary}", file=sys.stderr)
                print(f"[MbesBeacon] 崩溃日志已保存至：{log_path}", file=sys.stderr)
        except Exception as e:
            safe_log_exception("main", f"操作失败: {e}", "warning")
        raise


if __name__ == "__main__":
    main()
