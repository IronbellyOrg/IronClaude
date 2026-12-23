"""Two regressions of the Task 15 review (issue 1099): the empty-ledger notice and the project
row at 80 columns."""

from __future__ import annotations

from rich.cells import cell_len

from superclaude.cli.observe.render import band_lines
from tests.observe.test_progress_render import band, policy, project, row
from tests.observe.test_progress_screen import WORKTREES, banded, is_framed
from tests.observe.test_render import (
    WIDTHS,
    fixture_view,
    framed_screen_lines,
    policy_for,
)


def test_the_empty_ledger_notice_keeps_its_rows_at_every_height(fake_clock):
    """With no rows the ledger prints a two line notice: the band may not take those rows, so
    the layout path and the height of the page are those of the page without a band."""
    for width in WIDTHS:
        for height in range(8, 41):
            view = fixture_view("empty", fake_clock)
            pol = policy_for(width, height=height)
            plain = framed_screen_lines(view, pol)
            for worktrees in WORKTREES:
                lines = framed_screen_lines(banded(view, worktrees), pol)
                assert is_framed(lines) == is_framed(plain), (width, height, worktrees)
                assert len(lines) <= max(height, len(plain)), (width, height, worktrees)


def test_at_80_columns_a_partial_project_row_keeps_the_fraction_and_more_inside_the_pane():
    partial = band(
        project(active=3, unknown=1, partial=True), [row(f"i{n}") for n in range(5)]
    )
    for width in (76, 70, 60):  # 76 is the framed inner width at 80 columns
        text = band_lines(partial, policy(80), 3, width)[0].plain
        assert cell_len(text) <= width
        assert text.endswith("+3 more") and "5/10 known tasks" in text
    full = band_lines(partial, policy(80), 3, 80)[0].plain
    assert "open 5" in full and "blocked 1" in full  # nothing drops when it fits
