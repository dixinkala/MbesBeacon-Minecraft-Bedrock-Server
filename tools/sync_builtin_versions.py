"""从自建版本清单生成内置快照，并同步前端兜底版本列表。

内置快照（`bedrock_server_manager/builtin_versions.py`）是离线兜底：自建清单
取不到时，程序用这份数据保证版本下拉框和"是否官方版本"判断仍可用。
前端 `web/index.html` 的 `FALLBACK_VERSIONS` 与该快照必须保持一致
（`tests/test_version_sources.py` 会校验），因此两处由同一工具生成。

用法：
    python tools/sync_builtin_versions.py             # 拉清单并重写快照与前端列表
    python tools/sync_builtin_versions.py --check     # 只检查是否落后（CI 用）
    python tools/sync_builtin_versions.py --from PATH # 用本地 versions.json 生成
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import urllib.request
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET = ROOT / "bedrock_server_manager" / "builtin_versions.py"
FRONTEND = ROOT / "bedrock_server_manager" / "web" / "index.html"
MANIFEST_URL = "https://raw.githubusercontent.com/dixinkala/mbesbeacon-bds-versions/main/versions.json"
USER_AGENT = "MbesBeacon (+https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server)"
SNAPSHOT_DATE_RE = re.compile(r'BUILTIN_VERSIONS_SNAPSHOT = "[^"]*"')
FRONTEND_RE = re.compile(r"(const FALLBACK_VERSIONS=\[)(.*?)(\];)", re.S)
FRONTEND_DEFAULT_COUNT = 12


def strip_snapshot_date(text: str) -> str:
    """移除快照日期行，只比较实际版本内容。

    ``--check`` 不应因为跨天而失败：快照日期每天都会变，但版本数据没变
    时仍应视为最新。测试与 CI 都使用同一规则。
    """
    return SNAPSHOT_DATE_RE.sub('BUILTIN_VERSIONS_SNAPSHOT = ""', text)


def snapshot_date(text: str) -> str:
    """提取快照日期；缺失时返回 ``未知``。"""
    match = SNAPSHOT_DATE_RE.search(text)
    return match.group(0).split('"')[1] if match else "未知"


def fetch_manifest(source: str) -> dict:
    if source.startswith(("http://", "https://")):
        req = urllib.request.Request(source, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
    else:
        raw = pathlib.Path(source).read_bytes()
    data = json.loads(raw.decode("utf-8", "ignore"))
    if not isinstance(data, dict):
        raise SystemExit("清单根节点必须是对象")
    for platform in ("windows", "linux"):
        if not isinstance(data.get(platform), dict):
            raise SystemExit(f"清单缺少 {platform} 段")
    return data


def render(manifest: dict, snapshot_date: str | None = None) -> str:
    snapshot = snapshot_date or datetime.now(timezone.utc).strftime("%Y-%m-%d")

    def lines(values: list[str], indent: str = "            ") -> str:
        return "\n".join(f'{indent}"{value}",' for value in values)

    blocks = []
    for platform in ("windows", "linux"):
        info = manifest[platform]
        blocks.append(
            f'    "{platform}": {{\n'
            f'        "stable": "{info.get("stable", "")}",\n'
            f'        "preview": "{info.get("preview", "")}",\n'
            f'        "versions": [\n{lines(list(info.get("versions") or []))}\n        ],\n'
            f'        "preview_versions": [\n{lines(list(info.get("preview_versions") or []))}\n        ],\n'
            f"    }},"
        )
    body = "\n".join(blocks)
    return (
        '"""内置 BDS 版本快照（离线兜底，请勿手改）。\n'
        "\n"
        "由 tools/sync_builtin_versions.py 从自建版本清单生成：\n"
        f"    {MANIFEST_URL}\n"
        "\n"
        "程序在自建清单取不到时使用本快照，保证版本列表与\n"
        '"是否官方版本"判断仍可用。更新方式：\n'
        "    python tools/sync_builtin_versions.py\n"
        '"""\n'
        "\n"
        f'BUILTIN_VERSIONS_SNAPSHOT = "{snapshot}"\n'
        "\n"
        "BUILTIN_VERSIONS = {\n"
        f"{body}\n"
        "}\n"
    )


def frontend_versions(text: str) -> list[str]:
    """读取 index.html 里现有的兜底版本列表。"""
    match = FRONTEND_RE.search(text)
    return re.findall(r'"([0-9.]+)"', match.group(2)) if match else []


def render_frontend(manifest: dict, count: int = FRONTEND_DEFAULT_COUNT) -> str:
    """生成前端 FALLBACK_VERSIONS 的数组正文（最新在前，每行 4 个）。"""
    versions = list(manifest["windows"].get("versions") or [])
    picked = list(reversed(versions))[:count]
    rows = []
    for start in range(0, len(picked), 4):
        chunk = picked[start : start + 4]
        row = "  " + ",".join(f'"{value}"' for value in chunk)
        if start + 4 < len(picked):
            row += ","
        rows.append(row)
    return "\n" + "\n".join(rows) + "\n"


def apply_frontend(text: str, body: str) -> str:
    """把新的数组正文写回 index.html；找不到锚点时原样返回。"""
    if not FRONTEND_RE.search(text):
        return text
    return FRONTEND_RE.sub(lambda m: m.group(1) + body + m.group(3), text, count=1)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="生成内置版本快照并同步前端兜底列表")
    parser.add_argument("--check", action="store_true", help="只检查是否落后于线上清单")
    parser.add_argument("--from", dest="source", default=MANIFEST_URL, help="清单来源（URL 或本地路径）")
    args = parser.parse_args(argv)

    manifest = fetch_manifest(args.source)
    expected = render(manifest)

    current = TARGET.read_text(encoding="utf-8") if TARGET.exists() else ""
    html = FRONTEND.read_text(encoding="utf-8") if FRONTEND.exists() else ""
    count = len(frontend_versions(html)) or FRONTEND_DEFAULT_COUNT
    expected_html = apply_frontend(html, render_frontend(manifest, count))

    snapshot_ok = strip_snapshot_date(current) == strip_snapshot_date(expected)
    frontend_ok = html == expected_html

    if args.check:
        if snapshot_ok and frontend_ok:
            print(f"内置快照内容已是最新（快照日期：{snapshot_date(current)}）")
            return 0
        stale = []
        if not snapshot_ok:
            stale.append("builtin_versions.py")
        if not frontend_ok:
            stale.append("web/index.html 的 FALLBACK_VERSIONS")
        print(
            "内置快照落后：请运行 python tools/sync_builtin_versions.py\n"
            f"  待更新：{', '.join(stale)}\n"
            f"  线上 stable={manifest['windows']['stable']}，"
            f"versions={len(manifest['windows']['versions'])}",
            file=sys.stderr,
        )
        return 1

    TARGET.write_text(expected, encoding="utf-8", newline="\n")
    if html and html != expected_html:
        FRONTEND.write_text(expected_html, encoding="utf-8", newline="\n")
    print(
        f"已写入 {TARGET.relative_to(ROOT)}: "
        f"windows stable={manifest['windows']['stable']} "
        f"({len(manifest['windows']['versions'])} 稳定版 / "
        f"{len(manifest['windows']['preview_versions'])} 预览版)"
    )
    print(f"已同步 {FRONTEND.relative_to(ROOT)} 的 FALLBACK_VERSIONS（{count} 个）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
