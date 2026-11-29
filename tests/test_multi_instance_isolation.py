"""多实例隔离回归：一个实例的操作/崩溃不得影响其它实例。"""

import os
import tempfile
import unittest
from unittest import mock

from bedrock_server_manager import backup, install


class FakeProc:
    def __init__(self, server_dir="", running=True):
        self.server_dir = server_dir
        self.running = running
        self.stopped = 0

    def stop(self, wait=10):
        self.stopped += 1
        self.running = False


class TestRestoreIsolation(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.server_b = os.path.join(self.tmp.name, "server_b")
        os.makedirs(os.path.join(self.server_b, "worlds", "Current"))
        with open(os.path.join(self.server_b, "server.properties"), "w", encoding="utf-8") as handle:
            handle.write("level-name=Current\n")
        root = backup.get_backup_root(self.server_b)
        self.backup_dir = os.path.join(root, "server_b_worlds_20260101_000000")
        os.makedirs(os.path.join(self.backup_dir, "Restored"))

    def tearDown(self):
        self.tmp.cleanup()

    def test_restore_does_not_stop_other_running_instance(self):
        active = FakeProc(os.path.join(self.tmp.name, "server_a"), running=True)
        with (
            mock.patch.object(backup, "get_server_proc", return_value=active),
            mock.patch("bedrock_server_manager.server.instance_running", return_value=False),
            mock.patch("bedrock_server_manager.server.stop_instance") as stop_other,
        ):
            ok, err = backup.restore_backup(self.backup_dir, self.server_b)
        self.assertTrue(ok, err)
        self.assertEqual(active.stopped, 0, "恢复 B 的备份不能停止当前活动的 A")
        stop_other.assert_not_called()

    def test_restore_stops_target_instance_when_it_runs(self):
        active = FakeProc(os.path.join(self.tmp.name, "server_a"), running=True)
        with (
            mock.patch.object(backup, "get_server_proc", return_value=active),
            mock.patch("bedrock_server_manager.server.instance_running", return_value=True),
            mock.patch("bedrock_server_manager.server.stop_instance") as stop_target,
        ):
            ok, err = backup.restore_backup(self.backup_dir, self.server_b)
        self.assertTrue(ok, err)
        self.assertEqual(active.stopped, 0)
        stop_target.assert_called_once_with(self.server_b)

    def test_restore_stops_active_instance_when_it_is_the_target(self):
        active = FakeProc(self.server_b, running=True)
        with (
            mock.patch.object(backup, "get_server_proc", return_value=active),
            mock.patch("bedrock_server_manager.server.instance_running", return_value=False),
        ):
            ok, err = backup.restore_backup(self.backup_dir, self.server_b)
        self.assertTrue(ok, err)
        self.assertEqual(active.stopped, 1)


class TestSelectServerDirDoesNotStopOthers(unittest.TestCase):
    def test_switching_directory_keeps_running_instances(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "srv")
            os.makedirs(target)
            from bedrock_server_manager.constants import SERVER_EXE

            with open(os.path.join(target, SERVER_EXE), "w", encoding="utf-8") as handle:
                handle.write("x")
            ctx = mock.MagicMock()
            ctx.settings = {"server_dir": "", "server_versions": {}}
            with (
                mock.patch.object(install.AppContext, "instance", return_value=ctx),
                mock.patch.object(install, "detect_server_version", return_value="1.21.0.03"),
                mock.patch.object(install, "save_settings"),
                mock.patch.object(install, "add_server_dir_history"),
                mock.patch.object(install, "get_server_proc") as get_proc,
            ):
                ok, err, _info = install.select_server_dir(target)
            self.assertTrue(ok, err)
            self.assertEqual(ctx.settings["server_dir"], target)
            get_proc.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)


class _FakeStdout:
    def __init__(self, lines=None):
        self.lines = list(lines or [])

    def readline(self):
        return self.lines.pop(0) if self.lines else b""


class _FakeChild:
    def __init__(self, returncode=None, lines=None):
        self.returncode = returncode
        self.stdout = _FakeStdout(lines)
        self.killed = False

    def poll(self):
        return self.returncode

    def wait(self, timeout=None):
        return self.returncode

    def kill(self):
        self.killed = True


class TestCrashIsolation(unittest.TestCase):
    def test_reader_crash_only_touches_its_own_process(self):
        from bedrock_server_manager import server

        states_a, states_b = [], []
        sp_a = server.ServerProcess("A", on_output=lambda _: None, on_state=states_a.append)
        sp_b = server.ServerProcess("B", on_output=lambda _: None, on_state=states_b.append)
        child_a = _FakeChild(returncode=1, lines=[b"booting\n", b""])
        child_b = _FakeChild(returncode=None)
        sp_a.proc, sp_a._start_time = child_a, 0
        sp_b.proc, sp_b._start_time = child_b, 0
        with mock.patch.object(server, "_get_settings", return_value={"auto_restart_on_crash": False}):
            sp_a._reader()
        self.assertTrue(sp_a._exit_code == 1)
        self.assertFalse(child_b.killed, "A 崩溃不能杀 B 的进程")
        self.assertIs(sp_b.proc, child_b)
        self.assertTrue(sp_b.running, "A 崩溃后 B 应仍在运行")
        self.assertEqual(states_b, [], "A 崩溃不应触发 B 的状态回调")


class TestPortConflictGuard(unittest.TestCase):
    def test_second_instance_same_port_is_rejected(self):
        from bedrock_server_manager import server

        with tempfile.TemporaryDirectory() as tmp:
            a = os.path.join(tmp, "a")
            b = os.path.join(tmp, "b")
            for d in (a, b):
                os.makedirs(d)
                from bedrock_server_manager.constants import SERVER_EXE

                with open(os.path.join(d, SERVER_EXE), "w", encoding="utf-8") as handle:
                    handle.write("x")
            running = mock.MagicMock()
            running.running = True
            server._instances.clear()
            server._instances[server._instance_key(a)] = {"dir": a, "proc": running, "console": mock.MagicMock()}
            sp = server.ServerProcess(b, on_output=lambda _: None, on_state=lambda _: None)
            with (
                mock.patch.object(server, "get_server_port", return_value=19132),
                mock.patch.object(server, "_instance_port", return_value=19132),
                mock.patch.object(server, "check_port_in_use", return_value=False),
                mock.patch.object(server.subprocess, "Popen") as popen,
                self.assertRaises(RuntimeError),
            ):
                sp.start()
            popen.assert_not_called()
            server._instances.clear()


class TestShutdownAllInstances(unittest.TestCase):
    def test_stop_all_stops_every_running_instance(self):
        from bedrock_server_manager import server

        with tempfile.TemporaryDirectory() as tmp:
            a = os.path.join(tmp, "a")
            b = os.path.join(tmp, "b")
            for d in (a, b):
                os.makedirs(d)
            pa, pb = FakeProc(a), FakeProc(b)
            server._instances.clear()
            server._instances[server._instance_key(a)] = {"dir": a, "proc": pa, "console": mock.MagicMock()}
            server._instances[server._instance_key(b)] = {"dir": b, "proc": pb, "console": mock.MagicMock()}
            server.stop_all_instances(wait=2)
            self.assertEqual(pa.stopped, 1)
            self.assertEqual(pb.stopped, 1)
            server._instances.clear()
