"""调度线程健壮性：单条坏任务不能让整个调度器退出。"""

import tempfile
import threading
import time
import unittest
from unittest import mock

from bedrock_server_manager import scheduler


class TestSchedulerResilience(unittest.TestCase):
    def test_invalid_interval_does_not_kill_loop(self):
        with tempfile.TemporaryDirectory() as tmp:
            scheduler._scheduler_stop.clear()
            bad = [{"enabled": True, "id": "bad", "schedule_type": "interval", "interval_hours": None}]
            with (
                mock.patch.object(scheduler, "resolve_server_dir", return_value=tmp),
                mock.patch.object(scheduler, "server_running", return_value=True),
                mock.patch.object(scheduler, "load_scheduled_tasks", return_value=bad),
                mock.patch.object(scheduler, "load_scheduler_state", return_value={}),
                mock.patch.object(scheduler, "save_scheduler_state"),
                mock.patch.object(scheduler, "_execute_scheduled_task") as execute,
            ):
                thread = threading.Thread(target=scheduler._scheduler_loop, daemon=True)
                thread.start()
                time.sleep(0.25)
                self.assertTrue(thread.is_alive(), "坏任务不应让调度线程退出")
                scheduler._scheduler_stop.set()
                thread.join(timeout=3)
                self.assertFalse(thread.is_alive())
            execute.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
