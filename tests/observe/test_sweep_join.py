"""The join of sweep rows to observer rows and the sweep group (issue 706, stage 2, task 5)."""

from __future__ import annotations

import dataclasses
import json

import pytest
from rich.cells import cell_len

import superclaude.cli.observe.view as view_module
from superclaude.cli.observe.adapter import LiveSource
from superclaude.cli.observe.collector import Collector
from superclaude.cli.observe.parse import UNKNOWN, parse_page
from superclaude.cli.observe.sweepfile import (
    LATEST_NAME,
    SweepRead,
    SweepRowFacts,
    read_sweep,
)
from superclaude.cli.observe.view import (
    DESK_EVIDENCE_TITLE,
    SWEEP_NO_ROW,
    SWEEP_OUTSIDE_SCOPE,
    SWEEP_UNAVAILABLE,
    Session,
    build_view,
)
from superclaude.cli.sweep import report as sweep_report
from superclaude.cli.sweep.probes import parse_worker_show
from tests.observe.conftest import (
    QRUN,
    FakeDiscover,
    FakeRunner,
    make_envelope,
    make_rows,
    routed_runner_responses,
)
from tests.observe.test_render import (
    ok_message,
    policy_for,
    r3_rows,
    screen_lines,
)

FOLDER = "/repo/.dev/sweeps"
LIMIT = 600.0
RECOMMENDATION = "read the worker's last transcript lines to confirm it is active"
JOIN_AT_IMPORT = view_module.JOIN_ENABLED  # before the autouse fixture patches it


@pytest.fixture(autouse=True)
def join_on(monkeypatch):
    """Every test here that needs a matched row sets JOIN_ENABLED True itself."""
    monkeypatch.setattr(view_module, "JOIN_ENABLED", True)


# -- V-8: the dispatch id has the same final text on both sides -------------------------------


def _observer_key(dispatch: str) -> str:
    row = make_rows(1, 1)[0]
    row["dispatchId"] = dispatch
    return parse_page(make_envelope([row]), "ns", 1).rows[0].dispatch_id


def _sweep_key(dispatch: str, tmp_path) -> str:
    """The key the observer's reader holds for ``dispatch``: the sweep builds ``orca:<dispatch>``
    from the ``dispatchId`` of the list row (probes.parse_worker_show, classify ``row_id``),
    ``to_json`` writes ``row_id`` through the report's ``sanitize``, and the reader keys the
    text after ``orca:`` through the observer's own ``sanitize``."""
    observation = parse_worker_show("run-0", {"dispatchId": dispatch}, None)
    row_id = sweep_report.sanitize(f"orca:{observation.dispatch}")
    doc = {
        "schema_version": 1,
        "observed_at": "2026-11-08T11:59:31Z",
        "collected": {"end": "2026-11-08T11:59:30Z"},
        "scope": {"runs": ["run-0"]},
        "rows": [{"row_id": row_id, "class": "working"}],
    }
    (tmp_path / LATEST_NAME).write_text(json.dumps(doc), encoding="utf-8")
    (key,) = read_sweep(tmp_path).rows
    return key


@pytest.mark.parametrize(
    "dispatch",
    [
        "ctx_4e3237d227c3",  # the form of the captured Orca dispatch ids
        "disp_0001",
        "disp-0a1b2c-3",
        "d7b1e9f0-1234-4abc-9def-0123456789ab",
        "disp\x1b[31m_x\x07",  # both sides strip escape sequences and control characters
    ],
)
def test_the_observer_key_and_the_reader_key_are_equal_for_ordinary_ids(
    dispatch, tmp_path
):
    assert _observer_key(dispatch) == _sweep_key(dispatch, tmp_path)


@pytest.mark.parametrize("dispatch", ["disp|x", "disp\\x", "disp<b>x", "disp[x](y)"])
def test_the_two_sanitizers_differ_for_markdown_characters_and_that_is_recorded(
    dispatch, tmp_path
):
    # Only plain ids decide JOIN_ENABLED. The report's sanitize escapes these characters and the
    # observer's does not, so such an id does not join (it reads "unknown (no sweep row)").
    assert _observer_key(dispatch) != _sweep_key(dispatch, tmp_path)


def test_join_enabled_matches_the_v8_outcome_of_the_plan_package():
    # the V-8 file records equal final keys for the plain ids, so the join is on
    assert JOIN_AT_IMPORT is True


# -- helpers ----------------------------------------------------------------------------------


