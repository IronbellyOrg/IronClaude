"""View model tests (AD-8, AD-10; T9, T11, T13, T14, T15, T18, T20, T21, T31, T33, T34, T38, T42, T43, T47)."""

from __future__ import annotations

import json
import re
from datetime import timedelta
from pathlib import Path

import superclaude
import superclaude.cli.observe.view as view_module
from superclaude.cli.observe.adapter import LiveSource
from superclaude.cli.observe.collector import Collector, FixtureSource
from superclaude.cli.observe.parse import UNKNOWN
from superclaude.cli.observe.view import (
    ABSENT_IN_SOURCE,
    EMPTY_NOTICE,
    GAP_NOTICE,
    LEDGER_TITLE,
    NO_READ_YET,
    UNAVAILABLE,
    Session,
    aggregate,
    build_view,
    change_key,
    format_age,
    text_of,
)
from tests.observe.conftest import (
    BASE_TIME,
    FakeClock,
    FakeDiscover,
    FakeRunner,
    make_envelope,
    make_rows,
)


def fixture_result(variant, clock, cycles=1):
    collector = Collector(FixtureSource(variant), clock)
    result = None
    for _ in range(cycles):
        result = collector.run_once()
    return result


def live_collector(responses, clock, argv_log, path="/opt/fake/orca"):
    runner = FakeRunner(argv_log, responses)
    return Collector(LiveSource(runner, FakeDiscover(argv_log, path)), clock)


def rows_reply(rows, total=None, has_more=False, cursor=None, **result_extra):
    envelope = make_envelope(rows, total=total, has_more=has_more)
    if cursor is not None:
        envelope["result"]["page"]["nextCursor"] = cursor
    envelope["result"].update(result_extra)
    return 0, json.dumps(envelope)


def texts(view, with_gap=True):
    """Every string a screen or export could show for this view."""
    parts = [
        view.header1,
        view.header2,
        view.collected_text,
        view.ledger_title,
        *view.ledger_empty,
    ]
    parts += [t.text for t in view.counts_tokens]
    for note in (
        view.changes_line,
        view.filter_line,
        view.historical_note,
        view.duplicates_note,
        view.selection_note,
    ):
        if note:
            parts.append(note)
    for rv in view.all_rows:
        parts += [
            rv.dispatch_id,
            rv.run,
            rv.worker_state,
            rv.dispatch_status,
            rv.terminal_state,
            rv.outcome,
        ]
        parts += [rv.next_action, rv.liveness, rv.evidence_age, *rv.flags]
        parts += [f"{label}: {value}" for label, value in rv.inspector]
    if with_gap:
        parts.append(view.gap_notice)
    return parts


def build(result, clock, session=None):
    return build_view(result, session or Session(), clock)


# -- T13 and T38: unknown is never zero ----------------------------------------------------------------

ABSENT_LABELS = {
    "task_id": "taskId",
    "run_id": "runId",
    "worktree_id": "resource.worktreeId",
    "owner_dispatch_id": "resource.ownerDispatchId",
    "origin_dispatch_id": "resource.originDispatchId",
    "host_id": "projection.host.id",
    "workspace_id": "projection.workspace.id",
    "stage_worker": "projection.stage.worker (worker-reported)",
    "stage_dispatch": "projection.stage.dispatch (worker-reported)",
    "next_action_kind": "projection.nextAction.kind",
    "outcome": "projection.outcome",
}


def test_every_absent_field_renders_unknown_and_never_zero_or_false(fake_clock):
    view = build(fixture_result("missing-fields", fake_clock), fake_clock)
    checked = 0
    for rv in view.all_rows:
        inspector = dict(rv.inspector)
        for attr in rv.raw.absent_fields:
            label = ABSENT_LABELS.get(attr)
            if label is None:
                continue
            assert inspector[label] == ABSENT_IN_SOURCE, (rv.dispatch_id, attr)
            assert inspector[label] not in ("0", "false", "-", "")
            checked += 1
    assert checked >= 5
    by_dispatch = {rv.dispatch_id: rv for rv in view.all_rows}
    first = by_dispatch["w-001"]  # no liveness and no nextAction
    assert first.next_action == "unknown" and first.liveness == "unknown (unknown)"
    anonymous = next(rv for rv in view.all_rows if "identity unknown" in rv.flags)
    assert (
        anonymous.dispatch_id == "unknown"
        and dict(anonymous.inspector)["dispatchId"] == ABSENT_IN_SOURCE
    )
    assert (
        next(rv for rv in view.all_rows if rv.dispatch_id == "w-003").run == "unknown"
    )  # a JSON null
    assert (
        next(rv for rv in view.all_rows if rv.dispatch_id == "w-004").evidence_age
        == "unknown"
    )


def test_aggregates_with_unknown_members_render_n_plus_question_mark(fake_clock):
    assert aggregate(3, 0) == "3"
    assert aggregate(3, 2) == "3+? (2 unknown)" and aggregate(0, 4) == "0+? (4 unknown)"
    view = build(fixture_result("missing-fields", fake_clock), fake_clock)
    assert "runs seen: 1+? (1 unknown)" in [t.text for t in view.counts_tokens]
    clean = build(fixture_result("base", fake_clock), fake_clock)
    assert "runs seen: 8" in [t.text for t in clean.counts_tokens]


def test_a_source_value_that_is_the_text_unknown_is_quoted():
    assert text_of(UNKNOWN) == "unknown"
    assert text_of("unknown") == '"unknown"' and text_of("UNKNOWN") == '"UNKNOWN"'
    assert (
        text_of("running") == "running"
        and text_of(0) == "0"
        and text_of(False) == "false"
    )


def test_missing_fields_header_says_scope_unknown_and_total_unknown(fake_clock):
    view = build(fixture_result("missing-fields", fake_clock), fake_clock)
    assert "scope unknown" in view.header1 and view.scope_text == "scope unknown"
    assert "reported unknown" in view.collected_text


# -- T14 and T15: separate facts, nothing inferred ---------------------------------------------------------


def test_a_released_row_without_an_outcome_never_reads_done_complete_or_settled(
    fake_clock, argv_log
):
    rows = make_rows(2, 1)
    for row in rows:
        row["terminalState"] = "released"
        row["workerState"] = "exited"
        row["dispatchStatus"] = "exited"
        del row["projection"]["outcome"]
    collector = live_collector([rows_reply(rows, total=2)], fake_clock, argv_log)
    view = build(collector.run_once(), fake_clock, Session(show_historical=True))
    assert len(view.visible_rows) == 2
    for rv in view.visible_rows:
        assert rv.terminal_state == "released" and rv.outcome == "unknown"
    row_texts = " ".join(
        t
        for rv in view.all_rows
        for t in (
            rv.worker_state,
            rv.dispatch_status,
            rv.terminal_state,
            rv.outcome,
            rv.liveness,
            *rv.flags,
        )
    ).lower()
    for word in ("done", "complete", "settled"):
        assert word not in row_texts


