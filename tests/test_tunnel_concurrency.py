"""穿透客户端并发启动：只能成功一个，不能产生不受管理的孤儿进程。"""

import threading
import unittest
from unittest import mock

from bedrock_server_manager import tunnel


class _FakeProc:
    pid = 12345
    stdout = None
    returncode = None

    def poll(self):
        return None

    def terminate(self):
        self.returncode = 0

    def kill(self):
        self.returncode = 0

    def wait(self, timeout=None):
        return 0


class TestTunnelConcurrentStart(unittest.TestCase):
    def test_concurrent_start_only_spawns_once(self):
        manager = tunnel.TunnelManager()
        fake = _FakeProc()
        barrier = threading.Barrier(2)
        results = []

        def worker():
            barrier.wait()
            try:
                manager.start(19132, provider="playit", command="playit")
                results.append("ok")
            except tunnel.TunnelError:
                results.append("busy")

        with (
            mock.patch.object(
                tunnel, "config", return_value={"provider": "playit", "command": "playit", "address_regex": ""}
            ),
            mock.patch.object(tunnel, "PROVIDERS", {"playit"}),
            mock.patch.object(tunnel, "build_command", return_value=["playit"]),
            mock.patch.object(tunnel.subprocess, "Popen", return_value=fake) as popen,
        ):
            threads = [threading.Thread(target=worker) for _ in range(2)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(timeout=5)
        self.assertEqual(sorted(results), ["busy", "ok"])
        self.assertEqual(popen.call_count, 1, "并发启动只能创建一次子进程")
        manager._proc = None


if __name__ == "__main__":
    unittest.main(verbosity=2)
