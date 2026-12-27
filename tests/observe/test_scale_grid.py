"""Scale grid: the nine size cells and the six cases, rendered at 160, 116 and 80 columns.

The session and Run counts here are synthetic test inputs, nothing more. Each render test checks
that every line fits the width, the visible ``collected N / reported N`` line, and that no row is
dropped silently (the footer ``shown X/Y`` total, or a line that names the loss).
"""
# ruff: noqa: E741  (``l`` is a screen line in the comprehensions below)

from __future__ import annotations

import copy
import dataclasses
import json
import re
from datetime import datetime, timezone

import pytest
from rich.cells import cell_len

from superclaude.cli.observe.adapter import LiveSource
from superclaude.cli.observe.collector import Collector
from superclaude.cli.observe.view import Session, build_view
from superclaude.contracts.progress import parse_consumer
from tests.observe.conftest import (
    FakeDiscover,
    FakeRunner,
    make_envelope,
    make_rows,
    strip_sgr,
)
from tests.observe.test_render import (
    WIDTHS,
    fixture_view,
    policy_for,
    printed,
    screen_lines,
)
from tests.observe.test_sweep_join import _facts, _read

CELLS = [(n, r) for n in (50, 80, 100) for r in (5, 8, 10)]
CASES = [
    "uneven",
    "shared-unmapped",
    "historical",
    "duplicate-out-of-order",
    "stale",
    "missing-fields",
]


# -- one helper per case: rows in, rows out -----------------------------------------------------------


def uneven_rows(rows, n_runs):
    """Run 0 owns 60% of the sessions; the other Runs share the rest."""
    for i, row in enumerate(rows):
        others = n_runs - 1
        row["runId"] = "run-0" if i < len(rows) * 6 // 10 else f"run-{1 + i % others}"
    return rows


def shared_unmapped_rows(rows, n_runs):
    """Rows 0 and 1 share one worktree, row 2 has no worktree id, the rest have their own."""
    for i, row in enumerate(rows):
        row["resource"] = {
            "id": f"res-{i:03d}",
            "ownershipState": "owned",
            "releaseState": "held",
            "worktreeId": "wt-shared" if i < 2 else f"wt-{i:03d}",
            "ownerDispatchId": row["dispatchId"],
            "originDispatchId": row["dispatchId"],
            "recoveryAttemptCount": 0,
        }
    del rows[2]["resource"]["worktreeId"]
    return rows


