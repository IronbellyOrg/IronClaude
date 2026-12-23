"""The progress band on the screen (issue 1099, Task 15): both layouts, the row budget, the
golden screens and the live-screen run through the ``Collector(sweep_dir=...)`` seam."""

from __future__ import annotations

import dataclasses
import json
import os
from pathlib import Path

import pytest
from rich.cells import cell_len

from superclaude.cli.observe.adapter import LiveSource
from superclaude.cli.observe.collector import Collector
from superclaude.cli.observe.view import Session, build_view
from tests.observe.conftest import FakeDiscover, FakeRunner, make_envelope, make_rows
from tests.observe.test_progress_render import band, project, row
from tests.observe.test_render import (
    WIDTHS,
    fixture_view,
    framed_screen_lines,
    policy_for,
)

GOLDEN_DIR = Path(__file__).parent / "golden_progress"
RECORD = bool(os.environ.get("RECORD_PROGRESS_GOLDEN"))
HEIGHTS = (8, 12, 16, 24, 40)
WORKTREES = (0, 1, 3, 20)


def banded(view, worktrees: int):
    rows = [
        row(f"issue-{n:04d}", done=n % 5, total=5, retries=n % 2)
        for n in range(worktrees)
    ]
    return dataclasses.replace(
        view,
        progress=band(project(active=worktrees or 1, known_of=worktrees or 1), rows),
    )


def is_framed(lines: list[str]) -> bool:
    return any("OBSERVATION WINDOW" in line for line in lines)


def ledger_rows(view, lines: list[str]) -> int:
    ids = [r.dispatch_id for r in view.visible_rows]
    return sum(1 for line in lines if any(i in line for i in ids))


def band_lines_of(lines: list[str]) -> list[str]:
    return [ln for ln in lines if "PROJECT " in ln or "issue-0" in ln]


@pytest.mark.parametrize(
    "variant", ["base", "empty"]
)  # rows, and the empty-ledger notice
@pytest.mark.parametrize("worktrees", WORKTREES)
@pytest.mark.parametrize("height", HEIGHTS)
@pytest.mark.parametrize("width", WIDTHS)
def test_the_band_never_changes_the_layout_path_and_the_ledger_keeps_its_floor(
    fake_clock, width, height, worktrees, variant
):
    check_band_layout(fake_clock, width, height, worktrees, variant)


def check_band_layout(fake_clock, width, height, worktrees, variant="base"):
    view = fixture_view(variant, fake_clock)
    pol = policy_for(width, height=height)
    plain_lines = framed_screen_lines(view, pol)
    with_band = banded(view, worktrees)

    lines = framed_screen_lines(with_band, pol)

    assert is_framed(lines) == is_framed(plain_lines)  # the same layout path as without
    # the band adds no row beyond the height (a screen already taller than a very small height
    # stays as tall as it was)
    assert len(lines) <= max(height, len(plain_lines))
    assert all(cell_len(line) <= width for line in lines)
    floor = min(3, len(view.visible_rows)) if is_framed(lines) else 1
    if not pol.too_small:
        assert ledger_rows(view, lines) >= min(floor, ledger_rows(view, plain_lines))
    shown = band_lines_of(lines)
    assert len(shown) <= worktrees + 1
    # every band line is one screen line: the project row appears once, rows are never wrapped
    assert sum(1 for line in shown if "PROJECT " in line) <= 1
    assert all(
        "issue-" not in line or "stage" in line
        for line in shown
        if "PROJECT" not in line
    )


def test_a_screen_with_room_shows_the_whole_band_after_the_changes_line(fake_clock):
    view = banded(fixture_view("base", fake_clock), 3)
    lines = framed_screen_lines(view, policy_for(160, height=44))

    shown = band_lines_of(lines)
    assert len(shown) == 4 and "PROJECT" in shown[0]
    assert (
        "+" not in shown[0].split("PROJECT")[1].split("more")[-1]
        or "more" not in shown[0]
    )
    index = [i for i, line in enumerate(lines) if "PROJECT " in line][0]
    assert is_framed(lines) and "OBSERVATION WINDOW" in "".join(lines[:index])


def test_a_short_screen_shows_the_project_row_with_the_rest_as_more(fake_clock):
    view = banded(fixture_view("base", fake_clock), 20)
    lines = framed_screen_lines(view, policy_for(116, height=24))

    shown = band_lines_of(lines)
    assert shown and "PROJECT" in shown[0]
    assert len(shown) < 21  # not every worktree fits at this height
    hidden = 20 - (len(shown) - 1)
    assert (
        f"+{hidden} more" in shown[0]
    )  # the rest is counted on the project row, uncut