def _facts(i: int, **over) -> SweepRowFacts:
    data = dict(
        cls="working",
        rule="R3",
        evidence=f"worker {i} active",
        policy="leave-running",
        safe_to_close_reason="the worker is still running",
        lifecycle="running",
        health="ok",
        result="none",
        summary=f"working: worker {i} active",
        recommendation=RECOMMENDATION,
        worktree_path=f"/wt/issue-{i}",
        branch=f"login/issue-{i}-words",
        issue_number=i,
        issue_url=f"https://github.com/IronbellyOrg/IronClaude/issues/{i}",
    )
    data.update(over)
    return SweepRowFacts(**data)


def _read(clock, rows, *, runs=("run-0",), age=30, cut=False, **over) -> SweepRead:
    data = dict(
        state="OK",
        file_name="latest.json",
        collected_end=clock.wall() - age,
        scope_runs=runs,
        rows=rows,
        sweep_rows=len(rows),
        cut=cut,
        folder=FOLDER,
    )
    data.update(over)
    return SweepRead(**data)


def _result(clock, dispatches, run_of=None, missing=()):
    rows = make_rows(len(dispatches), 1)
    for row, dispatch in zip(rows, dispatches):
        row["dispatchId"] = dispatch
        if dispatch in (run_of or {}):
            row["runId"] = run_of[dispatch]
        if dispatch in missing:
            del row["dispatchId"]
    runner = FakeRunner([], [(0, json.dumps(make_envelope(rows, total=len(rows))))])
    return Collector(LiveSource(runner, FakeDiscover([])), clock).run_once()


def _view(clock, read, dispatches=("w-001", "w-002"), limit=None, show=True, **kw):
    result = dataclasses.replace(_result(clock, dispatches, **kw), sweep=read)
    return build_view(result, Session(), clock, limit, show)


def _row(view, dispatch):
    return next(rv for rv in view.all_rows if rv.dispatch_id == dispatch)


def _group(view, dispatch):
    return [text for label, text in _row(view, dispatch).inspector if label == "sweep"]


# -- the outcomes -----------------------------------------------------------------------------


def test_every_outcome_shows_its_stated_text_with_no_merge_by_guess(fake_clock):
    dispatches = ("w-001", "w-002", "w-003", "w-004", "w-005")
    rows = {
        "w-001": _facts(1),
        "w-003": _facts(3),  # the row of w-003 has Run run-9, but its key matches
        # w-005 is a repeated row id in the file: the reader dropped both copies
    }
    read = _read(fake_clock, rows, sweep_rows=3)
    view = _view(
        fake_clock,
        read,
        dispatches,
        run_of={"w-003": "run-9", "w-004": "run-9"},
        missing=("w-005",),
    )
    assert "join: matched" in _group(view, "w-001")
    assert "join: " + SWEEP_NO_ROW in _group(view, "w-002")  # in scope, no row
    assert "join: matched" in _group(view, "w-003")  # a key match wins over the Run
    assert "join: " + SWEEP_OUTSIDE_SCOPE in _group(
        view, "w-004"
    )  # no key, Run not in scope
    missing = next(rv for rv in view.all_rows if rv.raw.dispatch_id is UNKNOWN)
    mine = [t for label, t in missing.inspector if label == "sweep"]
    assert "join: " + SWEEP_NO_ROW in mine  # no dispatch id never joins


def _outcome(view, dispatch=None):
    rv = (
        next(r for r in view.all_rows if r.raw.dispatch_id is UNKNOWN)
        if dispatch is None
        else _row(view, dispatch)
    )
    return next(
        t for label, t in rv.inspector if label == "sweep" and t.startswith("join:")
    )


def test_a_missing_dispatch_id_never_joins_even_with_an_out_of_scope_run(fake_clock):
    read = _read(fake_clock, {"w-001": _facts(1)})
    view = _view(fake_clock, read, run_of={"w-002": "run-9"}, missing=("w-002",))
    assert _outcome(view) == "join: " + SWEEP_NO_ROW  # precedence step 1 beats step 3


