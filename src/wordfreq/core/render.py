"""词频表格渲染(对齐借助同系列微库 cjktable)。"""

from __future__ import annotations

from cjktable import table as cjk_table

_BAR_WIDTH = 20


def render_table(counts: list, top: int | None = None) -> str:
    """词频列表 → 对齐表格(词 / 次数 / 占比 / 分布条形)。"""
    if top is not None:
        counts = counts[:top]
    total = sum(count for _, count in counts) or 1
    largest = max(count for _, count in counts) or 1
    rows = []
    for token, count in counts:
        blocks = max(1, round(count / largest * _BAR_WIDTH)) if count else 0
        rows.append([token, count, f"{count / total * 100:.1f}%", "█" * blocks])
    return cjk_table(["词", "次数", "占比", "分布"], rows,
                     aligns=["left", "right", "right", "left"], max_col_width=30)