def test_the_sweep_group_off_leaves_the_screen_untouched(fake_clock):
    view = fixture_view("base", fake_clock)
    assert view.progress is None
    pol = policy_for(116, height=24)
    assert framed_screen_lines(view, pol) == framed_screen_lines(
        dataclasses.replace(view, progress=None), pol
    )


def test_below_80_columns_and_in_the_too_small_mode_no_band_is_drawn(fake_clock):
    view = banded(fixture_view("base", fake_clock), 3)
    plain = fixture_view("base", fake_clock)
    for pol in (policy_for(70, height=24), policy_for(116, height=7)):
        assert framed_screen_lines(view, pol) == framed_screen_lines(plain, pol)


# -- golden screens --------------------------------------------------------------------------

CASES = (
    (80, 10),  # the plain screen already fills these rows: budget 0, nothing changes
    (80, 14),
    (116, 24),
    (160, 40),
    (80, 24),
    (116, 12),
    (160, 12),
)


def golden_path(width: int, height: int, ascii_mode: bool) -> Path:
    return GOLDEN_DIR / f"{width}x{height}-{'ascii' if ascii_mode else 'unicode'}.txt"


@pytest.mark.parametrize("ascii_mode", [False, True], ids=["unicode", "ascii"])
@pytest.mark.parametrize(("width", "height"), CASES)
def test_golden_screens_hold_the_band(fake_clock, width, height, ascii_mode):
    # the 80 by 10 screen is the empty fixture: the base fixture's head leaves no free row there
    variant = "empty" if (width, height) == (80, 10) else "base"
    view = banded(fixture_view(variant, fake_clock), 3)
    pol = policy_for(width, height=height, ascii=ascii_mode)

    text = "\n".join(framed_screen_lines(view, pol)) + "\n"

    path = golden_path(width, height, ascii_mode)
    if RECORD:
        GOLDEN_DIR.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8")
    assert text == path.read_text(encoding="utf-8")
    if (width, height) == (80, 10):
        plain = fixture_view(variant, fake_clock)
        assert (
            text == "\n".join(framed_screen_lines(plain, pol)) + "\n"
        )  # no room: no band
        return
    assert "PROJECT " in text  # the band is on the screen
    if ascii_mode:
        assert text.isascii()
    else:
        assert "█" in text or "░" in text or "[" in text


def test_the_golden_cases_cover_both_layout_paths(fake_clock):
    paths = set()
    for width, height in CASES:
        view = banded(fixture_view("base", fake_clock), 3)
        lines = framed_screen_lines(view, policy_for(width, height=height))
        paths.add(is_framed(lines))
    assert paths == {True, False}


# -- the live screen through the collector seam ----------------------------------------------


def test_the_collector_seam_renders_the_counts_of_a_hand_built_sweep_folder(
    fake_clock, tmp_path
):
    """A live-source collector (``observe --fixture`` ignores ``--sweep-dir``) reads the folder
    itself; the screen shows the counts that the folder's document holds."""
    from tests.observe.test_progress_view import iso, progress_doc
    from tests.observe.test_sweepfile import doc

    now = fake_clock.wall()
    body = doc()
    body["collected"] = {"start": iso(now - 50), "end": iso(now - 30)}
    body["progress"] = progress_doc(fake_clock)
    (tmp_path / "latest.json").write_text(json.dumps(body), encoding="utf-8")
    runner = FakeRunner([], [(0, json.dumps(make_envelope(make_rows(2, 1), total=2)))])
    collector = Collector(
        LiveSource(runner, FakeDiscover([])), fake_clock, sweep_dir=tmp_path
    )

    result = collector.run_once()
    view = build_view(result, Session(), fake_clock, 1200.0, True)
    lines = framed_screen_lines(view, policy_for(160, height=44))

    text = "\n".join(lines)
    assert result.sweep.progress_state == "ok"
    assert "PROJECT 1 active +?" in text
    assert "3/5 known tasks" in text  # the document's own counts
    assert (view.progress.project.done, view.progress.project.total) == (3, 5)
    saved = os.environ.get("PROGRESS_SCREEN_OUT")
    if (
        saved
    ):  # the screen kept as evidence of the run (the path is the caller's choice)
        Path(saved).write_text(text + "\n", encoding="utf-8")
