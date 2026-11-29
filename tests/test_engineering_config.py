"""C 类工程化项回归：托盘状态、覆盖率/测试配置、CI 与依赖配置一致性。"""

import os
import pathlib
import re
import unittest
from unittest.mock import MagicMock, patch

from bedrock_server_manager.constants import APP_VERSION

REPO = pathlib.Path(__file__).resolve().parent.parent


class TestTrayStateTooltip(unittest.TestCase):
    """托盘 tooltip 应随服务器状态变化（NIM_MODIFY）"""

    def setUp(self):
        from bedrock_server_manager.tray import SystemTray

        self.tray = SystemTray("http://127.0.0.1:19100")
        self.tray._nid = MagicMock()
        self.tray._nid.szTip = ""

    def test_state_tooltip_text_differs_by_state(self):
        """文案必须随状态变化，且不依赖界面语言（CI 上语言可能是英文）"""
        running = self.tray._state_tooltip(True)
        stopped = self.tray._state_tooltip(False)
        self.assertNotEqual(running, stopped)
        for text in (running, stopped):
            self.assertTrue(text.strip())
            self.assertIn("MbesBeacon", text)

    @unittest.skipUnless(os.name == "nt", "NIM_MODIFY 仅 Windows")
    def test_tooltip_reflects_running(self):
        from bedrock_server_manager import tray as tray_mod

        with patch.object(tray_mod, "server_running", return_value=True):
            self.tray.refresh_state_tooltip(force=True)
        self.assertEqual(self.tray._nid.szTip, self.tray._state_tooltip(True))

    @unittest.skipUnless(os.name == "nt", "NIM_MODIFY 仅 Windows")
    def test_tooltip_reflects_stopped(self):
        from bedrock_server_manager import tray as tray_mod

        with patch.object(tray_mod, "server_running", return_value=False):
            self.tray.refresh_state_tooltip(force=True)
        self.assertEqual(self.tray._nid.szTip, self.tray._state_tooltip(False))

    @unittest.skipUnless(os.name == "nt", "NIM_MODIFY 仅 Windows")
    def test_uses_nif_tip_flag(self):
        """必须把 uFlags 重置为 NIF_TIP，否则 notify() 留下的 NIF_INFO 会改错字段"""
        from bedrock_server_manager import tray as tray_mod

        self.tray._nid.uFlags = 0x10  # 模拟 notify() 之后的状态
        with patch.object(tray_mod, "server_running", return_value=True):
            self.tray.refresh_state_tooltip(force=True)
        self.assertEqual(self.tray._nid.uFlags, 0x04)

    @unittest.skipUnless(os.name == "nt", "NIM_MODIFY 仅 Windows")
    def test_skips_when_state_unchanged(self):
        """状态未变时不重复调用 shell API"""
        from bedrock_server_manager import tray as tray_mod

        with patch.object(tray_mod, "server_running", return_value=True):
            self.tray.refresh_state_tooltip(force=True)
            self.tray._nid.szTip = "sentinel"
            self.tray.refresh_state_tooltip()  # 状态相同，应直接返回
        self.assertEqual(self.tray._nid.szTip, "sentinel")

    def test_no_nid_does_not_crash(self):
        self.tray._nid = None
        self.tray.refresh_state_tooltip(force=True)  # 不抛异常即可

    def test_i18n_has_state_keys(self):
        from bedrock_server_manager.tray import _TRAY_TEXTS

        for lang in ("zh", "en"):
            self.assertIn("state_running", _TRAY_TEXTS[lang])
            self.assertIn("state_stopped", _TRAY_TEXTS[lang])


