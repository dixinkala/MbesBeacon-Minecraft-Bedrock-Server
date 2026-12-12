"""版本号解析与排序的单一事实来源。"""

from __future__ import annotations


def parse_version(version: str | None) -> tuple[int, int, int, int] | None:
    """严格解析四段（最多）纯数字版本号；无法解析返回 ``None``。

    ``1.20.0-beta``、``1.2rc1``、空段等一律返回 ``None``，避免被当成
    ``1.20.0`` 而误判新旧。
    """
    if not version:
        return None
    value = str(version).strip().lstrip("vV")
    if not value:
        return None
    parts: list[int] = []
    for part in value.split("."):
        if not part.isdigit():
            return None
        parts.append(int(part))
    if not parts:
        return None
    while len(parts) < 4:
        parts.append(0)
    return tuple(parts[:4])  # type: ignore[return-value]


def version_sort_key(version: str) -> tuple[int, int, int, int]:
    """排序列键：合法版本按数值排列，非法版本统一排到最低。"""
    return parse_version(version) or (0, 0, 0, 0)