def historical_rows(rows, n_runs):
    """Every fourth row ends as released, retained or orphaned."""
    ends = ["released", "retained", "orphaned"]
    for i, row in enumerate(rows):
        if i % 4 == 1:
            row["terminalState"] = ends[(i // 4) % 3]
            row["workerState"] = "exited"
            row["projection"]["liveness"]["verdict"] = "ended"
    return rows


def duplicate_rows(rows, n_runs):
    """Row 1 repeats row 0's dispatchId with an earlier observedAt (an out-of-order repeat)."""
    rows[1] = copy.deepcopy(rows[0])
    earlier = "2026-11-08T11:00:00Z"
    rows[1]["projection"]["liveness"]["observedAt"] = earlier
    rows[1]["projection"]["evidence"]["lastObservedAt"] = earlier
    return rows


def missing_field_rows(rows, n_runs):
    """Row 0 has no dispatchId, row 1 no runId, row 2 no taskId."""
    del rows[0]["dispatchId"]
    del rows[1]["runId"]
    del rows[2]["taskId"]
    return rows


ROW_CASES = {
    "even": lambda rows, n_runs: rows,  # the make_rows output as it comes
    "uneven": uneven_rows,
    "shared-unmapped": shared_unmapped_rows,
    "historical": historical_rows,
    "duplicate-out-of-order": duplicate_rows,
    "missing-fields": missing_field_rows,
}


def case_view(clock, case, n_rows, n_runs):
    """The view of ``case`` built from ``make_rows(n_rows, n_runs)``; ``stale`` reads twice, and
    the second read fails after a good first read."""
    rows = make_rows(n_rows, n_runs)
    if case == "stale":
        good = (0, json.dumps(make_envelope(rows, total=n_rows)))
        runner = FakeRunner([], [good, (1, "boom")])
        collector = Collector(LiveSource(runner, FakeDiscover([])), clock)
        collector.run_once()
        return build_view(collector.run_once(), Session(), clock)
    rows = ROW_CASES[case](rows, n_runs)
    runner = FakeRunner([], [(0, json.dumps(make_envelope(rows, total=n_rows)))])
    result = Collector(LiveSource(runner, FakeDiscover([])), clock).run_once()
    return build_view(result, Session(), clock)


def collected_for(case, n_rows):
    """The ``collected N / reported N`` line each case must show. A repeated dispatchId is one
    session; the other cases collect every row."""
    n = n_rows - 1 if case == "duplicate-out-of-order" else n_rows
    return f"collected {n} / reported {n_rows}"


def ended_count(n_rows, n_runs):
    """How many rows the screen hides as historical: the released and retained ones (an
    orphaned row stays on the list)."""
    rows = historical_rows(make_rows(n_rows, n_runs), n_runs)
    return sum(1 for r in rows if r["terminalState"] in ("released", "retained"))


# -- shared checks ------------------------------------------------------------------------------------


def footer_total(lines):
    """The ``(shown, total)`` pair of the one footer line."""
    footer = [l for l in lines if re.search(r"shown \d+/\d+$", l)]
    assert len(footer) == 1
    return tuple(map(int, re.search(r"shown (\d+)/(\d+)$", footer[0]).groups()))


def check_screen(lines, width, collected, total, loss_line=None):
    """Fits the width; shows the exact counts line; the footer total is every row the screen
    does not name as lost."""
    assert all(cell_len(line) <= width for line in lines), [
        l for l in lines if cell_len(l) > width
    ]
    assert any(l.startswith(collected) for l in lines), collected
    shown, footer_y = footer_total(lines)
    assert footer_y == total and shown <= footer_y
    if loss_line is not None:
        assert any(loss_line in l for l in lines), loss_line


# -- the nine size cells: NO_COLOR and ASCII renders ----------------------------------------------------------


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("n_rows,n_runs", CELLS)
def test_size_cell_renders_with_no_color(fake_clock, n_rows, n_runs, width):
    view = case_view(fake_clock, "even", n_rows, n_runs)
    policy = policy_for(width, height=30, no_color=True)
    check_screen(
        screen_lines(view, policy),
        width,
        f"collected {n_rows} / reported {n_rows}",
        n_rows,
    )
    out = printed(view, policy)
    assert all(cell_len(line) <= width for line in strip_sgr(out).splitlines())
    # NO_COLOR draws the same text as the coloured screen, only without styles
    assert strip_sgr(out) == strip_sgr(printed(view, policy_for(width, height=30)))


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("n_rows,n_runs", CELLS)
def test_size_cell_renders_in_ascii(fake_clock, n_rows, n_runs, width):
    view = case_view(fake_clock, "even", n_rows, n_runs)
    policy = policy_for(width, height=30, ascii=True)
    lines = screen_lines(view, policy)
    check_screen(lines, width, f"collected {n_rows} / reported {n_rows}", n_rows)
    out = printed(view, policy)
    assert out.isascii() and "\n".join(lines).isascii()
    assert all(cell_len(line) <= width for line in strip_sgr(out).splitlines())


# -- the six cases at each of the nine size cells ---------------------------------------------------------


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("n_rows,n_runs", CELLS)
@pytest.mark.parametrize("case", CASES)
def test_case_at_size_cell_fits_counts_and_drops_no_row_silently(
    fake_clock, case, n_rows, n_runs, width
):
    view = case_view(fake_clock, case, n_rows, n_runs)
    lines = screen_lines(view, policy_for(width, height=30))
    total, loss_line = n_rows, None
    if case == "historical":
        ended = ended_count(n_rows, n_runs)
        total, loss_line = n_rows - ended, f"{ended} historical hidden (h)"
    elif case == "duplicate-out-of-order":
        total, loss_line = n_rows - 1, "1 duplicate rows ignored"
    elif case == "stale":
        loss_line = "worker-list FAILED (exit 1)"
    check_screen(lines, width, collected_for(case, n_rows), total, loss_line)


@pytest.mark.parametrize("width", WIDTHS)
def test_uneven_fixture_variant_renders_at_its_own_cell(fake_clock, width):
    view = fixture_view("uneven", fake_clock)
    lines = screen_lines(view, policy_for(width, height=30))
    # 26 of the 80 sessions are historical: the footer total is 54 and the screen names the 26
    check_screen(
        lines, width, "collected 80 / reported 80", 54, "26 historical hidden (h)"
    )


# -- the ambiguous-join case (issue 706, stage 2, task 10) -----------------------------------------------
# A dispatch id that appears twice in the sweep file: the reader drops both copies, so the row reads
# "unknown (no sweep row)", and "sweep rows N" counts the valid rows minus both copies. The session and
# Run counts are synthetic test inputs, nothing more; each cell gets its own sweep folder, written by
# the test under the one name the reader opens.


import superclaude.cli.observe.view as view_module  # noqa: E402
from tests.observe.test_sweepfile import doc, orca_row, person_row  # noqa: E402

SWEPT = 20  # the first 20 sessions have a sweep row; w-002 appears twice in the file
MODES = (("no-color", dict(no_color=True)), ("ascii", dict(ascii=True)))


def join_view(clock, tmp_path, n_rows, n_runs, selected=None):
    """The view of the cell with the join, and the count of sweep rows the file holds."""
    rows = [orca_row(i, row_id=f"orca:w-{i:03d}") for i in range(1, SWEPT + 1)]
    rows.append(orca_row(2, row_id="orca:w-002", evidence="the second copy"))
    rows.append(
        person_row(99)
    )  # a transcript row counts in "sweep rows N" and never joins
    runs = [f"run-{i}" for i in range(n_runs)]
    sweep = doc(rows=rows, scope={"runs": runs, "root": "/repo", "worktrees": 1})
    (tmp_path / "latest.json").write_text(json.dumps(sweep), encoding="utf-8")
    envelope = make_envelope(make_rows(n_rows, n_runs), total=n_rows)
    runner = FakeRunner([], [(0, json.dumps(envelope))])
    collector = Collector(
        LiveSource(runner, FakeDiscover([])), clock, sweep_dir=tmp_path
    )
    result = collector.run_once()
    session = Session()
    if selected is not None:
        first = build_view(result, session, clock, 1200.0, True)
        identity = next(r.identity for r in first.all_rows if r.dispatch_id == selected)
        session = Session(focus="inspector", selected=identity)
    return build_view(result, session, clock, 1200.0, True), result.sweep


@pytest.mark.parametrize("mode, flags", MODES)
@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("n_rows,n_runs", CELLS)
def test_ambiguous_join_at_every_size_cell(
    fake_clock, tmp_path, monkeypatch, n_rows, n_runs, width, mode, flags
):
    monkeypatch.setattr(view_module, "JOIN_ENABLED", True)
    # 22 entries in the file: 20 distinct orca ids, one repeated id (an extra copy) and one
    # transcript row. Both copies of the repeated id are dropped: 22 - 2 = 20 valid rows.
    expected_rows = SWEPT + 1 + 1 - 2
    # the list screen: fits the width, exact counts line, no observer row dropped silently
    view, read = join_view(fake_clock, tmp_path, n_rows, n_runs)
    assert read.state == "OK" and read.sweep_rows == expected_rows
    assert read.bad_rows == 0 and "w-002" not in read.rows and "w-001" in read.rows
    lines = screen_lines(view, policy_for(width, height=30, **flags))
    check_screen(lines, width, f"collected {n_rows} / reported {n_rows}", n_rows)
    assert len(view.all_rows) == n_rows  # every observer row is still there
    # the inspector of a joined row, an ambiguous row and an unmatched row (in scope, no row)
    wide = policy_for(width, height=150, **flags)
    outcomes = {"w-001": "join: matched", "w-002": "join: unknown (no sweep row)"}
    outcomes[f"w-{SWEPT + 20:03d}"] = "join: unknown (no sweep row)"
    for dispatch, outcome in outcomes.items():
        view, _ = join_view(fake_clock, tmp_path, n_rows, n_runs, selected=dispatch)
        shown = screen_lines(view, wide)
        assert all(cell_len(ln) <= width for ln in shown)
        text = " ".join(" ".join(ln.split()) for ln in shown)
        assert outcome in text, (dispatch, outcome)
        assert (
            f"sweep rows {expected_rows}, observer rows {n_rows}, sweep cut: no" in text
        )
        if mode == "ascii":
            assert "\n".join(shown).isascii()
    assert "the second copy" not in text  # a dropped copy shows nowhere


# -- the row detail and the one-line view with per-session sources (issue 1173) ----------------

# every source, no pull request, no plan steps, no sweep row, a sweep row with none of them
SOURCE_KINDS = ("all", "no-pr", "no-steps", "no-row", "nothing")


def sourced_result(clock, n_rows, n_runs):
    """``make_rows`` sessions, the five source kinds in turn."""
    rows = make_rows(n_rows, n_runs)
    facts = {}
    for i, row in enumerate(rows):
        kind = SOURCE_KINDS[i % len(SOURCE_KINDS)]
        if kind == "no-row":
            continue
        over = dict(pr_number=i + 1, pr_title=f"title {i} " + "long " * 20)
        over["worktree_path"] = "/wt/planned"
        if kind == "no-pr":
            over.update(pr_number=None, pr_title=None)
        if kind == "no-steps":
            over["worktree_path"] = "/wt/unplanned"
        if kind == "nothing":
            over = dict(
                cls=None,
                lifecycle=None,
                issue_number=None,
                issue_url=None,
                worktree_path=None,
            )
        facts[row["dispatchId"]] = _facts(1, **over)
    stamp = datetime.fromtimestamp(clock.wall() - 30, timezone.utc)
    stamp = stamp.strftime("%Y-%m-%dT%H:%M:%SZ")
    steps = [
        {"id": str(n), "name": f"step {n} " + "x" * 60, "state": state}
        for n, state in enumerate(("done", "running", "failed", "open"))
    ]
    package = {
        "packageKey": "pk",
        "phase": "running",
        "state": "ok",
        "tasks": {"total": 4, "complete": 1, "open": 3, "blocked": 0, "ruled": 0},
        "taskSteps": steps,
    }
    progress = parse_consumer(
        {
            "schemaVersion": 1,
            "observedAt": stamp,
            "generatedAt": stamp,
            "coverage": "complete",
            "worktrees": [{"worktreeKey": "planned", "packages": [package]}],
        }
    )
    read = dataclasses.replace(_read(clock, facts), progress=progress)
    runner = FakeRunner([], [(0, json.dumps(make_envelope(rows, total=n_rows)))])
    result = Collector(LiveSource(runner, FakeDiscover([])), clock).run_once()
    return dataclasses.replace(result, sweep=read)


@pytest.mark.parametrize("ascii_mode", (False, True))
@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("n_rows,n_runs", CELLS)
def test_the_one_line_view_and_row_detail_fit_every_cell(
    fake_clock, n_rows, n_runs, width, ascii_mode
):
    result = sourced_result(fake_clock, n_rows, n_runs)
    listing = build_view(result, Session(lines_view=True), fake_clock, None, True)
    for no_color in (False, True):
        policy = policy_for(width, height=30, ascii=ascii_mode, no_color=no_color)
        lines = screen_lines(listing, policy)
        check_screen(lines, width, f"collected {n_rows} / reported {n_rows}", n_rows)
        if ascii_mode:
            assert "\n".join(lines).isascii()
    by_kind = {
        SOURCE_KINDS[i % len(SOURCE_KINDS)]: row["dispatchId"]
        for i, row in enumerate(make_rows(n_rows, n_runs))
    }
    for kind, dispatch in by_kind.items():
        identity = next(
            r.identity for r in listing.all_rows if r.dispatch_id == dispatch
        )
        for scroll in (0, 12, 24):
            session = Session(
                focus="inspector", selected=identity, inspector_scroll=scroll
            )
            view = build_view(result, session, fake_clock, None, True)
            policy = policy_for(width, height=30, ascii=ascii_mode, no_color=True)
            lines = screen_lines(view, policy)
            assert all(cell_len(ln) <= width for ln in lines), kind
            if ascii_mode:
                assert "\n".join(lines).isascii(), kind
        sweep = "\n".join(t for label, t in view.inspector if label == "sweep")
        if kind == "all":
            assert "step running:" in sweep and "pull request: #" in sweep
        if kind == "no-steps":
            assert "steps: unknown" in sweep
        if kind == "no-pr":
            assert "pull request: unknown" in sweep
        if kind == "nothing":
            assert "task: unknown" in sweep and "needs you: unknown" in sweep