class TestPytestConfig(unittest.TestCase):
    """testpaths 应收窄到 tests/，避免误收集根目录 smoke_test.py"""

    def test_testpaths_is_tests_dir(self):
        text = (REPO / "pyproject.toml").read_text(encoding="utf-8")
        block = text.split("[tool.pytest.ini_options]", 1)[1]
        self.assertIn('testpaths = ["tests"]', block)
        self.assertNotIn('testpaths = ["."]', block)

    def test_coverage_gate_configured(self):
        text = (REPO / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn("[tool.coverage.report]", text)
        m = re.search(r"fail_under\s*=\s*(\d+)", text)
        self.assertIsNotNone(m, "未配置覆盖率下限")
        self.assertEqual(int(m.group(1)), 85, "覆盖率下限必须与当前严格门禁一致")


class TestCIConfig(unittest.TestCase):
    """CI 应包含前端测试步骤，并把覆盖率门禁交给 pytest"""

    def setUp(self):
        self.text = (REPO / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")

    def test_frontend_job_exists(self):
        self.assertIn("node --test", self.text)
        self.assertIn("tests/js/**/*.test.mjs", self.text)

    def test_build_depends_on_frontend(self):
        m = re.search(r"needs:\s*\[([^\]]+)\]", self.text)
        self.assertIsNotNone(m)
        self.assertIn("frontend", m.group(1))

    def test_tag_push_triggers(self):
        self.assertIn("tags:", self.text)

    def test_coverage_artifact_name_has_os(self):
        self.assertIn("coverage-report-${{ matrix.os }}-${{ matrix.python-version }}", self.text)

    def test_release_only_from_validated_tag(self):
        self.assertIn("校验发布来源与版本", self.text)
        self.assertIn("refs/tags/v", self.text)
        self.assertIn("APP_VERSION", self.text)
        self.assertIn("tag_name: ${{ github.ref_name }}", self.text)
        self.assertNotIn("inputs.create_release", self.text)
        self.assertNotIn("inputs.release_version", self.text)

    def test_release_publishes_sha256(self):
        self.assertIn("Get-FileHash", self.text)
        self.assertIn("MbesBeacon.exe.sha256", self.text)


class TestCoverageGateConfig(unittest.TestCase):
    """逐文件门槛必须覆盖嵌套模块，缺基线时不能静默放行。"""

    def setUp(self):
        self.text = (REPO / "tools" / "check_coverage.py").read_text(encoding="utf-8")

    def test_nested_important_modules_use_relative_paths(self):
        self.assertIn('"web/handler.py"', self.text)
        self.assertIn('"web/routes/post_extra.py"', self.text)
        self.assertIn("missing important module", self.text)

    def test_missing_baseline_falls_back_to_strict(self):
        self.assertIn("effective_strict", self.text)
        self.assertIn("coverage_baseline.json 不存在", self.text)


class TestDependabotConfig(unittest.TestCase):
    """ignore 需带 update-types，才只屏蔽版本更新而保留安全更新"""

    def setUp(self):
        self.text = (REPO / ".github" / "dependabot.yml").read_text(encoding="utf-8")

    def test_ignore_rules_scoped_to_version_updates(self):
        # 每个 dependency-name 之后都应紧跟 update-types
        entries = re.findall(r"- dependency-name: \"([^\"]+)\"\n(\s+)", self.text)
        self.assertTrue(entries, "未找到 ignore 规则")
        for name, _indent in entries:
            idx = self.text.index(f'- dependency-name: "{name}"')
            following = self.text[idx : idx + 200]
            self.assertIn("update-types:", following, f"{name} 的 ignore 规则未限定 update-types")

    def test_keeps_pinned_deps(self):
        for dep in ("pyinstaller", "ruff"):
            self.assertIn(dep, self.text)


class TestFrontendTestSuite(unittest.TestCase):
    """前端测试文件应存在并覆盖关键回归点"""

    def setUp(self):
        self.path = REPO / "tests" / "js" / "frontend.test.mjs"

    def test_file_exists(self):
        self.assertTrue(self.path.is_file(), "缺少前端测试文件")

    def test_covers_known_regressions(self):
        src = self.path.read_text(encoding="utf-8")
        for keyword in ("esc", "highlightLog", "packCardHtml", "renderConfig", "showConfirm", "filterConsole"):
            self.assertIn(keyword, src, f"前端测试未覆盖 {keyword}")


class TestNoSilentExceptionSwallow(unittest.TestCase):
    """B2 第 2 步的产物：不应再出现"捕获 Exception 但完全不记日志"的块"""

    def test_no_fully_silent_handlers_in_core(self):
        import ast

        pkg = REPO / "bedrock_server_manager"
        log_calls = {"safe_log_exception", "print", "log_debug", "log_info", "log_warning", "log_error"}
        offenders = []
        for path in pkg.rglob("*.py"):
            if path.name == "app_logger.py":
                continue  # 日志模块自身必须能静默
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if not isinstance(node, ast.ExceptHandler):
                    continue
                if node.type is not None and not (isinstance(node.type, ast.Name) and node.type.id == "Exception"):
                    continue
                logged = False
                for stmt in ast.walk(node):
                    if isinstance(stmt, ast.Raise):
                        logged = True
                    if isinstance(stmt, ast.Call):
                        fn = stmt.func
                        name = getattr(fn, "id", None) or getattr(fn, "attr", None)
                        if name in log_calls:
                            logged = True
                if not logged:
                    offenders.append(f"{path.name}:{node.lineno}")
        # 允许少量历史存量，但不能无限增长
        self.assertLessEqual(len(offenders), 15, f"静默吞异常增多: {offenders}")


class TestInAppHelpLicense(unittest.TestCase):
    """内置使用帮助必须带 MIT 版权声明（中英各一份）"""

    def setUp(self):
        self.html = (REPO / "bedrock_server_manager" / "web" / "index.html").read_text(encoding="utf-8")

    def test_chinese_help_has_mit_notice(self):
        block = self.html.split("const HELP=`", 1)[1].split("`;", 1)[0]
        for expected in (
            "MIT 许可证",
            "Copyright (c) 2026 MbesBeacon Contributors",
            "blob/main/LICENSE",
        ):
            self.assertIn(expected, block, f"中文帮助缺少 {expected}")

    def test_english_help_has_mit_notice(self):
        line = next(ln for ln in self.html.splitlines() if ln.startswith("const I18N_HELP_EN"))
        for expected in (
            "Released under the MIT License",
            "Copyright (c) 2026 MbesBeacon Contributors",
            "blob/main/LICENSE",
        ):
            self.assertIn(expected, line, f"英文帮助缺少 {expected}")


class TestWindowsFileVersion(unittest.TestCase):
    """version_info.txt 的数值版本与字符串版本都必须跟随 APP_VERSION。

    只改字符串会导致资源管理器"文件版本"仍显示旧值（FileVersionRaw 取自
    FixedFileInfo 的 filevers/prodvers），v1.0.26 曾因此翻车。
    """

    def setUp(self):
        self.text = (REPO / "version_info.txt").read_text(encoding="utf-8")
        self.version = APP_VERSION

    def _expected_tuple(self) -> str:
        parts = [int(p) for p in self.version.split(".")]
        while len(parts) < 4:
            parts.append(0)
        return "(" + ", ".join(str(p) for p in parts) + ")"

    def test_fixed_file_info_matches_app_version(self):
        expected = self._expected_tuple()
        for key in ("filevers", "prodvers"):
            match = re.search(rf"{key}=\(([^)]*)\)", self.text)
            self.assertIsNotNone(match, f"version_info.txt 缺少 {key}")
            actual = "(" + match.group(1) + ")"
            self.assertEqual(actual, expected, f"{key} 未跟随 APP_VERSION")

    def test_string_versions_match_app_version(self):
        expected = f"{self.version}.0" if self.version.count(".") == 2 else self.version
        for key in ("FileVersion", "ProductVersion"):
            match = re.search(rf"StringStruct\(u'{key}', u'([^']+)'\)", self.text)
            self.assertIsNotNone(match, f"version_info.txt 缺少 {key}")
            self.assertEqual(match.group(1), expected, f"{key} 字符串未跟随 APP_VERSION")


class TestWikiDocuments(unittest.TestCase):
    """docs/wiki 是完整说明的唯一来源，内置帮助只保留速查"""

    def setUp(self):
        self.wiki = REPO / "docs" / "wiki"

    def test_index_links_every_page(self):
        zh_index = (self.wiki / "README.md").read_text(encoding="utf-8")
        en_index = (self.wiki / "English.md").read_text(encoding="utf-8")
        pages = sorted(p.name for p in self.wiki.glob("*.md") if p.name != "README.md")
        self.assertGreaterEqual(len(pages), 25, "wiki 页面过少（应含中英各 12 章 + English 首页）")
        for name in pages:
            if name == "English.md":
                self.assertIn("(English.md)", zh_index, "中文索引未链接英文首页")
                continue
            index = en_index if name.startswith("en-") else zh_index
            self.assertIn(f"({name})", index, f"wiki 索引未链接 {name}")

    def test_pages_link_back_to_index(self):
        for page in self.wiki.glob("*.md"):
            if page.name == "README.md":
                continue
            text = page.read_text(encoding="utf-8")
            expected = "(English.md)" if page.name.startswith("en-") else "(README.md)"
            self.assertIn(expected, text, f"{page.name} 缺少返回索引链接")

    def test_in_app_help_points_to_wiki(self):
        html = (REPO / "bedrock_server_manager" / "web" / "index.html").read_text(encoding="utf-8")
        for marker in ("tree/main/docs/wiki", "📚 完整文档", "📚 Full manual"):
            self.assertIn(marker, html, f"内置帮助缺少 {marker}")


class TestReadmeNoStaleCounts(unittest.TestCase):
    """README 不应硬编码测试数量：用例数持续增长，静态数字必然过期"""

    def setUp(self):
        self.docs = {
            "README.md": (REPO / "README.md").read_text(encoding="utf-8"),
            "README_EN.md": (REPO / "README_EN.md").read_text(encoding="utf-8"),
        }

    def test_no_static_tests_badge(self):
        for name, text in self.docs.items():
            self.assertNotRegex(text, r"img\.shields\.io/badge/tests-", f"{name} 仍有静态 tests 徽章")

    def test_no_hardcoded_test_counts(self):
        patterns = (r"\d+\s*个用例", r"\d+\s*个测试文件", r"\d+\s*test cases", r"\d+\s*test files")
        for name, text in self.docs.items():
            for pattern in patterns:
                self.assertIsNone(re.search(pattern, text), f"{name} 仍硬编码测试数量: {pattern}")

    def test_help_row_points_to_wiki(self):
        for name, text in self.docs.items():
            self.assertIn("GitHub Wiki", text, f"{name} 的使用帮助说明未指向 Wiki")


if __name__ == "__main__":
    unittest.main(verbosity=2)