@pytest.mark.parametrize("run", ["", "run-9"])
def test_no_key_and_an_empty_or_foreign_run_with_a_recorded_scope_is_outside_scope(
    fake_clock, run
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    view = _view(fake_clock, read, run_of={"w-002": run})
    assert _outcome(view, "w-002") == "join: " + SWEEP_OUTSIDE_SCOPE


def test_a_duplicate_row_id_is_dropped_by_the_reader_and_follows_step_three_or_four(
    fake_clock, tmp_path
):
    def doc(rid):
        return {
            "schema_version": 1,
            "observed_at": "2026-11-08T11:59:31Z",
            "collected": {"end": "2026-11-08T11:59:30Z"},
            "scope": {"runs": ["run-0"]},
            "rows": [
                {"row_id": f"orca:{rid}", "class": "working"},
                {"row_id": f"orca:{rid}", "class": "idle"},
                {"row_id": "orca:w-001", "class": "working"},
            ],
        }

    (tmp_path / LATEST_NAME).write_text(json.dumps(doc("w-002")), encoding="utf-8")
    read = dataclasses.replace(read_sweep(tmp_path), folder=FOLDER)
    assert "w-002" not in read.rows and "w-001" in read.rows  # both copies dropped
    in_scope = _view(fake_clock, read)
    assert _outcome(in_scope, "w-002") == "join: " + SWEEP_NO_ROW
    foreign = _view(fake_clock, read, run_of={"w-002": "run-9"})
    assert _outcome(foreign, "w-002") == "join: " + SWEEP_OUTSIDE_SCOPE


def test_an_empty_scope_never_asserts_outside_scope(fake_clock):
    read = _read(fake_clock, {"w-001": _facts(1)}, runs=())
    view = _view(fake_clock, read)
    assert "join: " + SWEEP_NO_ROW in _group(view, "w-002")


def test_a_matched_row_shows_the_verbatim_facts_in_order(fake_clock):
    row = _facts(1, evidence="ev | verbatim", policy="frozen")
    read = _read(fake_clock, {"w-001": row})
    lines = _group(_view(fake_clock, read, limit=LIMIT), "w-001")
    assert lines[0] == "sweep file: age 30s"  # the stage 1 line starts the group
    assert lines[1:] == [
        "join: matched",
        "class and rule: working / R3",
        "evidence: ev | verbatim",
        "policy: frozen",
        "safe to close reason: the worker is still running",
        "summary: working: worker 1 active",
        "lifecycle: running",
        "issue: #1 (from branch name) https://github.com/IronbellyOrg/IronClaude/issues/1",
        "pull request: unknown (no source)",
        "branch: login/issue-1-words",
        "worktree path: /wt/issue-1",
        "task: issue #1",
        "done: unknown",
        "left: unknown",
        "needs you: no",
        "steps: unknown",
        "next step: unknown",
        "dispatch id: w-001",
        "> recommendation (r to open)",
        "> watcher state (w to open)",
        "open session: cannot open sessions from here",
        "sweep rows 1, observer rows 2, sweep cut: no",
    ]


def test_the_duplicate_note_and_unknown_values_are_shown_as_unknown(fake_clock):
    facts = _facts(
        1,
        duplicate_note="conflict: duplicate Dispatch rows disagree",
        lifecycle=None,
        issue_number=None,
        issue_url=None,
        branch=None,
    )
    lines = _group(_view(fake_clock, _read(fake_clock, {"w-001": facts})), "w-001")
    assert "lifecycle: unknown" in lines and "issue: unknown" in lines
    assert "branch: unknown" in lines
    assert "note: conflict: duplicate Dispatch rows disagree" in lines
    assert lines.index("dispatch id: w-001") < lines.index(
        "note: conflict: duplicate Dispatch rows disagree"
    )


def test_a_transcript_row_counts_in_sweep_rows_and_never_joins(fake_clock):
    # the reader holds only orca rows in the map; sweep_rows counts every valid row
    read = _read(fake_clock, {"w-001": _facts(1)}, sweep_rows=2, cut=True)
    lines = _group(_view(fake_clock, read), "w-002")
    assert lines[-1] == "sweep rows 2, observer rows 2, sweep cut: yes"
    assert "join: " + SWEEP_NO_ROW in lines
    assert not any(t.startswith("class and rule") for t in lines)


def test_join_disabled_gives_no_sweep_row_for_every_row_and_the_rest_still_shows(
    fake_clock, monkeypatch
):
    monkeypatch.setattr(view_module, "JOIN_ENABLED", False)
    read = _read(fake_clock, {"w-001": _facts(1)})
    view = _view(fake_clock, read, run_of={"w-002": "run-9"})
    for dispatch in ("w-001", "w-002"):
        lines = _group(view, dispatch)
        assert "join: " + SWEEP_NO_ROW in lines  # an out-of-scope Run too
        assert not any(t.startswith("class and rule") for t in lines)
        assert lines[0].startswith("sweep file: ")
        assert f"dispatch id: {dispatch}" in lines
        assert lines[-1] == "sweep rows 1, observer rows 2, sweep cut: no"


def test_a_skewed_read_joins_normally(fake_clock):
    read = _read(fake_clock, {"w-001": _facts(1)}, age=-3600)
    lines = _group(_view(fake_clock, read), "w-001")
    assert lines[0] == "sweep file: clock skew" and "join: matched" in lines


# -- no usable read, last good, not configured, off -------------------------------------------


@pytest.mark.parametrize(
    "state, reason", [("UNAVAILABLE", "parse"), ("ABSENT", "no-file")]
)
def test_a_read_with_no_usable_rows_wins_over_every_step(fake_clock, state, reason):
    read = SweepRead(state=state, reason=reason, folder=FOLDER)
    view = _view(fake_clock, read, missing=("w-002",))
    for rv in view.all_rows:
        lines = [t for label, t in rv.inspector if label == "sweep"]
        assert SWEEP_UNAVAILABLE in lines
        assert not any(t.startswith("join:") for t in lines)
        assert lines[-1] == "sweep rows unknown, observer rows 2, sweep cut: unknown"


def _failed_after(good, **over):
    data = dict(state="UNAVAILABLE", reason="parse", folder=FOLDER, last_good=good)
    data.update(over)
    return SweepRead(**data)


def test_last_good_shows_its_facts_labelled_stale_with_a_limit_inside_the_window(
    fake_clock,
):
    good = _read(fake_clock, {"w-001": _facts(1)}, age=60)
    view = _view(fake_clock, _failed_after(good), limit=LIMIT)
    lines = _group(view, "w-001")
    label = "stale (last good, read 1m ago)"
    fixed = ("> ", "open session")  # the collapsed items and the open-session line
    assert all(label in t for t in lines[1:] if not t.startswith(fixed)), (
        lines
    )  # every fact line after the file line
    assert f"join: matched ({label})" in lines
    assert any(t.startswith("class and rule: working / R3") for t in lines)
    assert lines[-1].startswith("sweep rows 1, observer rows 2, sweep cut: no")


@pytest.mark.parametrize(
    "case",
    ["no-limit", "past-window", "other-folder", "other-runs"],
)
def test_last_good_is_never_shown_outside_its_rules(fake_clock, case):
    good = _read(fake_clock, {"w-001": _facts(1)}, age=60)
    limit = LIMIT
    if case == "no-limit":
        limit = None
    elif case == "past-window":
        good = _read(fake_clock, {"w-001": _facts(1)}, age=4 * LIMIT)
    elif case == "other-folder":
        good = dataclasses.replace(good, folder="/elsewhere/.dev/sweeps")
    elif case == "other-runs":
        good = dataclasses.replace(good, scope_runs=("run-0", "run-9"))
    view = _view(fake_clock, _failed_after(good), limit=limit)
    lines = _group(view, "w-001")
    assert SWEEP_UNAVAILABLE in lines
    assert not any(t.startswith("class and rule") for t in lines)
    assert lines[-1] == "sweep rows unknown, observer rows 2, sweep cut: unknown"


def test_not_configured_and_show_sweep_off_leave_the_inspector_as_before(fake_clock):
    off = _view(fake_clock, _read(fake_clock, {"w-001": _facts(1)}), show=False)
    assert _group(off, "w-001") == []
    nowhere = _view(fake_clock, SweepRead(state="NOT_CONFIGURED"))
    assert _group(nowhere, "w-001") == ["sweep file: not configured"]
    labels = [label for label, _ in _row(nowhere, "w-001").inspector]
    assert labels.index("sweep") > labels.index(
        "approval"
    )  # after the unavailable facts


def test_the_group_sits_before_the_unavailable_facts(fake_clock):
    view = _view(fake_clock, _read(fake_clock, {"w-001": _facts(1)}))
    labels = [label for label, _ in _row(view, "w-001").inspector]
    assert labels.index("sweep") < labels.index("report status")
    assert (
        labels.count("sweep") == 23
    )  # file line, join, 16 fact lines, dispatch id, counts


# -- the desk (LINKED SESSION) ----------------------------------------------------------------


def _desk(clock, read, width=160, height=40, limit=None, show=True, **kw):
    rows = r3_rows([("w-001", "first?"), ("w-002", "second?")])
    worker = (0, json.dumps(make_envelope(make_rows(3, 1), total=3)))
    runner = FakeRunner([], [routed_runner_responses(worker, ok_message(rows))])
    result = Collector(
        LiveSource(runner, FakeDiscover([])),
        clock,
        run_id=QRUN,
        questions=True,
        link=True,
    ).run_once()
    result = dataclasses.replace(result, sweep=read)
    session = Session(selected_question=(QRUN, f"msg_{kw.get('selected', 0):012x}"))
    view = build_view(result, session, clock, limit, show)
    policy = policy_for(
        width, height=height, **{k: v for k, v in kw.items() if k != "selected"}
    )
    return screen_lines(view, policy), view


@pytest.mark.parametrize("width", (160, 116, 80))
def test_the_desk_pane_shows_the_sweep_fields_for_a_matched_row(fake_clock, width):
    read = _read(fake_clock, {"w-001": _facts(1)})
    lines, view = _desk(fake_clock, read, width=width, height=DESK_MIN_HEIGHT[width][1])
    flat = "\n".join(lines)
    assert DESK_EVIDENCE_TITLE in flat
    assert "sweep file" in flat and "working / R3" in flat and "running" in flat
    assert "worker 1 active" in flat
    assert all(cell_len(ln) <= width for ln in lines)
    fields = dict(view.desk.session_fields)
    assert fields["sweep class"] == "working / R3"
    assert "sweep" not in "".join(label for label, _ in view.desk.session_fields[:9])


@pytest.mark.parametrize("width", (160, 116, 80))
def test_the_desk_pane_for_an_unmatched_row_and_a_last_good_read(fake_clock, width):
    read = _read(fake_clock, {"w-002": _facts(2)})
    lines, view = _desk(  # w-001 has no sweep row
        fake_clock, read, width=width, height=DESK_MIN_HEIGHT[width][1]
    )
    fields = dict(view.desk.session_fields)
    assert fields["sweep class"] == SWEEP_NO_ROW
    assert fields["sweep summary"] == "unknown" == fields["sweep lifecycle"]
    assert all(cell_len(ln) <= width for ln in lines)
    good = _read(fake_clock, {"w-001": _facts(1)}, age=60)
    lines, view = _desk(
        fake_clock,
        _failed_after(good),
        width=width,
        height=LAST_GOOD_HEIGHT[width],
        limit=LIMIT,
    )
    fields = dict(view.desk.session_fields)
    assert fields["sweep class"].endswith("(stale (last good, read 1m ago))")
    assert "sweep file" in "\n".join(lines)
    assert all(cell_len(ln) <= width for ln in lines)


def test_the_desk_is_the_same_as_before_with_the_sweep_off_or_not_configured(
    fake_clock,
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    _, plain = _desk(fake_clock, read, show=False)
    _, none = _desk(fake_clock, SweepRead(state="NOT_CONFIGURED"))
    for view in (plain, none):
        assert len(view.desk.session_fields) == 9
        assert not any(
            label.startswith("sweep") for label, _ in view.desk.session_fields
        )


@pytest.mark.parametrize("width", (160, 116, 80))
def test_the_rendered_desk_pane_is_identical_to_stage_1_with_the_sweep_off(
    fake_clock, width
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    height = DESK_MIN_HEIGHT[width][0]

    def pane(read, show):
        lines, _ = _desk(fake_clock, read, width=width, height=height, show=show)
        return [
            ln for ln in lines if "sweep" not in ln
        ]  # the header cell is the sweep's

    baseline = pane(None, False)  # a result with no sweep read: stage 1
    assert DESK_EVIDENCE_TITLE in "\n".join(baseline)
    assert pane(read, False) == baseline  # the whole screen, byte for byte


def test_the_desk_never_shows_the_collapsible_items_or_the_open_session_line(
    fake_clock,
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    lines, view = _desk(fake_clock, read)
    flat = "\n".join(lines)
    assert "recommendation" not in flat and "watcher state" not in flat
    assert "open session" not in flat


def _desk_min_height(clock, width, show) -> int:
    read = _read(clock, {"w-001": _facts(1)})
    for height in range(10, 80):
        lines, _ = _desk(clock, read, width=width, height=height, show=show)
        if DESK_EVIDENCE_TITLE in "\n".join(lines):
            return height
    raise AssertionError("the desk never showed")


# Measured: the smallest terminal height at which the LINKED SESSION pane still shows, without
# the sweep fields (stage 1) and with them. Below the new height the desk gives way to its
# existing notice, as it does at every height below the stage 1 one.
DESK_MIN_HEIGHT = {160: (25, 25), 116: (31, 31), 80: (34, 38)}
# The same for a last-good read, whose lines carry the longer "stale (last good, read <age>
# ago)" label.
LAST_GOOD_HEIGHT = {160: 25, 116: 32, 80: 41}


@pytest.mark.parametrize("width", (160, 116, 80))
def test_the_desk_with_the_sweep_rows_needs_at_most_the_pinned_extra_height(
    fake_clock, width
):
    before = _desk_min_height(fake_clock, width, show=False)
    after = _desk_min_height(fake_clock, width, show=True)
    assert (before, after) == DESK_MIN_HEIGHT[width]