def test_report_acceptance_tests_and_approval_are_unavailable_and_nothing_is_admitted(
    fake_clock,
):
    view = build(
        fixture_result("base", fake_clock), fake_clock, Session(focus="inspector")
    )
    for rv in view.all_rows:
        inspector = dict(rv.inspector)
        for fact in ("report status", "acceptance", "tests", "approval"):
            assert inspector[fact] == UNAVAILABLE
    assert not any("admitted" in t.lower() for t in texts(view))
    assert "admitted" not in repr(view).lower()


# -- T18: collected / reported ----------------------------------------------------------------------------------


def test_total_287_with_100_rows_reads_collected_100_of_reported_287_never_287_workers(
    fake_clock, argv_log
):
    collector = live_collector(
        [rows_reply(make_rows(100, 4), total=287)], fake_clock, argv_log
    )
    view = build(collector.run_once(), fake_clock)
    assert view.collected_text.startswith("collected 100 / reported 287")
    assert not any("287 workers" in t for t in texts(view))


def test_absent_total_reads_reported_unknown(fake_clock, argv_log):
    collector = live_collector([rows_reply(make_rows(3, 1))], fake_clock, argv_log)
    view = build(collector.run_once(), fake_clock)
    assert view.collected_text == "collected 3 / reported unknown"


def test_coverage_literals(fake_clock, argv_log):
    counter = {"n": 0}

    def more(argv, timeout):
        counter["n"] += 1
        rows = make_rows(100, 1)
        for row in rows:
            row["dispatchId"] += f"-{counter['n']}"
        return rows_reply(rows, total=9999, has_more=True, cursor=f"c{counter['n']}")

    view = build(live_collector([more], fake_clock, argv_log).run_once(), fake_clock)
    partial = [t.text for t in view.counts_tokens if t.text.startswith("PARTIAL")]
    assert partial == [
        "PARTIAL: collected 500 of reported 9999 (newest first; oldest rows not read; long-running active workers may be among them)"
    ]
    assert view.collected_text == "collected 500 / reported 9999 (page 5)"

    stalled = build(
        live_collector(
            [rows_reply(make_rows(2, 1), total=9, has_more=True)], fake_clock, argv_log
        ).run_once(),
        fake_clock,
    )
    assert "PARTIAL (cursor missing or not advancing, page 1)" in [
        t.text for t in stalled.counts_tokens
    ]
    rejected = build(
        live_collector(
            [rows_reply(make_rows(2, 1), total=9, has_more=True, cursor="-bad")],
            fake_clock,
            argv_log,
        ).run_once(),
        fake_clock,
    )
    assert "PARTIAL (cursor rejected, page 1)" in [
        t.text for t in rejected.counts_tokens
    ]

    empty = rows_reply([], total=5, has_more=True, cursor="c2")
    paged = build(
        live_collector(
            [rows_reply(make_rows(2, 1), total=5, has_more=True, cursor="c1"), empty],
            fake_clock,
            argv_log,
        ).run_once(),
        fake_clock,
    )
    assert "PARTIAL (empty page 2)" in [t.text for t in paged.counts_tokens]

    def renamed(n):
        return [dict(r, dispatchId=r["dispatchId"] + "x") for r in make_rows(n, 1)]

    first_page = rows_reply(make_rows(2, 1), total=250, has_more=True, cursor="c1")
    changed = build(
        live_collector(
            [first_page, rows_reply(renamed(2), total=251)], fake_clock, argv_log
        ).run_once(),
        fake_clock,
    )
    assert (
        changed.collected_text == "collected 4 / reported 250-251 (changed during read)"
    )

    first_page = rows_reply(make_rows(2, 1), total=4, has_more=True, cursor="c1")
    two_pages = build(
        live_collector(
            [first_page, rows_reply(renamed(2), total=4)], fake_clock, argv_log
        ).run_once(),
        fake_clock,
    )
    assert two_pages.collected_text == "collected 4 / reported 4 (page 2)"


def test_cycle_overran_warnings_and_duplicates_have_their_literals(
    fake_clock, argv_log
):
    def first(argv, timeout):
        fake_clock.advance(12)
        return rows_reply(
            make_rows(2, 1),
            total=9,
            has_more=True,
            cursor="c1",
            warnings=["careful", "again"],
        )

    def second(argv, timeout):
        fake_clock.advance(timeout)
        raise TimeoutError

    view = build(
        live_collector([first, second], fake_clock, argv_log).run_once(), fake_clock
    )
    assert "cycle overran (15s)" in view.freshness_cells
    assert "source warnings: 2 (inspector)" in view.freshness_cells
    dup = build(fixture_result("duplicate-out-of-order", fake_clock), fake_clock)
    assert dup.duplicates_note == "1 duplicate rows ignored"


# -- T9 and T47: the question-source gap ------------------------------------------------------------------------------


def test_live_mode_shows_the_gap_notice_and_the_ledger_title_and_derives_nothing_from_count(
    fake_clock, argv_log
):
    collector = live_collector(
        [rows_reply(make_rows(3, 1), total=3, count=999)], fake_clock, argv_log
    )
    view = build(collector.run_once(), fake_clock)
    assert (
        view.gap_notice
        == GAP_NOTICE
        == 'Human questions: source UNVERIFIED, 0 rows interpreted, not "no questions"'
    )
    assert view.ledger_title == LEDGER_TITLE == "worker-reported, not questions"
    assert not any("999" in t for t in texts(view))
    assert not any("no questions" in t for t in texts(view, with_gap=False))


# -- T11 and T42: freshness ------------------------------------------------------------------------------------------


def test_freshness_cell_ok_stale_and_failed_with_ages_and_values_keep_their_last_reading(
    fake_clock,
):
    collector = Collector(FixtureSource("source-loss"), fake_clock)
    good = collector.run_once()
    collector.run_once()
    fake_clock.advance(4)
    assert build(good, fake_clock).freshness_cells[0] == "worker-list OK 4s"
    fake_clock.advance(48)
    stale = build(good, fake_clock)
    assert (
        stale.freshness_cells[0] == "worker-list STALE 52s"
        and stale.source_state == "STALE"
    )
    fake_clock.advance(8)  # the same result at 60 s: a minute
    assert build(good, fake_clock).freshness_cells[0] == "worker-list STALE 1m"
    failed = collector.run_once()  # third cycle of the fixture: {"fail": "timeout"}
    view = build(failed, fake_clock)
    assert (
        view.freshness_cells[0] == "worker-list FAILED (timeout) 1m"
        and view.source_state == "FAILED"
    )
    assert (
        len(view.all_rows) == 5
        and view.as_of != "never"
        and f"as of {view.as_of}" in view.header1
    )

    def cells(v):
        return [
            (rv.worker_state, rv.outcome, rv.liveness, rv.terminal_state)
            for rv in v.all_rows
        ]

    assert cells(view) == cells(build(good, fake_clock))  # no value turns into "failed"
    exit_failed = Collector(FixtureSource("source-loss"), fake_clock)
    for _ in range(5):
        last = exit_failed.run_once()
    assert (
        build(last, fake_clock)
        .freshness_cells[0]
        .startswith("worker-list FAILED (exit 2)")
    )


