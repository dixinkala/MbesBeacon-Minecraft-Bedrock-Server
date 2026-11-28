"""应用重启后识别已运行实例：PID 持久化/附加/清理单元测试。"""

import os
import tempfile
import unittest
from unittest import mock

from bedrock_server_manager import server


class TestExternalPidHelpers(unittest.TestCase):
    def test_runtime_pid_remember_and_forget(self):
        mapping = {}
        with (
            mock.patch.object(server, "_runtime_pids", return_value=mapping),
            mock.patch.object(server, "_save_runtime_pids") as save,
        ):
            server._remember_pid(r"D:\srv\a", 1234)
            key = server._instance_key(r"D:\srv\a")
            self.assertEqual(mapping[key], 1234)
            save.assert_called_once()
            server._forget_pid(r"D:\srv\a")
            self.assertNotIn(key, mapping)

    def test_pid_alive_invalid_values(self):
        self.assertFalse(server._pid_alive(0))
        self.assertFalse(server._pid_alive(-1))
        self.assertFalse(server._pid_alive("x"))


class TestAttachExternal(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = os.path.join(self.tmp.name, "srv")
        os.makedirs(self.dir)
        self.sp = server.ServerProcess(self.dir, on_output=lambda _: None, on_state=lambda _: None)

    def tearDown(self):
        self.tmp.cleanup()

    def test_attach_running_and_stop(self):
        self.sp.attach_external(4321)
        with (
            mock.patch.object(server, "_pid_alive", return_value=True),
            mock.patch.object(server, "_pid_matches_dir", return_value=True),
        ):
            self.assertTrue(self.sp.running)
        with (
            mock.patch.object(server, "_pid_alive", return_value=True),
            mock.patch.object(server, "_pid_matches_dir", return_value=True),
            mock.patch.object(server, "_terminate_pid") as term,
            mock.patch.object(server, "_forget_pid") as forget,
        ):
            self.sp.stop(wait=0.1)
        term.assert_called_once_with(4321)
        forget.assert_called_once_with(self.dir)
        self.assertIsNone(self.sp._external_pid)

    def test_kill_dead_external_clears(self):
        self.sp.attach_external(4321)
        with (
            mock.patch.object(server, "_pid_alive", return_value=False),
            mock.patch.object(server, "_terminate_pid") as term,
            mock.patch.object(server, "_forget_pid") as forget,
        ):
            self.sp.kill()
        term.assert_not_called()
        forget.assert_called_once_with(self.dir)
        self.assertIsNone(self.sp._external_pid)

    def test_external_send_is_rejected(self):
        self.sp.attach_external(4321)
        with (
            mock.patch.object(server, "_pid_alive", return_value=True),
            mock.patch.object(server, "_pid_matches_dir", return_value=True),
            self.assertRaises(RuntimeError),
        ):
            self.sp.send("stop")


class TestRestoreRunningInstances(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = os.path.join(self.tmp.name, "srv")
        os.makedirs(self.dir)
        server._instances.clear()

    def tearDown(self):
        server._instances.clear()
        self.tmp.cleanup()

    def test_restore_attaches_matching_pid(self):
        key = server._instance_key(self.dir)
        with (
            mock.patch.object(server, "instance_dirs", return_value=[{"dir": self.dir}]),
            mock.patch.object(server, "_runtime_pids", return_value={key: 4321}),
            mock.patch.object(server, "_pid_alive", return_value=True),
            mock.patch.object(server, "_pid_matches_dir", return_value=True),
            mock.patch.object(server, "_save_runtime_pids"),
        ):
            server.restore_running_instances()
        proc = server._instances[key]["proc"]
        self.assertEqual(proc._external_pid, 4321)

    def test_restore_drops_stale_pid(self):
        key = server._instance_key(self.dir)
        with (
            mock.patch.object(server, "instance_dirs", return_value=[{"dir": self.dir}]),
            mock.patch.object(server, "_runtime_pids", return_value={key: 999999}),
            mock.patch.object(server, "_pid_alive", return_value=False),
            mock.patch.object(server, "_save_runtime_pids") as save,
        ):
            server.restore_running_instances()
        save.assert_called_once()
        self.assertNotIn(self.dir, [i.get("dir") for i in server._instances.values()])


if __name__ == "__main__":
    unittest.main(verbosity=2)
