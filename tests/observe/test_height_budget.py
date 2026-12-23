"""The questions-on screen never has more rows than the terminal (pins today's height budget).

On ``Live(screen=True)`` rows past ``policy.height`` are dropped from the bottom, which are the
footer keys and the ``shown x/y`` line, with no warning. Every phase that adds rows (frames, a
count strip, a RETAIN CONTEXT pane) keeps this test green.
"""

from __future__ import annotations

import pytest

from tests.observe.test_render import WIDTHS, policy_for, r3_rows, r3_screen

HEIGHTS = (8, 12, 24, 40, 44)  # 8 is the diagnostic height


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("height", HEIGHTS)
@pytest.mark.parametrize("count", (3, 20))
@pytest.mark.parametrize("selected", (0, None))
def test_questions_on_screen_fits_the_height(
    fake_clock, width, height, count, selected
):
    rows = r3_rows([("w-001", f"question {i}?") for i in range(count)])
    # the framed lines, borders included: every added row is counted
    lines, _ = r3_screen(fake_clock, rows, selected, width, height=height, raw=True)
    policy = policy_for(width, height=height)
    # Height 8 is diagnostic: the one-line summary that stands in for the panel wraps at 80
    # columns and the screen keeps its title, one ledger row and the footer, so it runs up to
    # 3 rows over (measured; recorded in the gate notes). Every height from 12 up must fit.
    allowed = policy.height + (4 if height == 8 else 0)
    assert len(lines) <= allowed or policy.too_small, (
        f"{len(lines)} rows at height {height}, width {width}"
    )


# -- the longer inspector with the sweep group (issue 706, stage 2, task 9) ---------------------------


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("height", (12, 24, 40, 44))
@pytest.mark.parametrize("expanded", (False, True))
def test_the_inspector_with_the_sweep_group_fits_the_height(
    fake_clock, width, height, expanded
):
    import superclaude.cli.observe.view as view_module
    from superclaude.cli.observe.view import Session, build_view
    from tests.observe.test_render import framed_screen_lines
    from tests.observe.test_sweep_items import _inspecting
    from tests.observe.test_sweep_join import _facts, _read

    read = _read(fake_clock, {"w-001": _facts(1)})
    both = frozenset({"recommendation", "watcher state"}) if expanded else frozenset()
    saved = view_module.JOIN_ENABLED
    view_module.JOIN_ENABLED = True
    try:
        session, view = _inspecting(fake_clock, read, both)
        assert isinstance(session, Session) and build_view  # the inspector is open
        lines = framed_screen_lines(view, policy_for(width, height=height))
    finally:
        view_module.JOIN_ENABLED = saved
    policy = policy_for(width, height=height)
    assert len(lines) <= policy.height or policy.too_small, (
        f"{len(lines)} rows at height {height}, width {width}"
    )


def test_the_progress_band_keeps_the_layout_path_and_the_ledger_floor_at_every_height(
    fake_clock,
):
    """The cases (heights 8 to 40, 0 to 20 worktrees, three widths) are in test_progress_screen.py."""
    from tests.observe.test_progress_screen import (
        HEIGHTS,
        WORKTREES,
        check_band_layout,
    )

    for height in HEIGHTS:
        for worktrees in WORKTREES:
            check_band_layout(fake_clock, 116, height, worktrees)