def test_stale_is_exactly_forty_five_seconds_on_the_monotonic_clock(fake_clock):
    result = fixture_result("base", fake_clock)
    fake_clock.advance(44)
    assert build(result, fake_clock).source_state == "OK"
    fake_clock.advance(1)
    assert build(result, fake_clock).source_state == "STALE"
    fake_clock.jump_wall(-7200)  # a wall-clock jump changes nothing about staleness
    assert build(result, fake_clock).source_state == "STALE"


def test_before_the_first_poll_and_when_no_orca_is_available(fake_clock, argv_log):
    collector = live_collector([rows_reply([])], fake_clock, argv_log)
    view = build(collector.latest(), fake_clock)
    assert (
        view.source_state == "NOT_POLLED"
        and view.freshness_cells[0] == "worker-list NOT POLLED"
    )
    assert "as of never" in view.header1
    assert view.collected_text == "collected unknown / reported unknown"
    assert (
        view.ledger_empty == (NO_READ_YET,) == ("no successful worker-list read yet",)
    )
    unavailable = build(
        live_collector([rows_reply([])], fake_clock, argv_log, path=None).run_once(),
        fake_clock,
    )
    assert unavailable.source_state == "NOT_AVAILABLE"
    assert (
        unavailable.freshness_cells[0]
        == "worker-list NOT AVAILABLE (no Orca CLI validated)"
    )
    assert unavailable.ledger_empty == (NO_READ_YET,)


def test_poll_age_and_evidence_age_are_separate_facts(fake_clock, argv_log):
    rows = make_rows(2, 1)
    old = (BASE_TIME - timedelta(minutes=20)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for row in rows:
        row["projection"]["evidence"]["lastObservedAt"] = old
        row["projection"]["liveness"]["observedAt"] = old
    result = live_collector(
        [rows_reply(rows, total=2)], fake_clock, argv_log
    ).run_once()
    fake_clock.advance(4)
    view = build(result, fake_clock)
    assert view.poll_age == "4s" and view.source_state == "OK"
    assert view.freshness_cells[0] == "worker-list OK 4s"
    assert {rv.evidence_age for rv in view.all_rows} == {"20m"}


def test_format_age():
    assert [format_age(s) for s in (-5, 0, 4, 59, 60, 119, 3599, 3600, 7300)] == [
        "0s",
        "0s",
        "4s",
        "59s",
        "1m",
        "1m",
        "59m",
        "1h",
        "2h",
    ]


# -- T20, CD-16: shared worktrees --------------------------------------------------------------------------------------


def test_sessions_sharing_a_worktree_stay_two_rows_with_the_same_worktree_in_each_inspector(
    fake_clock,
):
    view = build(fixture_result("shared-unmapped", fake_clock), fake_clock)
    assert len(view.all_rows) == 3
    by_dispatch = {rv.dispatch_id: dict(rv.inspector) for rv in view.all_rows}
    assert (
        by_dispatch["w-001"]["resource.worktreeId"]
        == "wt-shared"
        == by_dispatch["w-002"]["resource.worktreeId"]
    )
    assert by_dispatch["w-003"]["resource.worktreeId"] == ABSENT_IN_SOURCE
    assert not any("conflict" in t.lower() for t in texts(view))


# -- T21: historical rows ----------------------------------------------------------------------------------------------------


def test_historical_rows_are_hidden_by_default_and_listed_with_their_state_on_toggle(
    fake_clock,
):
    result = fixture_result("historical", fake_clock)
    hidden = build(result, fake_clock)
    assert hidden.historical_note == "5 historical hidden (h)"
    assert len(hidden.visible_rows) == 4 and len(hidden.all_rows) == 9
    states = {rv.dispatch_id: rv.terminal_state for rv in hidden.visible_rows}
    assert states == {
        "w-001": "active",
        "w-007": "unknown",
        "w-008": "orphaned",
        "w-009": "active",
    }
    shown = build(result, fake_clock, Session(show_historical=True))
    assert shown.historical_note is None and len(shown.visible_rows) == 9
    assert {rv.terminal_state for rv in shown.visible_rows} >= {
        "released",
        "retained",
        "orphaned",
        "unknown",
    }

    def counts(v):
        return [
            t.text
            for t in v.counts_tokens
            if t.text.startswith(("collected", "source counts"))
        ]

    assert counts(hidden) == counts(shown)  # the toggle never changes source counts


# -- T31, T33, T34 -------------------------------------------------------------------------------------------------------------


def test_cost_is_unavailable_never_a_dollar_amount_and_elapsed_time_is_only_an_age(
    fake_clock,
):
    view = build(fixture_result("base", fake_clock), fake_clock)
    assert "cost unavailable" in [t.text for t in view.counts_tokens]
    assert not any("$" in t or "%" in t for t in texts(view))
    assert all(
        re.fullmatch(r"\d+[smh]|unknown", rv.evidence_age) for rv in view.all_rows
    )


def test_empty_fixture_reads_exactly_the_not_proof_text_and_names_the_scope(fake_clock):
    view = build(fixture_result("empty", fake_clock), fake_clock)
    assert view.ledger_empty == (
        EMPTY_NOTICE,
        "worker-list returned 0 workers in scope=bound",
    )
    assert (
        EMPTY_NOTICE == "no observed items in this source window; not proof none exist"
    )
    assert "one Run only" in view.header1 and "scope=bound" in view.header1
    assert not any("no questions" in t for t in texts(view, with_gap=False))


def test_fixture_mode_marks_frozen_rows_and_live_mode_reads_unavailable(
    fake_clock, argv_log
):
    fixture = build(fixture_result("base", fake_clock), fake_clock)
    assert [rv.dispatch_id for rv in fixture.all_rows if rv.frozen] == ["w-003"]
    assert all(("FROZEN" in rv.flags) == rv.frozen for rv in fixture.all_rows)
    assert (
        fixture.synthetic_banner == "SYNTHETIC FIXTURE base, not Orca data"
        and fixture.synthetic_banner in fixture.header1
    )
    live = build(
        live_collector(
            [rows_reply(make_rows(3, 1), total=3)], fake_clock, argv_log
        ).run_once(),
        fake_clock,
    )
    tokens = [t.text for t in live.counts_tokens]
    assert (
        "SETTLED unavailable (no source)" in tokens
        and "POLICY FROZEN unavailable (no source)" in tokens
    )
    assert not any(rv.frozen for rv in live.all_rows) and live.synthetic_banner is None
    assert "mode=live" in live.header1


# -- T43: overflow ------------------------------------------------------------------------------------------------------------------


def test_plus_n_more_never_counts_the_selected_row(fake_clock):
    result = fixture_result("base", fake_clock)
    plain = build(result, fake_clock, Session(show_historical=True))
    target = plain.visible_rows[50].identity
    view = build(result, fake_clock, Session(selected=target, show_historical=True))
    window = view.window(10)
    assert window.shown == 10 and window.total == 80 and window.text == "10/80 shown"
    assert any(rv.selected for rv in window.rows)  # the selected row is kept in view
    assert window.more == 70 and window.more_text == "+70 more"
    assert view.footer(window).endswith("shown 10/80")  # collected is in the strip
    assert view.footer(view.window(None)).endswith("shown 80/80")
    # selected row not in the visible set (filtered out): it is not counted in "+N more" either
    row_view = view.selected
    narrowed = build(
        result,
        fake_clock,
        Session(
            selected=target,
            selected_row=row_view.raw,
            filter_text="run-a",
            show_historical=True,
        ),
    )
    assert target not in {rv.identity for rv in narrowed.visible_rows}
    nw = narrowed.window(4)
    assert nw.total == 10 and nw.more == 6
    everything = view.window(None)
    assert (everything.shown, everything.more, everything.more_text) == (80, 0, "")
    assert view.window(500).text == "80/80 shown"


def test_window_without_a_selection_starts_at_the_top(fake_clock):
    view = build(
        fixture_result("base", fake_clock), fake_clock, Session(show_historical=True)
    )
    window = view.window(5)
    assert [rv.dispatch_id for rv in window.rows] == [
        rv.dispatch_id for rv in view.visible_rows[:5]
    ]
    assert window.more == 75


# -- header, filter, changes, selection --------------------------------------------------------------------------------------------


def test_filter_line_names_the_expression_and_counts(fake_clock):
    view = build(
        fixture_result("base", fake_clock), fake_clock, Session(filter_text="run-a")
    )
    assert view.filter_line == "filter run-a: 10 of 80 collected"
    assert (
        len(view.visible_rows) == 7
    )  # 3 of the 10 are historical and hidden by default
    assert view.historical_note == "3 historical hidden (h)"
    assert "collected 80 / reported 80" in view.collected_text
    assert build(fixture_result("base", fake_clock), fake_clock).filter_line is None


def test_next_action_is_verbatim_and_blank_reads_unknown(fake_clock, argv_log):
    rows = make_rows(3, 1)
    rows[0]["projection"]["nextAction"]["kind"] = "Review-Needed "
    rows[1]["projection"]["nextAction"]["kind"] = "   "
    del rows[2]["projection"]["nextAction"]
    view = build(
        live_collector([rows_reply(rows, total=3)], fake_clock, argv_log).run_once(),
        fake_clock,
    )
    by_dispatch = {rv.dispatch_id: rv.next_action for rv in view.all_rows}
    assert by_dispatch == {
        "w-001": "Review-Needed ",
        "w-002": "unknown",
        "w-003": "unknown",
    }


def test_changed_rows_are_starred_and_counted_since_the_baseline(fake_clock):
    first = fixture_result("base", fake_clock)
    second = fixture_result("base", fake_clock, cycles=2)
    baseline = {r.identity: change_key(r) for r in first.snapshot.rows}
    marked = Session(
        baseline=baseline, mark_wall_time=BASE_TIME.timestamp(), marked=True
    )
    view = build(second, fake_clock, marked)
    assert [rv.dispatch_id for rv in view.all_rows if rv.changed] == ["w-005"]
    assert view.changes_line == "changed since 12:00 (1)"
    restart = build(
        second,
        fake_clock,
        Session(baseline=baseline, mark_wall_time=BASE_TIME.timestamp(), marked=False),
    )
    assert (
        restart.changes_line
        == "new baseline at 12:00 (observer started) | changed since 12:00 (1)"
    )
    # added and removed rows count too
    smaller = dict(baseline)
    gone = next(iter(smaller))
    del smaller[gone]
    smaller[("fixture:base", "w-gone")] = ()
    counted = build(
        second,
        fake_clock,
        Session(baseline=smaller, mark_wall_time=BASE_TIME.timestamp(), marked=True),
    )
    assert (
        counted.changes_line == "changed since 12:00 (3)"
    )  # w-005 changed, one added, one removed
    assert build(second, fake_clock, Session()).changes_line is None  # no baseline yet


def test_a_selected_row_that_left_the_source_stays_selected_with_a_placeholder(
    fake_clock, argv_log
):
    collector = live_collector(
        [
            rows_reply(make_rows(3, 1), total=3),
            rows_reply(make_rows(3, 1)[:2], total=2),
        ],
        fake_clock,
        argv_log,
    )
    first = collector.run_once()
    gone = next(r for r in first.snapshot.rows if r.dispatch_id == "w-003")
    only_two = Collector(FixtureSource("empty"), fake_clock).run_once()
    view = build(
        only_two, fake_clock, Session(selected=gone.identity, selected_row=gone)
    )
    assert view.selection_note == "selected w-003 no longer in source window"
    assert view.selected is not None and "not reobserved" in view.selected.flags
    present = build(
        first, fake_clock, Session(selected=gone.identity, selected_row=gone)
    )
    assert present.selection_note is None and present.selected.selected


def test_inspector_is_built_only_in_inspector_focus_with_full_ids_and_worker_reported_labels(
    fake_clock,
):
    result = fixture_result("long-identifiers", fake_clock)
    ident = build(result, fake_clock).visible_rows[1].identity
    view = build(result, fake_clock, Session(focus="inspector", selected=ident))
    labels = [label for label, _ in view.inspector]
    assert (
        "projection.stage.detail (worker-reported)" in labels
        and "unrecognised keys" in labels
    )
    assert dict(view.inspector)["dispatchId"] == view.selected.raw.dispatch_id
    assert build(result, fake_clock, Session(selected=ident)).inspector is None


def test_source_warnings_and_poll_errors_are_listed_in_the_inspector(
    fake_clock, argv_log
):
    rows = make_rows(1, 1)
    collector = live_collector(
        [rows_reply(rows, total=1, warnings=["w one"]), (2, "", "\x1b[31mboom")],
        fake_clock,
        argv_log,
    )
    collector.run_once()
    failed = collector.run_once()
    view = build(
        failed,
        fake_clock,
        Session(focus="inspector", selected=failed.snapshot.rows[0].identity),
    )
    inspector = dict(view.inspector)
    assert (
        inspector["source warning"] == "w one"
        and inspector["last poll error (sanitized)"] == "boom"
    )


# -- typed snapshot fields on the View (AD-10) ------------------------------------------------------------------------------------------


def test_the_view_carries_every_typed_snapshot_field_as_a_full_value(fake_clock):
    view = build(fixture_result("base", fake_clock), fake_clock)
    meta = view.meta
    assert (meta.cycle, meta.namespace, meta.source_status, meta.source_error) == (
        1,
        "fixture:base",
        "OK",
        None,
    )
    assert (
        meta.generated_at == "2026-11-08T12:00:00Z"
        and meta.source_observed_at == "2026-11-08T12:00:00Z"
    )
    assert (meta.producer_name, meta.producer_version) == (
        "superclaude-observe",
        superclaude.__version__,
    )
    assert (meta.has_more, meta.total, meta.limit) == (False, 80, 100)
    assert meta.scope == {"source": "all"} and set(meta.counts) == {
        "active",
        "reclaimable",
        "retained",
        "released",
    }
    assert (
        meta.collection_state,
        meta.collection_collected,
        meta.collection_changed_during_read,
        meta.collection_duplicates_ignored,
    ) == ("COMPLETE", 80, False, 0)
    assert all(rv.raw.dispatch_id == rv.dispatch_id for rv in view.all_rows)
    not_polled = build(
        Collector(FixtureSource("base"), fake_clock).latest(), fake_clock
    ).meta
    assert (
        not_polled.source_status == "UNKNOWN"
        and not_polled.source_observed_at is UNKNOWN
    )
    assert (
        not_polled.scope is UNKNOWN
        and not_polled.collection_state is None
        and not_polled.total is UNKNOWN
    )
    collector = Collector(FixtureSource("source-loss"), fake_clock)
    for _ in range(3):
        failed = collector.run_once()
    assert (
        build(failed, fake_clock).meta.source_status,
        build(failed, fake_clock).meta.source_error,
    ) == ("ERROR", "timeout")
    fake_clock.advance(60)
    assert build(failed, fake_clock).meta.source_status == "ERROR"
    stale_cycle = fixture_result("base", fake_clock)
    fake_clock.advance(50)
    assert build(stale_cycle, fake_clock).meta.source_status == "STALE"


def test_all_rows_are_in_timestamp_order_newest_first_with_untimed_rows_last(
    fake_clock,
):
    view = build(fixture_result("duplicate-out-of-order", fake_clock), fake_clock)
    assert [rv.dispatch_id for rv in view.all_rows] == ["w-001", "w-002", "w-003"]
    assert [rv.dispatch_id for rv in view.visible_rows] == [
        "w-001",
        "w-002",
    ]  # w-003 is released
    base = build(fixture_result("base", fake_clock), fake_clock)
    assert [rv.dispatch_id for rv in base.all_rows[:3]] == ["w-001", "w-002", "w-003"]


# -- purity --------------------------------------------------------------------------------------------------------------------------------


class StrictClock:
    """Only the three clock methods exist; anything else raises."""

    def __init__(self, clock: FakeClock):
        self._clock = clock

    def monotonic(self):
        return self._clock.monotonic()

    def wall(self):
        return self._clock.wall()

    def local_tz(self):
        return self._clock.local_tz()


def test_same_inputs_build_equal_views_and_build_view_does_no_io(fake_clock):
    result = fixture_result("injection", fake_clock)
    session = Session(filter_text="w-inj", show_historical=True)
    strict = StrictClock(fake_clock)
    assert build_view(result, session, strict) == build_view(result, session, strict)
    assert build_view(result, Session(), strict) == build_view(
        result, Session(), strict
    )
    text = Path(view_module.__file__).read_text(encoding="utf-8")
    assert not re.search(
        r"^\s*(import time|from time|import datetime|from datetime|import os|import pathlib|from pathlib)",
        text,
        re.M,
    )
    assert not re.search(r"\b(time|datetime)\.\w+\(|\bopen\(", text)
    assert not re.search(r"observe\.(adapter|collector|render|export)\b", text)
    assert session == Session(
        filter_text="w-inj", show_historical=True
    )  # inputs untouched


def test_view_reexports_unknown_and_is_the_only_place_that_names_it_as_a_screen_word():
    assert view_module.UNKNOWN is UNKNOWN
    for name in ("export.py", "render.py"):
        path = Path(view_module.__file__).with_name(name)
        if path.exists():
            assert "observe.parse" not in path.read_text(encoding="utf-8")


# -- R2: the coordinator questions panel (T19, T47, T10, T11, T12, T46) --------------------------------------------------

import dataclasses  # noqa: E402

import pytest  # noqa: E402

from superclaude.cli.observe.parse import parse_questions  # noqa: E402
from superclaude.cli.observe.questions import merge_questions  # noqa: E402
from superclaude.cli.observe.view import (  # noqa: E402
    MESSAGES_CELL,
    QUESTIONS_DISCLOSURE,
    QUESTIONS_NOT_HELD,
    Key,
    apply_key,
)
from tests.observe.conftest import (  # noqa: E402
    QRUN,
    make_question_envelope,
    make_question_error,
    make_question_rows,
    routed_runner_responses,
)

WORKER = rows_reply(make_rows(3, 1), total=3)


def question_pair(rows):
    return 0, json.dumps(make_question_envelope(rows))


def error_pair(code, status=1):
    return status, json.dumps(make_question_error(code))


def questions_collector(message, clock, argv_log=None, worker=WORKER):
    argv_log = [] if argv_log is None else argv_log
    runner = FakeRunner(argv_log, [routed_runner_responses(worker, message)])
    return Collector(
        LiveSource(runner, FakeDiscover(argv_log, "/opt/fake/orca")),
        clock,
        run_id=QRUN,
        questions=True,
    )


def panel_of(result, clock, session=None):
    return build_view(result, session or Session(), clock)


def test_count_figure_is_the_figure_of_the_count_line_and_defaults_to_empty(fake_clock):
    import dataclasses

    from superclaude.cli.observe.view import QuestionsPanel

    field = {f.name: f for f in dataclasses.fields(QuestionsPanel)}["count_figure"]
    assert field.default == ""  # a panel built without it carries no figure
    two = panel_of(
        questions_collector(
            question_pair(make_question_rows(2)), fake_clock
        ).run_once(),
        fake_clock,
    ).questions
    assert two.count_figure == "2" and two.counts_line.startswith(
        "seen, not resolved: 2 |"
    )
    none = panel_of(
        questions_collector(question_pair([]), fake_clock).run_once(), fake_clock
    ).questions
    assert none.count_figure == "0"  # "0 (source window only; ...)" gives the figure 0


def test_t19_the_panel_title_and_disclosure_are_literal_and_the_gap_notice_is_replaced(
    fake_clock,
):
    result = questions_collector(
        question_pair(make_question_rows(2)), fake_clock
    ).run_once()
    view = panel_of(result, fake_clock)
    panel = view.questions
    assert panel.title == "COORDINATOR QUESTIONS"
    assert panel.run_line == f"one Run only: {QRUN}"
    assert "at most 100 rows per read, not 100 questions" in panel.disclosure
    assert "bounded best effort; coverage unknown" in panel.disclosure
    assert panel.disclosure == QUESTIONS_DISCLOSURE
    assert panel.disclosure.endswith("bursts over 100 rows between reads may be lost")
    assert view.gap_notice != GAP_NOTICE and "Human" not in view.gap_notice
    assert view.gap_notice.startswith("coordinator questions:")
    assert view.ledger_title == LEDGER_TITLE  # the worker ledger keeps its own title
    assert "coordinator questions OK 0s (one Run " + QRUN + ")" in view.header2
    assert MESSAGES_CELL not in view.header2
    assert panel.counts_line == (
        "seen, not resolved: 2 | closed by evidence: unavailable (no source)"
    )
    assert [q.text.endswith("reason unknown") for q in panel.lines] == [True, True]
    assert [q.qid for q in panel.lines] == ["msg_000000000000", "msg_000000000001"]


def test_t47_with_questions_off_the_view_is_the_release_1_view(fake_clock, argv_log):
    collector = live_collector([WORKER], fake_clock, argv_log)
    result = collector.run_once()
    view = build_view(result, Session(), fake_clock)
    assert view.questions is None and view.gap_notice == GAP_NOTICE
    assert MESSAGES_CELL in view.header2 and "coordinator" not in view.header2
    explicit_off = dataclasses.replace(
        result, question_state="OFF", questions=None, question_read=None
    )
    assert build_view(explicit_off, Session(), fake_clock) == view
    # Questions on but nothing read yet: the gap notice stays, the pending line is shown.
    pending = questions_collector(question_pair([]), fake_clock).latest()
    waiting = build_view(pending, Session(), fake_clock)
    assert waiting.gap_notice == GAP_NOTICE and waiting.questions.state == "PENDING"
    assert waiting.questions.replaces_gap is False
    assert "question read pending" in waiting.questions.summary
    assert "last read" not in waiting.header2 and "not read yet" in waiting.header2


def test_t10_m_on_every_worker_row_leaves_the_question_count_unchanged(fake_clock):
    collector = questions_collector(question_pair(make_question_rows(3)), fake_clock)
    result = collector.run_once()
    session = Session()
    before = build_view(result, session, fake_clock).questions
    view = build_view(result, session, fake_clock)
    for _ in range(3):  # select each worker row in turn and mark
        session, _ = apply_key(session, Key("down"), view, fake_clock)
        view = build_view(result, session, fake_clock)
        session, _ = apply_key(session, Key("text", "m"), view, fake_clock)
        view = build_view(result, session, fake_clock)
    after = view.questions
    assert session.marked is True
    assert (after.counts_line, after.open_total, after.lines) == (
        before.counts_line,
        before.open_total,
        before.lines,
    )


def test_t12_and_t11_retained_and_left_questions_render_with_their_marks(fake_clock):
    two = question_pair(make_question_rows(2))
    one_newer = question_pair(
        make_question_rows(2, start=1)
    )  # question 0 left the window
    collector = questions_collector(
        [two, one_newer, error_pair("consumer_fenced")], fake_clock
    )
    collector.run_once()
    shifted = collector.run_once()
    panel = panel_of(shifted, fake_clock).questions
    assert panel.counts_line.startswith("seen, not resolved: 3 |")
    assert [q.in_window for q in panel.lines] == [False, True, True]
    assert panel.lines[0].text.split("  ")[1] == "[no longer in source window]"
    failed = panel_of(collector.run_once(), fake_clock).questions
    assert failed.state == "FAILED" and failed.code == "consumer-fenced"
    assert failed.state_lines[0].startswith("question read: FAILED (consumer-fenced)")
    assert QUESTIONS_NOT_HELD in failed.state_lines
    assert failed.lines == panel.lines  # a failed read keeps every retained question
    assert failed.counts_line == panel.counts_line


def test_the_source_loss_never_closes_or_lowers_the_count_and_stale_keeps_questions(
    fake_clock,
):
    collector = questions_collector(question_pair(make_question_rows(2)), fake_clock)
    result = collector.run_once()
    fake_clock.advance(46.0)
    stale = panel_of(result, fake_clock).questions
    assert stale.state == "STALE" and stale.state_lines[0] == "question read: STALE 46s"
    assert (
        stale.counts_line.startswith("seen, not resolved: 2 |")
        and len(stale.lines) == 2
    )
    assert "closed" not in " ".join(q.text for q in stale.lines)


def test_an_empty_good_read_never_says_no_questions(fake_clock):
    result = questions_collector(question_pair([]), fake_clock).run_once()
    panel = panel_of(result, fake_clock).questions
    assert panel.empty_text == (
        "no observed questions in this source window; not proof none exist"
    )
    everything = " ".join(
        [panel.summary, panel.counts_line, panel.empty_text, *panel.state_lines]
    ).lower()
    assert "no questions" not in everything
    assert panel.counts_line.startswith(
        "seen, not resolved: 0 (source window only; not proof none exist) |"
    )


def test_a_failed_first_read_names_the_unheld_run_and_shows_unknown_not_zero(
    fake_clock,
):
    for code in ("no_active_terminal", "consumer_fenced"):
        result = questions_collector(error_pair(code), fake_clock).run_once()
        panel = panel_of(result, fake_clock).questions
        assert panel.state == "FAILED" and QUESTIONS_NOT_HELD in panel.state_lines
        assert panel.counts_line.startswith("seen, not resolved: unknown")
        assert panel.replaces_gap and panel.open_total is UNKNOWN


def test_t46_retention_exceeded_reads_unknown_with_the_retained_count(fake_clock):
    result = questions_collector(
        question_pair(make_question_rows(1)), fake_clock
    ).run_once()
    state = None
    for start in range(0, 1001, 100):
        rows = make_question_rows(min(100, 1001 - start), start=start)
        parsed = parse_questions(make_question_envelope(rows), "ns", 1, QRUN)
        state = merge_questions(state, parsed.rows, start // 100 + 1, True, True, QRUN)
    over = dataclasses.replace(result, questions=state)
    panel = panel_of(over, fake_clock).questions
    assert "unknown (retention exceeded)" in panel.counts_line
    assert "retained 1000" in panel.counts_line
    assert panel.open_total is UNKNOWN and (panel.retained, panel.evicted) == (1000, 1)


def test_markup_and_injection_in_a_subject_are_literal_text_in_the_view(fake_clock):
    rows = make_question_rows(1, subject="[bold]loud[/bold] \x1b[31mred\x1b[0m ‮")
    result = questions_collector(question_pair(rows), fake_clock).run_once()
    (line,) = panel_of(result, fake_clock).questions.lines
    assert "[bold]loud[/bold]" in line.text
    assert "\x1b" not in line.text and "‮" not in line.text


def test_window_full_is_shown_at_exactly_100_rows_only(fake_clock):
    full = questions_collector(
        question_pair(make_question_rows(100)), fake_clock
    ).run_once()
    assert panel_of(full, fake_clock).questions.window_full_text == (
        "window full: older questions may be missing"
    )
    short = questions_collector(
        question_pair(make_question_rows(99)), fake_clock
    ).run_once()
    assert panel_of(short, fake_clock).questions.window_full_text is None


def test_the_panel_never_carries_a_body_handle_or_payload(fake_clock):
    result = questions_collector(
        question_pair(make_question_rows(2)), fake_clock
    ).run_once()
    panel = panel_of(result, fake_clock).questions
    flat = repr(panel)
    for forbidden in ("synthetic body", "term_synthetic", "run:run_", "payload"):
        assert forbidden not in flat, forbidden


@pytest.mark.parametrize("n", [0, 1])
def test_questions_pending_summary_is_one_line(fake_clock, n):
    pending = questions_collector(question_pair([]), fake_clock).latest()
    summary = panel_of(pending, fake_clock).questions.summary
    assert "\n" not in summary and QRUN in summary


# -- R3: the question link and the Decision Desk (T58, T59, T63) -----------------------------------------

from superclaude.cli.observe.parse import Coverage  # noqa: E402
from superclaude.cli.observe.view import (  # noqa: E402
    DESK_EVICTED,
    DESK_NO_READ,
    DESK_NO_TEXT,
    DESK_NOT_FOUND,
    DESK_NOT_REOBSERVED,
    DESK_PARTIAL,
    DESK_UNKNOWN_SCOPE,
    DESK_WORKTREE_NOTE,
    QUESTIONS_KEYS_LINE,
    QUESTIONS_LINK_KEYS_LINE,
)
from tests.observe.conftest import question_payload  # noqa: E402

DESK_LABELS = (
    "dispatchId",
    "workerState",
    "dispatchStatus",
    "terminalState",
    "outcome",
    "nextAction.kind",
    "liveness",
    "evidence age",
    "resource.worktreeId",
)


def r3_workers(dispatches=("w-001", "w-002"), worktree="wt-1", terminal="active"):
    rows = make_rows(len(dispatches), 1)
    for row, dispatch in zip(rows, dispatches):
        row["dispatchId"] = dispatch
        row["terminalState"] = terminal
        if worktree is not None:
            row["resource"] = {"worktreeId": worktree}
    return rows_reply(rows, total=len(rows))


def r3_questions(*specs):
    """One reply holding a question per ``(dispatch, text)`` spec, oldest first."""
    rows = []
    for index, (dispatch, text) in enumerate(specs):
        rows += make_question_rows(
            1, start=index, payload=question_payload(dispatch, text)
        )
    return question_pair(rows)


def r3_result(message, clock, worker=None, link=True, cycles=1):
    runner = FakeRunner(
        [],
        [routed_runner_responses(r3_workers() if worker is None else worker, message)],
    )
    collector = Collector(
        LiveSource(runner, FakeDiscover([], "/opt/fake/orca")),
        clock,
        run_id=QRUN,
        questions=True,
        link=link,
    )
    for _ in range(cycles):
        result = collector.run_once()
    return result


def select_next(result, clock, session=None):
    session = session or Session()
    view = build_view(result, session, clock)
    session, _ = apply_key(session, Key("text", "n"), view, clock)
    return session, build_view(result, session, clock)


def test_r3_screen_text_shows_the_question_and_falls_back_to_the_subject(fake_clock):
    message = question_pair(
        make_question_rows(1, payload=question_payload("w-001", "Ship on Friday?"))
        + make_question_rows(1, start=1, payload=question_payload("w-001", "   "))
        + make_question_rows(1, start=2)
    )
    panel = build_view(r3_result(message, fake_clock), Session(), fake_clock).questions
    shown, blank, plain = panel.lines
    assert shown.ask == "Ship on Friday?" and "Ship on Friday?" in shown.screen_text
    assert "synthetic question" not in shown.screen_text
    assert shown.text.endswith("reason unknown") and "Ship on Friday?" not in shown.text
    assert (
        blank.ask == "" and "synthetic question 1" in blank.screen_text
    )  # the subject stays
    assert plain.link == "no payload" and "synthetic question 2" in plain.screen_text
    assert all(line.screen_text.endswith("reason unknown") for line in panel.lines)


def test_r3_with_the_link_off_the_lines_carry_no_link_data(fake_clock):
    message = r3_questions(("w-001", "Ship on Friday?"))
    view = build_view(r3_result(message, fake_clock, link=False), Session(), fake_clock)
    (line,) = view.questions.lines
    assert (line.ask, line.dispatch_id, line.link) == ("", "", "")
    assert line.screen_text == line.text and view.help_line == QUESTIONS_KEYS_LINE
    assert view.desk is None and view.questions.link_on is False


def test_r3_a_linked_question_gives_exactly_nine_labelled_fields_and_the_worktree_note(
    fake_clock,
):
    result = r3_result(r3_questions(("w-002", "Ship on Friday?")), fake_clock)
    _, view = select_next(result, fake_clock)
    desk = view.desk
    assert [label for label, _ in desk.session_fields] == list(DESK_LABELS)
    fields = dict(desk.session_fields)
    assert fields["dispatchId"] == "w-002" and fields["resource.worktreeId"] == "wt-1"
    assert fields["workerState"] == "idle" and fields["terminalState"] == "active"
    assert DESK_WORKTREE_NOTE in desk.notes and desk.link == "linked"
    assert desk.ask == "Ship on Friday?" and desk.qid == "msg_000000000000"
    assert DESK_UNKNOWN_SCOPE not in desk.notes
    assert [q for q in view.questions.lines if q.selected] == [view.questions.lines[0]]
    assert view.help_line == QUESTIONS_LINK_KEYS_LINE


def test_r3_missing_worker_fields_read_unknown_and_an_absent_worktree_says_so(
    fake_clock,
):
    rows = make_rows(1, 1)
    rows[0]["projection"] = {}  # no outcome, next action, liveness or evidence
    result = r3_result(
        r3_questions(("w-001", "q?")), fake_clock, worker=rows_reply(rows, total=1)
    )
    _, view = select_next(result, fake_clock)
    fields = dict(view.desk.session_fields)
    assert fields["resource.worktreeId"] == ABSENT_IN_SOURCE
    for label in ("outcome", "nextAction.kind", "evidence age"):
        assert fields[label] == "unknown", label
    assert all(value.strip() for value in fields.values())  # never blank


def test_r3_a_stale_or_failed_worker_read_adds_the_stale_note(fake_clock):
    result = r3_result(r3_questions(("w-001", "q?")), fake_clock)
    fake_clock.advance(50)
    _, view = select_next(result, fake_clock)
    assert any(
        n.startswith("worker list STALE; values as of ") for n in view.desk.notes
    )
    failed = r3_result(
        r3_questions(("w-001", "q?")),
        fake_clock,
        worker=[r3_workers(), (1, json.dumps({"ok": False, "error": {"code": "x"}}))],
        cycles=2,
    )
    _, view = select_next(failed, fake_clock)
    assert any(
        n.startswith("worker list FAILED; values as of ") for n in view.desk.notes
    )
    assert dict(view.desk.session_fields)["dispatchId"] == "w-001"  # last good rows


def test_r3_a_joined_row_that_was_not_reobserved_says_so(fake_clock):
    result = r3_result(
        r3_questions(("w-001", "q?")),
        fake_clock,
        worker=[r3_workers(("w-001", "w-002")), r3_workers(("w-002",))],
        cycles=2,
    )
    _, view = select_next(result, fake_clock)
    assert DESK_NOT_REOBSERVED in view.desk.notes
    assert dict(view.desk.session_fields)["dispatchId"] == "w-001"


def test_r3_a_hidden_or_filtered_worker_still_joins(fake_clock):
    result = r3_result(
        r3_questions(("w-001", "q?")),
        fake_clock,
        worker=r3_workers(("w-001", "w-002"), terminal="released"),
    )
    _, view = select_next(result, fake_clock)
    assert (
        view.visible_rows == () and view.desk.session_fields
    )  # released rows are hidden
    session, _ = select_next(result, fake_clock, Session(filter_text="zzz-no-match"))
    view = build_view(result, session, fake_clock)
    assert (
        view.visible_rows == ()
        and dict(view.desk.session_fields)["dispatchId"] == "w-001"
    )
    assert DESK_NOT_FOUND not in view.desk.notes


def test_r3_a_dispatch_missing_from_the_rows_says_not_found_and_partial_adds_the_rest(
    fake_clock,
):
    result = r3_result(r3_questions(("w-999", "q?")), fake_clock)
    _, view = select_next(result, fake_clock)
    assert view.desk.session_fields == () and DESK_NOT_FOUND in view.desk.notes
    assert DESK_PARTIAL not in view.desk.notes
    partial = dataclasses.replace(
        result, coverage=dataclasses.replace(result.coverage, stopped_by_cap=True)
    )
    assert isinstance(partial.coverage, Coverage)
    _, view = select_next(partial, fake_clock)
    assert DESK_NOT_FOUND in view.desk.notes and DESK_PARTIAL in view.desk.notes


def test_r3_no_worker_read_yet_is_not_reported_as_not_found(fake_clock):
    bad = (1, json.dumps({"ok": False, "error": {"code": "x"}}))
    result = r3_result(r3_questions(("w-001", "q?")), fake_clock, worker=bad)
    assert result.snapshot is None
    _, view = select_next(result, fake_clock)
    assert DESK_NO_READ in view.desk.notes and DESK_NOT_FOUND not in view.desk.notes


@pytest.mark.parametrize(
    ("payload", "sender", "reason"),
    [
        (None, "dispatch:w-001", "no payload"),
        ("{bad", "dispatch:w-001", "payload not readable"),
        (json.dumps({"question": "q?"}), "dispatch:w-001", "payload has no dispatchId"),
        (question_payload("w-001", "q?"), "term_other", "sender mismatch"),
    ],
)
def test_r3_each_unlinked_reason_reads_affected_scope_unknown(
    fake_clock, payload, sender, reason
):
    message = question_pair(make_question_rows(1, payload=payload, from_handle=sender))
    _, view = select_next(r3_result(message, fake_clock), fake_clock)
    desk = view.desk
    assert desk.session_fields == () and desk.link == reason
    assert desk.notes[:2] == (DESK_UNKNOWN_SCOPE, reason)
    assert "dispatchId" not in repr(desk.session_fields)


def test_r3_a_linked_question_with_no_text_says_so(fake_clock):
    _, view = select_next(
        r3_result(r3_questions(("w-001", "")), fake_clock), fake_clock
    )
    assert view.desk.ask == DESK_NO_TEXT and view.desk.session_fields


def test_r3_a_dispatch_id_of_unknown_never_joins_a_row_with_an_absent_id(fake_clock):
    rows = make_rows(1, 1)
    del rows[0]["dispatchId"]
    result = r3_result(
        r3_questions(("unknown", "q?")), fake_clock, worker=rows_reply(rows, total=1)
    )
    _, view = select_next(result, fake_clock)
    assert view.desk.session_fields == () and DESK_NOT_FOUND in view.desk.notes


def test_r3_two_questions_sharing_a_worktree_each_show_only_their_own_session(
    fake_clock,
):
    result = r3_result(
        r3_questions(("w-001", "first?"), ("w-002", "second?")), fake_clock
    )
    session, first = select_next(result, fake_clock)
    session, _ = apply_key(session, Key("text", "n"), first, fake_clock)
    second = build_view(result, session, fake_clock)
    first_fields, second_fields = (
        dict(first.desk.session_fields),
        dict(second.desk.session_fields),
    )
    assert (first_fields["dispatchId"], second_fields["dispatchId"]) == (
        "w-001",
        "w-002",
    )
    assert first_fields["resource.worktreeId"] == second_fields["resource.worktreeId"]
    assert "w-002" not in repr(first.desk) and "w-001" not in repr(second.desk)
    assert len(first.desk.session_fields) == len(second.desk.session_fields) == 9


def test_r3_an_evicted_selection_reads_no_longer_in_source_window(fake_clock):
    result = r3_result(r3_questions(("w-001", "q?")), fake_clock)
    view = build_view(result, Session(selected_question=(QRUN, "msg_gone")), fake_clock)
    assert view.desk.notes == (DESK_EVICTED.format(qid="msg_gone"),)
    assert view.desk.session_fields == ()


def test_r3_the_desk_is_none_with_the_link_off_or_no_question_selected(fake_clock):
    linked = r3_result(r3_questions(("w-001", "q?")), fake_clock)
    assert build_view(linked, Session(), fake_clock).desk is None
    selected = Session(selected_question=(QRUN, "msg_000000000000"))
    off = r3_result(r3_questions(("w-001", "q?")), fake_clock, link=False)
    assert build_view(off, selected, fake_clock).desk is None
    assert build_view(linked, selected, fake_clock).desk is not None


# -- the progress band (issue 1099, Task 13); the cases are in test_progress_view.py ------------


def test_the_progress_band_data_of_a_fixture_read(fake_clock):
    from tests.observe.test_progress_view import progress_doc, sweep_read, view_of

    band = view_of(
        fake_clock, sweep_read(fake_clock, progress_doc(fake_clock))
    ).progress

    project = band.project
    assert (project.active, project.partial, project.done, project.total) == (
        1,
        True,
        3,
        5,
    )
    assert (project.open, project.blocked, project.awaiting_final) == (2, 1, 1)
    assert (project.known, project.known_of, band.age_seconds) == (1, 2, 40)
    assert len(band.rows) == 3  # every row, in display order
    assert (
        view_of(
            fake_clock, sweep_read(fake_clock, progress_doc(fake_clock)), show=False
        ).progress
        is None
    )


def test_vote_keys_need_a_selected_question_and_show_on_the_desk(fake_clock):
    from dataclasses import replace

    from superclaude.cli.observe.view import Effect

    message = r3_questions(("w-002", "Ship on Friday?"))
    result = r3_result(message, fake_clock)
    view = build_view(result, Session(), fake_clock)
    for char in ("y", "x"):  # nothing selected
        assert (
            apply_key(Session(), Key("text", char), view, fake_clock)[1] is Effect.NONE
        )
    session = apply_key(Session(), Key("text", "n"), view, fake_clock)[0]
    view = build_view(result, session, fake_clock)
    assert view.desk.vote_line == ""
    for char, effect in (("y", Effect.VOTE_YES), ("x", Effect.VOTE_NO)):
        assert apply_key(session, Key("text", char), view, fake_clock)[1] is effect
        for focus in ("filter", "inspector"):
            typed = replace(session, focus=focus)
            assert (
                apply_key(typed, Key("text", char), view, fake_clock)[1] is Effect.NONE
            )
    for right, line in (
        (True, "your vote: right call"),
        (False, "your vote: not the right call"),
    ):
        voted = replace(session, votes={session.selected_question: right})
        assert build_view(result, voted, fake_clock).desk.vote_line == line
    off = build_view(r3_result(message, fake_clock, link=False), session, fake_clock)
    assert apply_key(session, Key("text", "y"), off, fake_clock)[1] is Effect.NONE


def test_the_saved_vote_is_drawn_in_the_question_pane(fake_clock):
    from dataclasses import replace

    from superclaude.cli.observe.commands import resolve_policy
    from superclaude.cli.observe.render import _desk_question_pane

    result = r3_result(r3_questions(("w-002", "Ship on Friday?")), fake_clock)
    view = build_view(result, Session(), fake_clock)
    session = apply_key(Session(), Key("text", "n"), view, fake_clock)[0]
    voted = replace(session, votes={session.selected_question: False})
    policy = resolve_policy({}, "utf-8", {}, 160, 40)
    desk = build_view(result, voted, fake_clock).desk
    pane = "\n".join(str(line) for line in _desk_question_pane(desk, 80, policy))
    assert "your vote: not the right call" in pane
