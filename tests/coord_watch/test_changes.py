"""The change detector (issue 1347, Task 7; design-spec.md section 7).

The observations are built directly from ``Row`` objects, and time is the ``observed_at`` string of
each observation, so no clock is read or patched. ``at(n)`` is the stamp ``n`` seconds after ``T0``.
"""

from __future__ import annotations

import copy
from dataclasses import replace
from datetime import datetime, timedelta, timezone

import pytest

from superclaude.cli.coord_watch import changes, pending
from superclaude.cli.coord_watch import state as watch_state
from superclaude.cli.coord_watch.changes import (
    BOOTSTRAP_LINES,
    HEALTH_LIMIT,
    HYSTERESIS_S,
    STUCK_TICKS,
    DetectorState,
    detect,
    is_decision_change,
)
from superclaude.cli.coord_watch.observation import (
    INBOX_SOURCE,
    INPUT_UNUSABLE,
    Observation,
    Row,
    Unusable,
    fold,
    observe,
)
from superclaude.cli.sweep import report as sweep_report
from superclaude.cli.sweep.classify import classify_all
from superclaude.cli.sweep.models import RequestRun
from tests.sweep.test_classify import at as clock
from tests.sweep.test_classify import (  # noqa: F401  (path_b is a fixture)
    entry,
    make_ctx,
    pane_row,
    path_b,
    sweep_input,
    tail,
)

T0 = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)
RUN = "run_aaaaaaaaaaaa"


def at(seconds: int) -> str:
    return (T0 + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def row(
    row_id,
    *,
    cls="working",
    kind=None,
    rule="running",
    unread=False,
    result=None,
    progress="advancing",
    settled=False,
    retry="none",
):
    return Row(
        row_id=row_id,
        class_name=cls,
        waiting_kind=kind,
        rule=rule,
        policy=None,
        person_started=False,
        result=result,
        notes=(),
        unread=unread,
        progress=progress,
        settled=settled,
        retry=retry,
    )


def obs(seconds, *rows, complete=True):
    return Observation(
        observed_at=at(seconds),
        run=RUN,
        window="6h",
        rows={r.row_id: r for r in rows},
        complete=complete,
    )


def seeded(*rows, **state) -> DetectorState:
    """A seeded state whose baseline holds ``rows`` as already delivered."""
    base = {r.row_id: {**fold(None, r, at(0)), "entered_in_ask": False} for r in rows}
    return DetectorState(baseline=base, seeded=True, **state)


def run(state: DetectorState, *observations: Observation):
    """Feed observations in order, carrying the stored state; return the last detection."""
    result = None
    for o in observations:
        result = detect(o, state, at(0))
        state = result.state()
    return result


def kinds(result):
    return [(c["kind"], c["row_id"]) for c in result.changes]


# --- the rows of the section 7.2 table ----------------------------------------------------------


def test_a_new_row_is_announced_at_once_and_only_the_snapshot_holds_it():
    state = seeded(row("orca:d1"))

    result = detect(
        obs(300, row("orca:d1"), row("orca:d2", cls="finished")), state, at(300)
    )

    assert kinds(result) == [("new_row", "orca:d2")]
    assert "orca:d2" in result.snapshot
    assert (
        "orca:d2" not in result.baseline
    )  # the baseline moves only on an accepted send


def no_decision_change(result) -> bool:
    return not any(
        is_decision_change(c) or c["kind"] == "new_decision" for c in result.changes
    )


def test_a_new_row_that_is_a_decision_is_only_a_new_row_check_p():
    """Check P (FR-027): a seeded watcher emits no decision-kind change for a new decision row."""
    result = detect(
        obs(300, row("orca:d2", kind="a", cls="waiting on a person")), seeded(), at(300)
    )

    assert kinds(result) == [("new_row", "orca:d2")]
    assert no_decision_change(result)
    # the non-decision change is byte for byte what it was before the muting
    assert result.changes[0] == {
        "kind": "new_row",
        "row_id": "orca:d2",
        "from": None,
        "to": {
            "class": "waiting on a person",
            "waiting_kind": "a",
            "rule": "running",
            "policy": None,
            "person_started": False,
            "result": None,
            "progress": "advancing",
            "retry": "none",
        },
    }
    assert result.snapshot["orca:d2"]["waiting_kind"] == "a"


def test_a_row_that_enters_the_decision_set_emits_nothing_and_the_baseline_follows_it():
    state = seeded(row("orca:d1"))

    result = detect(obs(300, row("orca:d1", kind="a", cls="waiting")), state, at(300))

    assert result.quiet and no_decision_change(result)
    assert result.candidates == {}  # the class move is swallowed, as it was before
    assert result.snapshot["orca:d1"]["waiting_kind"] == "a"
    # silent bookkeeping: the stored baseline follows the row, so nothing is compared with stale fields
    assert result.baseline["orca:d1"]["waiting_kind"] == "a"
    assert result.baseline["orca:d1"]["class"] == "waiting"


def test_a_row_that_entered_the_decision_set_still_reports_its_later_changes():
    """The muted kind must not hide the non-decision kinds of the same row afterwards."""
    state = seeded(row("orca:d1"))
    entered = detect(
        obs(300, row("orca:d1", kind="a", cls="waiting")), state, at(300)
    ).state()

    later = run(
        entered,
        obs(600, row("orca:d1", kind="a", cls="waiting", result="failed")),
        obs(
            600 + HYSTERESIS_S, row("orca:d1", kind="a", cls="waiting", result="failed")
        ),
    )

    assert kinds(later) == [("result_changed", "orca:d1")]
    assert later.changes[0]["from"] == {"result": None}
    assert later.changes[0]["to"] == {"result": "failed"}


def test_a_difference_in_a_read_row_creates_a_candidate_and_sends_nothing():
    state = seeded(row("orca:d1"))

    result = detect(obs(300, row("orca:d1", cls="idle")), state, at(300))

    assert result.quiet
    cand = result.candidates["diff:orca:d1"]
    assert cand["kind"] == "class_changed"
    assert (cand["agree_count"], cand["first_obs_at"], cand["last_obs_id"]) == (
        1,
        at(300),
        at(300),
    )
    assert cand["from"] == {"class": "working"} and cand["to"] == {"class": "idle"}


def test_the_same_difference_a_distinct_observation_240_seconds_later_is_reported():
    state = seeded(row("orca:d1"))

    result = run(
        state,
        obs(300, row("orca:d1", cls="idle")),
        obs(300 + HYSTERESIS_S, row("orca:d1", cls="idle")),
    )

    assert kinds(result) == [("class_changed", "orca:d1")]
    assert result.changes[0]["from"] == {"class": "working"}
    assert result.candidates == {}
    assert result.snapshot["orca:d1"]["class"] == "idle"


def test_a_result_only_difference_is_a_result_changed():
    state = seeded(row("orca:d1"))

    result = run(
        state,
        obs(300, row("orca:d1", result="succeeded")),
        obs(600, row("orca:d1", result="succeeded")),
    )

    assert kinds(result) == [("result_changed", "orca:d1")]


# --- a worker that goes quiet (issue 1599) -------------------------------------------------------


def adopted(result) -> DetectorState:
    """The state after an accepted send: the baseline becomes the detection's snapshot."""
    return DetectorState(baseline=result.snapshot, seeded=True)


def test_a_row_that_goes_quiet_sends_one_wake_and_then_nothing_while_it_stays_quiet():
    state = seeded(row("orca:d1"))

    first = detect(obs(300, row("orca:d1", progress="quiet")), state, at(300))
    assert first.quiet  # the first observation only creates a candidate
    cand = first.candidates["diff:orca:d1"]
    assert (cand["kind"], cand["from"], cand["to"]) == (
        "class_changed",
        {"progress": "advancing"},
        {"progress": "quiet"},
    )

    woke = detect(
        obs(300 + HYSTERESIS_S, row("orca:d1", progress="quiet")),
        first.state(),
        at(300 + HYSTERESIS_S),
    )
    assert kinds(woke) == [("class_changed", "orca:d1")]
    assert woke.changes[0]["from"] == {"progress": "advancing"}
    assert woke.changes[0]["to"] == {"progress": "quiet"}

    # Detection.state() keeps the old baseline; only an accepted send adopts the snapshot
    third = detect(
        obs(300 + 2 * HYSTERESIS_S, row("orca:d1", progress="quiet")),
        adopted(woke),
        at(300 + 2 * HYSTERESIS_S),
    )
    assert not third.changes and not third.candidates


def test_a_row_that_returns_to_advancing_before_confirmation_sends_nothing():
    state = seeded(row("orca:d1"))

    result = run(
        state,
        obs(300, row("orca:d1", progress="quiet")),
        obs(360, row("orca:d1")),
        obs(360 + HYSTERESIS_S, row("orca:d1")),
    )

    assert not result.changes and not result.candidates


def test_a_row_that_returns_to_advancing_after_the_wake_sends_one_change_back():
    state = seeded(row("orca:d1", progress="quiet"))

    back = run(
        state,
        obs(300, row("orca:d1")),
        obs(300 + HYSTERESIS_S, row("orca:d1")),
    )
    assert kinds(back) == [("class_changed", "orca:d1")]
    assert back.changes[0]["from"] == {"progress": "quiet"}
    assert back.changes[0]["to"] == {"progress": "advancing"}

    after = detect(
        obs(300 + 2 * HYSTERESIS_S, row("orca:d1")),
        adopted(back),
        at(300 + 2 * HYSTERESIS_S),
    )
    assert not after.changes and not after.candidates


def test_a_baseline_written_without_progress_sends_nothing_for_an_advancing_row():
    record = fold(None, row("orca:d1"), at(0))
    del record["progress"]  # a baseline file written before issue 1599
    state = DetectorState(
        baseline={"orca:d1": {**record, "entered_in_ask": False}}, seeded=True
    )

    result = run(
        state,
        obs(300, row("orca:d1")),
        obs(300 + HYSTERESIS_S, row("orca:d1")),
    )

    assert not result.changes and not result.candidates


def test_hysteresis_floor_one_second_short_reports_nothing_and_the_floor_itself_reports():
    state = seeded(row("orca:d1"))
    first = obs(300, row("orca:d1", cls="idle"))

    short = run(state, first, obs(300 + HYSTERESIS_S - 1, row("orca:d1", cls="idle")))
    exact = run(state, first, obs(300 + HYSTERESIS_S, row("orca:d1", cls="idle")))

    assert short.quiet and short.candidates["diff:orca:d1"]["agree_count"] == 1
    assert kinds(exact) == [("class_changed", "orca:d1")]


def test_two_ticks_over_one_observed_at_count_once_however_late_they_run():
    state = seeded(row("orca:d1"))
    same = obs(300, row("orca:d1", cls="idle"))

    result = None
    for _ in range(3):
        result = detect(same, state if result is None else result.state(), at(900))

    assert result.quiet
    assert result.candidates["diff:orca:d1"]["agree_count"] == 1


def test_a_revert_before_confirmation_clears_the_candidate_and_reports_nothing():
    state = seeded(row("orca:d1"))

    result = run(
        state,
        obs(300, row("orca:d1", cls="idle")),
        obs(600, row("orca:d1")),
        obs(900, row("orca:d1")),
    )

    assert result.quiet and result.candidates == {}


def test_a_different_new_value_replaces_the_candidate_with_a_count_of_one():
    state = seeded(row("orca:d1"))

    result = run(
        state,
        obs(300, row("orca:d1", cls="idle")),
        obs(400, row("orca:d1", cls="stalled")),
    )

    cand = result.candidates["diff:orca:d1"]
    assert result.quiet
    assert (cand["to"], cand["first_obs_at"], cand["agree_count"]) == (
        {"class": "stalled"},
        at(400),
        1,
    )


def test_an_unread_row_neither_advances_nor_resets_its_candidate_and_counts_ticks():
    state = seeded(row("orca:d1"))
    first = obs(300, row("orca:d1", cls="idle"))

    result = run(
        state,
        first,
        obs(700, row("orca:d1", cls="idle", unread=True)),
        obs(
            800, row("orca:d1", unread=True)
        ),  # even a revert on an unread row is ignored
    )

    cand = result.candidates["diff:orca:d1"]
    assert result.quiet and cand["first_obs_at"] == at(300) and cand["agree_count"] == 1
    assert result.unread_ticks == {"orca:d1": 2}


def test_six_unread_observations_mark_the_row_stuck_partial_and_a_read_resets_the_count():
    state = seeded(row("orca:d1"))
    unread = [
        obs(100 * n, row("orca:d1", unread=True)) for n in range(1, STUCK_TICKS + 1)
    ]

    result = run(state, *unread)
    assert result.stuck_partial == ("orca:d1",)
    assert result.unread_ticks == {"orca:d1": STUCK_TICKS}

    reset = detect(obs(900, row("orca:d1")), result.state(), at(900))
    assert reset.unread_ticks == {} and reset.stuck_partial == ()


def test_an_absent_row_with_proof_of_completeness_becomes_a_gone_candidate_then_is_reported():
    state = seeded(row("orca:d1"), row("orca:d2"))

    first = run(state, obs(300, row("orca:d2")))
    assert first.quiet and first.candidates["gone:orca:d1"]["agree_count"] == 1

    late = detect(obs(300 + HYSTERESIS_S, row("orca:d2")), first.state(), at(0))
    assert kinds(late) == [("row_gone", "orca:d1")]
    assert "orca:d1" not in late.snapshot and late.candidates == {}


def test_a_row_that_reappears_clears_its_gone_candidate():
    state = seeded(row("orca:d1"))

    result = run(state, obs(300), obs(400, row("orca:d1")), obs(700))

    assert result.quiet
    assert result.candidates["gone:orca:d1"]["first_obs_at"] == at(700)


def test_an_absent_row_without_proof_of_completeness_changes_nothing():
    state = seeded(row("orca:d1"))

    result = run(state, obs(300, complete=False), obs(700, complete=False))

    assert result.quiet and result.candidates == {}
    assert result.snapshot == state.baseline


# --- quiet ticks -----------------------------------------------------------------------------------


def test_an_empty_change_list_is_a_quiet_tick_that_leaves_the_baseline_untouched():
    state = seeded(row("orca:d1"), row("orca:d2", kind="a", cls="waiting"))
    before = copy.deepcopy(state)

    result = detect(
        obs(300, row("orca:d1"), row("orca:d2", kind="a", cls="waiting")),
        state,
        at(300),
    )

    assert result.quiet and result.changes == ()
    assert result.baseline == before.baseline and result.snapshot == before.baseline
    assert state == before  # the input is never changed


def test_changes_are_sorted_by_kind_order_then_row_id():
    state = seeded(row("orca:b"), row("orca:z"))

    result = detect(
        obs(
            300,
            row("orca:b"),
            row("orca:new2", cls="finished"),
            row("orca:new1", kind="a", cls="waiting on a person"),
        ),
        state,
        at(300),
    )
    result = run(
        state,
        obs(
            300,
            row("orca:b"),
            row("orca:new2", cls="finished"),
            row("orca:new1", kind="a", cls="waiting on a person"),
        ),
    )

    assert kinds(result) == [
        ("new_row", "orca:new1"),
        ("new_row", "orca:new2"),
    ]


# --- terminal asks (section 6.4) ------------------------------------------------------------------------


def asking(row_id="transcript:s1"):
    return row(row_id, cls="waiting", kind="a", rule="terminal_ask")


def test_running_ask_running_reports_nothing():
    state = seeded(row("transcript:s1"))

    result = run(
        state,
        obs(300, asking()),
        obs(900, asking()),
        obs(1200, row("transcript:s1")),
        obs(1800, row("transcript:s1")),
    )

    assert result.quiet and result.candidates == {}


def test_a_row_first_seen_in_an_ask_is_announced_once_when_it_leaves():
    state = seeded()

    during = run(state, obs(300, asking()))
    assert during.quiet and during.baseline["transcript:s1"]["entered_in_ask"] is True

    left = detect(obs(600, row("transcript:s1")), during.state(), at(600))
    assert kinds(left) == [("new_row", "transcript:s1")]
    assert left.snapshot["transcript:s1"]["entered_in_ask"] is False


def test_a_row_seeded_while_in_an_ask_leaves_it_without_a_class_change():
    first = detect(obs(300, asking()), DetectorState(), at(300))
    assert first.baseline["transcript:s1"]["seeded_in_ask"] is True

    left = run(
        first.state(), obs(600, row("transcript:s1")), obs(1200, row("transcript:s1"))
    )

    assert left.quiet and left.candidates == {}  # no wake caused by the ask itself
    assert left.baseline["transcript:s1"]["rule"] == "running"
    assert not left.baseline["transcript:s1"].get("seeded_in_ask")

    later = run(
        left.state(),
        obs(1500, row("transcript:s1", cls="idle")),
        obs(1800, row("transcript:s1", cls="idle")),
    )
    assert kinds(later) == [
        ("class_changed", "transcript:s1")
    ]  # a real change still goes through


def test_a_row_seeded_in_an_ask_that_leaves_into_a_decision_emits_no_decision_kind():
    first = detect(obs(300, asking()), DetectorState(), at(300))

    left = detect(
        obs(600, row("transcript:s1", kind="a", cls="waiting")), first.state(), at(600)
    )

    assert left.quiet and no_decision_change(left)
    assert left.baseline["transcript:s1"]["waiting_kind"] == "a"
    assert not left.baseline["transcript:s1"].get("seeded_in_ask")


def test_a_row_first_seen_in_an_ask_that_leaves_into_a_decision_is_only_a_new_row():
    during = run(seeded(), obs(300, asking()))

    left = detect(
        obs(600, row("transcript:s1", kind="a", cls="waiting")), during.state(), at(600)
    )

    assert kinds(left) == [("new_row", "transcript:s1")]
    assert no_decision_change(left)


def test_a_row_first_seen_in_an_ask_that_vanishes_is_never_gone():
    state = seeded()

    result = run(state, obs(300, asking()), obs(600), obs(1200))

    assert result.quiet and result.candidates == {}
    assert "transcript:s1" not in result.baseline


def test_an_ask_row_is_not_a_decision_so_it_does_not_enter_the_decision_set():
    state = seeded(row("transcript:s1"))

    result = detect(obs(300, asking()), state, at(300))

    assert result.quiet


# --- the first seed and the recovery bootstrap (DA-9, N3, N4) -----------------------------------------------


def decision(i):
    return row(f"orca:d{i:03d}", kind="a", cls="waiting on a person")


def test_the_first_complete_observation_seeds_every_row_and_lists_no_decision():
    rows = [row("orca:run1"), decision(1), asking("transcript:s9")]

    result = detect(obs(300, *rows), DetectorState(), at(300))

    assert result.seeded is True
    assert set(result.baseline) == {"orca:run1", "orca:d001", "transcript:s9"}
    assert result.baseline == result.snapshot
    assert result.changes == () and result.quiet  # the decision bootstrap is muted


def test_a_seed_with_no_outstanding_decision_sends_nothing_but_seeds():
    result = detect(obs(300, row("orca:run1")), DetectorState(), at(300))

    assert result.seeded and result.quiet and "orca:run1" in result.baseline


def test_an_incomplete_first_observation_seeds_nothing_and_sends_nothing():
    result = detect(obs(300, decision(1), complete=False), DetectorState(), at(300))

    assert not result.seeded and result.quiet and result.baseline == {}


def test_a_first_seed_of_many_decisions_lists_none_of_them():
    rows = [decision(i) for i in range(BOOTSTRAP_LINES + 5)]

    result = detect(obs(300, *rows), DetectorState(), at(300))

    assert result.changes == () and len(result.baseline) == BOOTSTRAP_LINES + 5


def test_a_recovery_bootstrap_lists_at_most_20_rows_and_counts_the_rest():
    rows = [decision(i) for i in range(BOOTSTRAP_LINES + 5)]

    [boot] = detect(obs(300, *rows), DetectorState(), at(300), recovery=True).changes

    assert len(boot["rows"]) == BOOTSTRAP_LINES and boot["more"] == 5
    assert boot["full_state"] is True


def test_a_recovery_bootstrap_holds_the_full_state_even_when_nothing_is_waiting():
    rows = [row("orca:run1"), row("orca:run2")]

    [boot] = detect(obs(300, *rows), DetectorState(), at(300), recovery=True).changes

    assert boot["full_state"] is True and len(boot["rows"]) == 2


def test_a_seeded_state_never_bootstraps_again():
    state = seeded(row("orca:d1"))

    assert (
        detect(obs(300, row("orca:d1"), decision(1)), state, at(300)).changes[0]["kind"]
        != "bootstrap"
    )


def test_a_recovery_bootstrap_is_not_a_decision_kind_and_is_still_emitted():
    rows = [decision(1)]

    complete = detect(obs(300, *rows), DetectorState(), at(300), recovery=True)
    incomplete = detect(
        obs(300, *rows, complete=False), DetectorState(), at(300), recovery=True
    )

    assert [c["kind"] for c in complete.changes] == ["bootstrap"]
    assert not is_decision_change(complete.changes[0])
    assert incomplete.changes == ()


def test_is_decision_change_names_exactly_the_muted_kinds():
    assert is_decision_change({"kind": "new_decision", "row_id": "orca:d1"})
    assert is_decision_change({"kind": "bootstrap", "full_state": False, "rows": []})
    for kind in (
        "new_row",
        "result_changed",
        "class_changed",
        "row_gone",
        "watch_degraded",
        "watch_recovered",
    ):
        assert not is_decision_change({"kind": kind, "row_id": "orca:d1"})
    assert not is_decision_change({"kind": "bootstrap", "full_state": True})


def test_non_decision_changes_are_emitted_as_before_beside_a_decision_row():
    """A decision row in the scan changes nothing about the other kinds (exact expected changes)."""
    state = seeded(
        row("orca:a"), row("orca:b"), decision(1), row("orca:n"), decision(2)
    )
    changed = [
        row("orca:a", cls="idle"),
        row("orca:b", result="failed"),
        decision(1),
        row("orca:n"),
        decision(2),
    ]

    result = run(state, obs(300, *changed), obs(300 + HYSTERESIS_S, *changed))

    assert kinds(result) == [
        ("class_changed", "orca:a"),
        ("result_changed", "orca:b"),
    ]
    assert result.changes[0] == {
        "kind": "class_changed",
        "row_id": "orca:a",
        "from": {"class": "working"},
        "to": {"class": "idle"},
    }
    assert result.changes[1] == {
        "kind": "result_changed",
        "row_id": "orca:b",
        "from": {"result": None},
        "to": {"result": "failed"},
    }
    first = detect(
        obs(
            300,
            row("orca:a"),
            row("orca:b"),
            decision(1),
            row("orca:n", cls="finished"),
            decision(2),
        ),
        seeded(row("orca:a"), row("orca:b"), decision(1)),
        at(300),
    )
    assert kinds(first) == [("new_row", "orca:d002"), ("new_row", "orca:n")]
    assert no_decision_change(first)


# --- health ---------------------------------------------------------------------------------------------


def unusable():
    return Unusable(INPUT_UNUSABLE, "rows")


def test_unusable_observations_report_watch_degraded_once_at_the_health_limit():
    state = seeded(row("orca:d1"))
    seen = []
    for _ in range(HEALTH_LIMIT + 2):
        result = detect(unusable(), state, at(0))
        state = result.state()
        seen.append(kinds(result))

    assert seen[HEALTH_LIMIT - 1] == [("watch_degraded", "")]
    assert [k for i, k in enumerate(seen) if i != HEALTH_LIMIT - 1] == [[]] * (
        HEALTH_LIMIT + 1
    )
    assert state.degraded and state.consecutive_unreadable == HEALTH_LIMIT + 2


def test_a_complete_observation_after_degradation_reports_watch_recovered_and_resets():
    state = seeded(row("orca:d1"), degraded=True, consecutive_unreadable=5)

    result = detect(obs(300, row("orca:d1")), state, at(300))

    assert kinds(result) == [("watch_recovered", "")]
    assert result.degraded is False and result.consecutive_unreadable == 0


def test_an_incomplete_observation_does_not_recover_a_degraded_watcher():
    state = seeded(row("orca:d1"), degraded=True)

    result = detect(obs(300, row("orca:d1"), complete=False), state, at(300))

    assert result.quiet and result.degraded is True


def test_an_observed_at_that_does_not_parse_is_unusable():
    bad = Observation(
        observed_at="not a time", run=RUN, window="6h", rows={}, complete=True
    )

    result = detect(bad, seeded(), at(0))

    assert result.consecutive_unreadable == 1 and result.quiet


def test_the_detector_never_changes_the_state_it_is_given():
    state = seeded(row("orca:d1"), row("orca:d2"))
    before = copy.deepcopy(state)

    detect(obs(300, row("orca:d1", cls="idle"), row("orca:new")), state, at(300))
    detect(obs(300), state, at(300))

    assert state == before


def test_the_module_names_only_the_documented_constants():
    assert (HYSTERESIS_S, STUCK_TICKS, HEALTH_LIMIT, BOOTSTRAP_LINES) == (240, 6, 3, 20)
    assert changes.KIND_ORDER[0] == "bootstrap"


# --- the per-source seed marker (issue 1347, stage 2, Task 4) ------------------------------------
# A source is a family of rows: ``pr:`` rows are source ``pr``, ``inbox:`` rows source ``inbox``, every
# other row source ``workers`` (whose completeness is ``Observation.complete``). ``DetectorState.sources``
# maps a source to the observed_at of its first complete read.

WORKERS_ONLY = frozenset({"workers"})
WITH_PR = frozenset({"workers", "pr"})


def src_obs(seconds, *rows, scanned, complete=True):
    """An observation that says which sources it scanned complete."""
    return Observation(
        observed_at=at(seconds),
        run=RUN,
        window="6h",
        rows={r.row_id: r for r in rows},
        complete=complete,
        scanned=frozenset(scanned),
    )


def pr_row(number):
    return row(f"pr:{number}", cls="open_pr")


def test_late_source_seeds_silently():
    state = seeded(row("orca:d1"), sources={"workers": at(0)})

    result = detect(
        src_obs(300, row("orca:d1"), pr_row(1), pr_row(2), scanned=WITH_PR),
        state,
        at(300),
    )

    assert result.changes == ()
    assert {"pr:1", "pr:2"} <= set(result.baseline) & set(result.snapshot)
    assert result.sources == {"workers": at(0), "pr": at(300)}
    # once the marker is set, a pull request that opens later is announced
    later = detect(
        src_obs(600, row("orca:d1"), pr_row(1), pr_row(2), pr_row(3), scanned=WITH_PR),
        result.state(),
        at(600),
    )
    assert kinds(later) == [("pr_new", "pr:3")]


def test_source_failure_does_not_block_seed():
    # the pull-request source failed: only the workers source is scanned complete
    first = detect(
        src_obs(300, row("orca:d1"), scanned=WORKERS_ONLY), DetectorState(), at(300)
    )

    assert first.seeded is True and first.changes == ()
    assert first.sources == {"workers": at(300)}  # no marker for the failed source
    # the source reads complete on a later tick: its rows join silently, not as new rows
    second = detect(
        src_obs(600, row("orca:d1"), pr_row(7), scanned=WITH_PR),
        first.state(),
        at(600),
    )
    assert second.changes == () and "pr:7" in second.baseline
    assert second.sources == {"workers": at(300), "pr": at(600)}


def test_a_source_scanned_complete_at_the_seed_gets_its_marker_at_the_seed():
    first = detect(
        src_obs(300, row("orca:d1"), pr_row(1), scanned=WITH_PR),
        DetectorState(),
        at(300),
    )
    assert first.sources == {"workers": at(300), "pr": at(300)}

    second = detect(
        src_obs(600, row("orca:d1"), pr_row(1), pr_row(2), scanned=WITH_PR),
        first.state(),
        at(600),
    )

    assert kinds(second) == [("pr_new", "pr:2")]


def test_a_partial_read_of_a_source_never_makes_its_rows_gone():
    state = seeded(row("orca:d1"), pr_row(1), sources={"workers": at(0), "pr": at(0)})
    partial = [
        src_obs(300 + 300 * n, row("orca:d1"), scanned=WORKERS_ONLY) for n in range(4)
    ]  # the pr source fails every time, the workers scan is complete

    result = run(state, *partial)

    assert result.changes == () and "gone:pr:1" not in result.candidates
    assert "pr:1" in result.snapshot
    assert result.sources["pr"] == at(0)  # a failed read never moves or sets the marker
    # the control: the same row missing from a complete read of its source is dropped without a change
    # (a pull request that leaves the open list is add-only, owner ruling of 2026-12-22)
    complete = run(
        state,
        src_obs(300, row("orca:d1"), scanned=WITH_PR),
        src_obs(600, row("orca:d1"), scanned=WITH_PR),
    )
    assert complete.changes == () and "pr:1" not in complete.snapshot
    assert "gone:pr:1" not in complete.candidates


def test_a_worker_row_needs_the_workers_scan_complete_to_be_gone_even_if_pr_is_complete():
    state = seeded(row("orca:d1"), sources={"workers": at(0)})

    result = run(
        state,
        src_obs(300, scanned={"pr"}, complete=False),
        src_obs(600, scanned={"pr"}, complete=False),
    )

    assert result.changes == ()


OLD_STATES = {
    "baseline of workers": lambda: seeded(row("orca:d1")),
    "empty old baseline": lambda: DetectorState(seeded=True),
    "stored baseline holds only workers": lambda: seeded(
        row("orca:d1"), row("transcript:s1")
    ),
}


@pytest.mark.parametrize("name", list(OLD_STATES))
def test_new_row_in_first_tick_after_upgrade_is_announced(name):
    old = OLD_STATES[name]()  # an old file: seeded, with no ``sources`` marker at all
    assert old.sources == {}

    result = detect(
        src_obs(
            300, row("orca:d1"), row("orca:new", cls="finished"), scanned=WORKERS_ONLY
        ),
        old,
        at(300),
    )

    assert ("new_row", "orca:new") in kinds(result)
    assert result.sources == {"workers": at(300)}


def test_the_pr_and_inbox_sources_of_an_old_file_still_join_silently():
    old = DetectorState(seeded=True)

    result = detect(
        src_obs(
            300,
            pr_row(1),
            row("inbox:m1", cls="message"),
            scanned={"workers", "pr", "inbox"},
        ),
        old,
        at(300),
    )

    assert result.changes == ()
    assert set(result.sources) == {"workers", "pr", "inbox"}


def test_an_unusable_tick_keeps_every_source_marker():
    state = seeded(row("orca:d1"), pr_row(1), sources={"workers": at(0), "pr": at(0)})

    unusable = detect(Unusable(INPUT_UNUSABLE, "rows"), state, at(300))

    assert unusable.sources == state.sources
    # so a pull request that opens on the next readable tick is announced, not joined silently
    after = detect(
        src_obs(600, row("orca:d1"), pr_row(1), pr_row(2), scanned=WITH_PR),
        unusable.state(),
        at(600),
    )
    assert kinds(after) == [("pr_new", "pr:2")]


def test_an_incomplete_seed_attempt_keeps_the_markers_it_was_given():
    state = DetectorState(sources={"pr": at(0)})

    result = detect(
        src_obs(300, row("orca:d1"), scanned=frozenset(), complete=False),
        state,
        at(300),
    )

    assert result.seeded is False and result.sources == {"pr": at(0)}


# --- the grace hold for new "could not determine" rows (issue 1347, stage 2, Task 5) ---------------------
# A worker row first seen as "could not determine" is held for GRACE_S before it wakes the coordinator; a
# row first seen in a wake-now class is announced at once; any other class joins silently. The hold lives
# in the baseline record (``held_at``), written to the baseline and to the snapshot.

UNKNOWN = "could not determine"
WAKE_NOW = ("waiting on a person", "finished", "stalled (proved)", "live but silent")


def unknown(row_id="orca:u"):
    return row(row_id, cls=UNKNOWN)


class Send:
    """A sender that records the payload of every send and answers from a script (accepted when used up)."""

    def __init__(self, *results):
        self.results = list(results)
        self.calls: list[dict] = []

    def __call__(self, subject, body, payload):
        self.calls.append(copy.deepcopy(payload))
        return self.results.pop(0) if self.results else pending.ACCEPTED


def tick_at(folder, root, observation, send):
    return pending.tick(
        folder, root, observation, send=send, now=observation.observed_at
    )


def stored(folder) -> watch_state.WatchState:
    loaded = watch_state.load(folder)
    assert loaded.status == "ok"
    return loaded.state


def seed_files(folder, root, *rows, seconds=-10):
    quiet = Send()
    pending.tick(folder, root, obs(seconds, *rows), send=quiet, now=at(seconds))
    assert quiet.calls == []


@pytest.fixture
def folder(tmp_path):
    path = tmp_path / "state"
    path.mkdir()
    return path


@pytest.fixture
def root(tmp_path):
    return tmp_path / "root"


@pytest.mark.parametrize("cls", WAKE_NOW)
def test_startup_actionable_transitions(cls):
    assert cls in changes.WAKE_NOW_CLASSES
    result = detect(obs(300, row("orca:n", cls=cls)), seeded(), at(300))

    assert kinds(result) == [("new_row", "orca:n")]
    assert "held_at" not in result.snapshot["orca:n"]
    assert "orca:n" not in result.baseline  # only an accepted send moves the baseline


def test_the_wake_now_names_are_exact_class_names_of_the_sweep():
    from superclaude.cli.sweep.models import CLASSES

    assert changes.WAKE_NOW_CLASSES == WAKE_NOW
    assert set(changes.WAKE_NOW_CLASSES) <= set(CLASSES)
    assert changes.GRACE_S == 600


def test_unknown_599_600_and_restart(tmp_path):
    first = detect(obs(100, row("orca:d1"), unknown()), seeded(row("orca:d1")), at(100))
    assert first.changes == ()
    for record in (first.baseline["orca:u"], first.snapshot["orca:u"]):
        assert record["held_at"] == at(100)  # written to both maps

    watch_state.save(tmp_path, watch_state.WatchState().with_detector(first.state()))
    reloaded = watch_state.load(tmp_path).state.detector()

    for carried in (
        first.state(),
        reloaded,
    ):  # the same result across a save and a load
        early = detect(obs(100 + 599, row("orca:d1"), unknown()), carried, at(699))
        assert early.changes == () and early.baseline["orca:u"]["held_at"] == at(100)
        due = detect(obs(100 + 600, row("orca:d1"), unknown()), carried, at(700))
        assert kinds(due) == [("new_row", "orca:u")]
        assert "held_at" not in due.snapshot["orca:u"]  # the hold is cleared


def test_a_partial_worker_scan_that_misses_a_held_row_keeps_its_hold():
    first = detect(obs(100, row("orca:d1"), unknown()), seeded(row("orca:d1")), at(100))
    assert first.baseline["orca:u"]["held_at"] == at(100)

    # the workers source is not scanned complete, so the missing held row keeps its hold
    partial = detect(
        src_obs(400, row("orca:d1"), scanned=frozenset()), first.state(), at(400)
    )
    assert partial.changes == () and partial.baseline["orca:u"]["held_at"] == at(100)

    # the grace period does not restart: the row announces at held_at + 600
    due = detect(obs(700, row("orca:d1"), unknown()), partial.state(), at(700))
    assert kinds(due) == [("new_row", "orca:u")]


def test_held_at_and_joined_at_are_not_watched_fields():
    from superclaude.cli.coord_watch.observation import FINGERPRINT_FIELDS

    assert "held_at" not in FINGERPRINT_FIELDS
    assert "joined_at" not in FINGERPRINT_FIELDS


def test_working_then_idle_silent():
    result = detect(
        obs(300, row("orca:w"), row("orca:i", cls="idle"), row("orca:f", cls="fenced")),
        seeded(),
        at(300),
    )

    assert result.changes == () and result.candidates == {}
    for row_id in (
        "orca:w",
        "orca:i",
        "orca:f",
    ):  # they join the baseline: no hold, no wake
        for record in (result.baseline[row_id], result.snapshot[row_id]):
            assert "held_at" not in record
    same = (row("orca:w"), row("orca:i", cls="idle"), row("orca:f", cls="fenced"))
    later = run(result.state(), obs(400, *same), obs(1000, *same))
    assert later.changes == ()


def test_a_person_session_row_joins_silently_too():
    result = detect(
        obs(300, row("orca:p", cls="person session (active)")), seeded(), at(300)
    )

    assert result.changes == () and "held_at" not in result.baseline["orca:p"]


def test_held_row_entering_terminal_ask_stays_frozen():
    start = detect(obs(100, unknown()), seeded(), at(100))
    frozen_record = dict(start.baseline["orca:u"])

    def ask():
        return row("orca:u", cls="waiting on a person", kind="a", rule="terminal_ask")

    # an ask that outlasts the grace period: nothing is announced and the record is unchanged
    inside = start
    for seconds in (200, 500, 900):  # every tick of the ask is quiet, not only the last
        inside = detect(obs(seconds, ask()), inside.state(), at(seconds))
        assert inside.changes == () and inside.candidates == {}
        assert inside.baseline["orca:u"] == frozen_record
        assert inside.snapshot["orca:u"] == frozen_record
    # it leaves the ask as "could not determine": the original held_at applies, 900 s are over
    out = detect(obs(1000, unknown()), inside.state(), at(1000))
    assert kinds(out) == [("new_row", "orca:u")]

    # a short ask: the row is still held after it and announces at held_at + 600, not later
    short = run(start.state(), obs(200, ask()), obs(300, ask()))
    back = run(short.state(), obs(400, unknown()), obs(699, unknown()))
    assert back.changes == () and back.baseline["orca:u"]["held_at"] == at(100)
    due = detect(obs(700, unknown()), back.state(), at(700))
    assert kinds(due) == [("new_row", "orca:u")]


def test_grace_vanish_and_quiet_seed():
    start = detect(obs(100, unknown()), seeded(), at(100))
    assert "orca:u" in start.baseline

    gone = run(start.state(), obs(200), obs(500), obs(2000))  # complete scans, no row
    assert gone.changes == () and gone.candidates == {}
    assert "orca:u" not in gone.baseline and "orca:u" not in gone.snapshot

    # a row seeded as "could not determine" is no hold: the seed is silent and so are the next ticks
    first = detect(obs(0, unknown()), DetectorState(), at(0))
    assert first.changes == () and "held_at" not in first.baseline["orca:u"]
    assert run(first.state(), obs(700, unknown()), obs(1400, unknown())).changes == ()


def test_a_held_row_that_moves_to_another_class_is_promoted_silently():
    start = detect(obs(100, unknown()), seeded(), at(100))

    quiet = detect(obs(200, row("orca:u", cls="working")), start.state(), at(200))
    assert quiet.changes == () and "held_at" not in quiet.baseline["orca:u"]
    assert quiet.baseline["orca:u"]["class"] == "working"
    assert quiet.baseline["orca:u"]["first_seen_at"] == at(100)

    now = detect(obs(200, row("orca:u", cls="finished")), start.state(), at(200))
    assert kinds(now) == [
        ("new_row", "orca:u")
    ]  # a wake-now class announces and clears
    assert "held_at" not in now.snapshot["orca:u"]


def test_the_new_kinds_are_in_kind_order_as_urgent_kinds():
    for kind in ("pr_new", "inbox_new"):
        assert kind in changes.KIND_ORDER
        assert changes.KIND_ORDER.index(kind) > changes.KIND_ORDER.index("new_row")
    assert (
        "pr_gone" not in changes.KIND_ORDER
    )  # moved to issue 1593 (owner ruling 2026-12-22)
    out = changes._sorted(
        [
            {"kind": "inbox_new", "row_id": "inbox:m"},
            {"kind": "pr_new", "row_id": "pr:1"},
        ]
    )
    assert [c["kind"] for c in out] == ["pr_new", "inbox_new"]


def test_pr_and_inbox_rows_skip_the_class_rule():
    marks = {"workers": at(0), "pr": at(0), "inbox": at(0)}
    everything = {"workers", "pr", "inbox"}

    result = detect(
        src_obs(
            300,
            row("orca:d1"),
            row("pr:7"),  # the default fixture class, "working"
            row("pr:8", cls=UNKNOWN),
            row("inbox:m1"),
            scanned=everything,
        ),
        seeded(row("orca:d1"), sources=marks),
        at(300),
    )

    assert kinds(result) == [
        ("pr_new", "pr:7"),
        ("pr_new", "pr:8"),
        ("inbox_new", "inbox:m1"),
    ]
    for row_id in ("pr:7", "pr:8", "inbox:m1"):
        assert "held_at" not in result.snapshot[row_id]
        assert row_id not in result.baseline
    # a source that has not joined yet is still admitted silently (Task 4), with its join stamp
    late = detect(
        src_obs(300, row("orca:d1"), row("pr:7"), scanned={"workers", "pr"}),
        seeded(row("orca:d1"), sources={"workers": at(0)}),
        at(300),
    )
    assert late.changes == ()
    assert late.baseline["pr:7"]["joined_at"] == at(300)
    assert late.snapshot["pr:7"]["joined_at"] == at(300)


def test_held_record_survives_an_accepted_wake(folder, root):
    seed_files(folder, root, row("orca:a"))
    send = Send()

    tick_at(folder, root, obs(0, row("orca:a"), unknown("orca:h")), send)  # held at t=0
    assert send.calls == [] and stored(folder).baseline["orca:h"]["held_at"] == at(0)
    rows = (row("orca:a"), unknown("orca:h"), row("orca:n", cls="finished"))
    tick_at(folder, root, obs(300, *rows), send)  # another row's wake is accepted
    assert [c["row_id"] for c in send.calls[0]["changes"]] == ["orca:n"]
    assert stored(folder).baseline["orca:h"]["held_at"] == at(0)

    tick_at(folder, root, obs(599, *rows), send)
    assert len(send.calls) == 1
    tick_at(folder, root, obs(600, *rows), send)
    changed = [(c["kind"], c["row_id"]) for c in send.calls[1]["changes"]]
    assert changed == [("new_row", "orca:h")]


def test_hold_written_in_the_same_tick_as_an_accepted_wake(folder, root):
    seed_files(folder, root, row("orca:a"))
    send = Send()
    both = (row("orca:a"), unknown("orca:h"), row("orca:n", cls="finished"))

    tick_at(
        folder, root, obs(300, *both), send
    )  # the hold starts in the tick of an accepted wake

    assert [c["row_id"] for c in send.calls[0]["changes"]] == ["orca:n"]
    assert stored(folder).baseline["orca:h"]["held_at"] == at(300)
    tick_at(folder, root, obs(899, *both), send)
    assert len(send.calls) == 1
    tick_at(folder, root, obs(900, *both), send)
    assert [c["row_id"] for c in send.calls[1]["changes"]] == ["orca:h"]


def test_hold_written_while_a_send_slot_retries(folder, root):
    seed_files(folder, root, row("orca:a"))
    send = Send(pending.REFUSED, pending.REFUSED)
    n = row("orca:n", cls="finished")
    rows = (row("orca:a"), n, unknown("orca:h"))

    tick_at(folder, root, obs(100, row("orca:a"), n), send)  # refused: the slot stays
    tick_at(folder, root, obs(200, *rows), send)  # the hold starts; refused again

    kept = stored(folder)
    assert kept.pending is not None
    assert kept.baseline["orca:h"]["held_at"] == at(200)  # kept while the resend fails

    tick_at(folder, root, obs(300, *rows), send)  # the resend is accepted
    assert stored(folder).pending is None
    assert stored(folder).baseline["orca:h"]["held_at"] == at(200)
    tick_at(folder, root, obs(799, *rows), send)
    assert len(send.calls) == 3
    tick_at(folder, root, obs(800, *rows), send)
    assert [c["row_id"] for c in send.calls[3]["changes"]] == ["orca:h"]


def test_accepted_resend_keeps_held_and_late_join_records(folder, root):
    seed_files(folder, root, row("orca:a"))
    send = Send(pending.REFUSED)
    n = row("orca:n", cls="finished")
    tick_at(
        folder, root, obs(100, row("orca:a"), n), send
    )  # an older wake waits in the slot
    assert stored(folder).pending is not None

    def scan(seconds):
        rows = (row("orca:a"), n, unknown("orca:h"), row("pr:1", cls="open_pr"))
        return src_obs(seconds, *rows, scanned={"workers", "pr"})

    tick_at(
        folder, root, scan(200), send
    )  # the resend is accepted; this tick's own changes wait

    after = stored(folder)  # saved and reloaded from disk
    assert after.pending is None
    assert after.baseline["orca:h"]["held_at"] == at(200)  # the original timer survives
    assert after.baseline["pr:1"]["joined_at"] == at(
        200
    )  # and so does the silent admission
    assert after.sources["pr"] == at(200)

    for seconds in (300, 799):
        tick_at(folder, root, scan(seconds), send)
    assert (
        len(send.calls) == 2
    )  # no pr_new for the late-join row, no early wake for the held one
    tick_at(folder, root, scan(800), send)
    changed = [(c["kind"], c["row_id"]) for c in send.calls[2]["changes"]]
    assert changed == [("new_row", "orca:h")]


def test_accepted_resend_does_not_resurrect_a_delivered_row_gone(folder, root):
    gone_kind, row_id = "row_gone", "orca:x"
    seed_files(folder, root, row("orca:a"))
    base = stored(folder)
    joined = {
        **fold(None, row(row_id), at(0)),
        "entered_in_ask": False,
        "joined_at": at(0),
    }
    older = pending.build_event(
        base,
        [{"kind": gone_kind, "row_id": row_id, "from": {}, "to": None}],
        dict(base.baseline),  # the snapshot of the wake lacks the removed row
        observed_at=at(0),
        complete=True,
        now=at(0),
    )
    watch_state.save(
        folder, replace(base, baseline={**base.baseline, row_id: joined}, pending=older)
    )
    send = Send()

    tick_at(folder, root, obs(300, row("orca:a")), send)

    after = stored(folder)
    assert send.calls[0]["changes"][0]["kind"] == gone_kind  # the older wake went first
    assert after.pending is None and row_id not in after.baseline
    assert "orca:a" in after.baseline


def _resend_after_the_hold_was_cleared(folder, root, last_scan=None):
    """G1 (issue 1618): a row is held, a wake is refused, the row works again (the tick clears its
    hold) and the older wake is resent and accepted; ``last_scan`` adds a later tick at that second
    where the row is unknown again."""
    seed_files(folder, root, row("orca:a"))
    send = Send(pending.REFUSED)
    a, n = row("orca:a"), row("orca:n", cls="finished")
    tick_at(folder, root, obs(0, a, unknown("orca:h")), send)  # held at second 0
    assert send.calls == []
    tick_at(
        folder, root, obs(100, a, unknown("orca:h"), n), send
    )  # refused: the slot waits
    assert stored(folder).pending is not None
    tick_at(
        folder, root, obs(700, a, row("orca:h"), n), send
    )  # works again; resend accepted
    assert stored(folder).pending is None
    if last_scan is not None:
        tick_at(folder, root, obs(last_scan, a, unknown("orca:h"), n), send)
    return send


def test_an_accepted_resend_does_not_bring_back_a_hold_the_tick_cleared(folder, root):
    _resend_after_the_hold_was_cleared(folder, root)

    record = stored(folder).baseline["orca:h"]

    assert "held_at" not in record
    assert record["class"] == "working"


def test_no_unneeded_new_row_wake_after_the_hold_was_cleared(folder, root):
    send = _resend_after_the_hold_was_cleared(folder, root, last_scan=800)

    kinds = [(c["kind"], c["row_id"]) for call in send.calls for c in call["changes"]]

    assert len(send.calls) == 2  # the refused wake and its resend: nothing more
    assert ("new_row", "orca:h") not in kinds


def test_the_carry_over_keeps_the_snapshot_record_when_it_carries_no_marker():
    slot = {
        "snapshot": {"orca:h": {"class": "working", "note": "announced"}},
        "changes": [],
    }
    live = {"orca:h": {"class": UNKNOWN, "held_at": at(5)}}
    s = watch_state.WatchState(baseline=live)

    # the snapshot's record is not a hold or a join, so the live record never replaces it
    assert pending._accept(s, slot, carry=True).baseline == slot["snapshot"]


def test_the_carry_over_takes_only_hold_and_join_records():
    slot = {"snapshot": {"orca:a": {"class": "working"}}, "changes": []}
    live = {
        "orca:a": {"class": "working"},
        "orca:h": {"class": UNKNOWN, "held_at": at(5)},
        "orca:j": {"class": "working", "joined_at": at(5)},
        "orca:plain": {"class": "working"},  # no marker: never carried over
    }
    s = watch_state.WatchState(baseline=live)

    assert set(pending._accept(s, slot, carry=True).baseline) == {
        "orca:a",
        "orca:h",
        "orca:j",
    }
    assert set(pending._accept(s, slot).baseline) == {
        "orca:a"
    }  # a plain accept carries nothing


# --- the open pull request source (issue 1347, stage 2, Task 11) ---------------------------------


def pr_payload(root, seconds, numbers, *, failing=False):
    """A sweep payload of the shape ``observe`` reads: the pull-request rows and the gh source."""
    return {
        "schema_version": 1,
        "observed_at": at(seconds),
        "window": "6h",
        "scope": {"root": str(root), "runs": []},
        "rows": [
            {
                "row_id": f"pr:{n}",
                "class": "open pull request",
                "waiting_kind": None,
                "rule": "open_pull_request",
                "policy": None,
                "person_started": None,
                "notes": [],
            }
            for n in numbers
        ],
        "sources": [
            {
                "name": "gh pr list",
                "coverage": "unscanned" if failing else "read",
                "age_seconds": None,
                "unscanned": "gh exited 1: HTTP 502" if failing else None,
            }
        ],
    }


def seen(tmp_path, seconds, numbers, **kw):
    result = observe(pr_payload(tmp_path, seconds, numbers, **kw), tmp_path)
    assert isinstance(result, Observation)
    return result


def test_a_new_pull_request_is_pr_new_with_the_default_fixture_class():
    marks = {"workers": at(0), "pr": at(0)}

    result = detect(
        src_obs(300, row("orca:d1"), row("pr:7"), scanned=WITH_PR),
        seeded(row("orca:d1"), sources=marks),
        at(300),
    )

    assert kinds(result) == [("pr_new", "pr:7")]  # "working" is not a wake-now class


def test_a_pull_request_that_leaves_the_open_list_is_dropped_without_a_change():
    # owner ruling of 2026-12-22: the merged pull request check moved to issue 1593, so a row of the
    # pull-request source that leaves a complete read is add-only: no change, no candidate, no hold
    state = seeded(row("orca:d1"), pr_row(1), sources={"workers": at(0), "pr": at(0)})
    first = detect(src_obs(300, row("orca:d1"), scanned=WITH_PR), state, at(300))
    assert first.changes == () and "gone:pr:1" not in first.candidates
    assert "pr:1" not in first.snapshot and "pr:1" not in first.baseline

    second = detect(
        src_obs(600, row("orca:d1"), scanned=WITH_PR), first.state(), at(600)
    )

    assert second.changes == () and "pr:1" not in second.snapshot


def test_a_worker_row_that_is_gone_is_still_row_gone():
    state = seeded(row("orca:d1"), row("orca:d2"), sources={"workers": at(0)})
    first = detect(src_obs(300, row("orca:d1"), scanned=WORKERS_ONLY), state, at(300))

    second = detect(
        src_obs(600, row("orca:d1"), scanned=WORKERS_ONLY), first.state(), at(600)
    )

    assert kinds(second) == [("row_gone", "orca:d2")]


def test_a_failed_pull_request_source_never_removes_its_rows(tmp_path):
    state = detect(seen(tmp_path, 0, [1, 2]), DetectorState(), at(0)).state()
    assert set(state.baseline) == {"pr:1", "pr:2"}

    for seconds in (300, 600, 900, 1200):
        failed = seen(tmp_path, seconds, [], failing=True)
        assert "pr" not in failed.scanned_sources
        result = detect(failed, state, at(seconds))
        assert result.changes == () and result.candidates == {}
        state = result.state()
    assert set(state.baseline) == {"pr:1", "pr:2"}  # kept, never removed


def test_a_first_seed_is_not_blocked_by_a_failing_pull_request_source(tmp_path):
    failed = seen(tmp_path, 0, [], failing=True)

    first = detect(failed, DetectorState(), at(0))

    assert failed.complete is True and first.seeded is True and first.changes == ()
    assert first.sources == {"workers": at(0)}  # no marker for the failed source
    # the source reads complete later: its rows join silently, then a new one is announced
    joined = detect(seen(tmp_path, 300, [1]), first.state(), at(300))
    assert joined.changes == () and joined.sources["pr"] == at(300)
    later = detect(seen(tmp_path, 600, [1, 2]), joined.state(), at(600))
    assert kinds(later) == [("pr_new", "pr:2")]


# --- the coordinator inbox source (issue 1347, stage 2, Task 12) ---------------------------------
# The inbox is only ever peeked, so a message that leaves it was read by the coordinator: its row is
# add-only. A message leaving is never a change, and a failed read of the source never makes it leave.

WITH_INBOX = frozenset({"workers", "inbox"})
INBOX_MARKS = {"workers": at(0), "inbox": at(0)}


def inbox_row(ident):
    return row(f"inbox:{ident}", cls="inbox message", rule="inbox_message")


def inbox_payload(root, seconds, ids, *, failing=False):
    """A sweep payload of the shape ``observe`` reads: the inbox rows and the inbox source."""
    return {
        "schema_version": 1,
        "observed_at": at(seconds),
        "window": "6h",
        "scope": {"root": str(root), "runs": []},
        "rows": [
            {
                "row_id": f"inbox:{i}",
                "class": "inbox message",
                "waiting_kind": None,
                "rule": "inbox_message",
                "policy": None,
                "person_started": None,
                "notes": [],
            }
            for i in ids
        ],
        "sources": [
            {
                "name": INBOX_SOURCE,
                "coverage": "unscanned" if failing else "read",
                "age_seconds": None,
                "unscanned": "coordinator Run is missing" if failing else None,
            }
        ],
    }


def seen_inbox(tmp_path, seconds, ids, **kw):
    result = observe(inbox_payload(tmp_path, seconds, ids, **kw), tmp_path)
    assert isinstance(result, Observation)
    return result


def test_a_new_inbox_message_is_inbox_new_and_a_known_one_is_not_announced_again():
    state = seeded(row("orca:d1"), inbox_row("m1"), sources=INBOX_MARKS)
    both = (row("orca:d1"), inbox_row("m1"), inbox_row("m2"))

    first = detect(src_obs(300, *both, scanned=WITH_INBOX), state, at(300))
    assert kinds(first) == [("inbox_new", "inbox:m2")]

    delivered = replace(first.state(), baseline=first.snapshot)  # the wake was accepted
    again = detect(src_obs(600, *both, scanned=WITH_INBOX), delivered, at(600))
    assert again.changes == ()


def test_an_acknowledged_inbox_message_is_never_a_change():
    state = seeded(
        row("orca:d1"), inbox_row("m1"), inbox_row("m2"), sources=INBOX_MARKS
    )

    for seconds in (300, 600, 900, 1200):  # the coordinator read m1; m2 is still unread
        result = detect(
            src_obs(seconds, row("orca:d1"), inbox_row("m2"), scanned=WITH_INBOX),
            state,
            at(seconds),
        )
        assert result.changes == () and result.candidates == {}, seconds
        state = result.state()
    assert "inbox:m1" not in state.baseline and "inbox:m2" in state.baseline


def test_an_acknowledged_inbox_message_leaves_no_trace_in_the_snapshot():
    state = seeded(row("orca:d1"), inbox_row("m1"), sources=INBOX_MARKS)

    result = detect(src_obs(300, row("orca:d1"), scanned=WITH_INBOX), state, at(300))

    assert result.changes == ()
    assert "inbox:m1" not in result.baseline and "inbox:m1" not in result.snapshot


def test_a_failed_inbox_read_keeps_the_rows_and_never_announces_them_again():
    state = seeded(row("orca:d1"), inbox_row("m1"), sources=INBOX_MARKS)

    for seconds in (
        300,
        600,
        900,
    ):  # the source fails: only the workers source is scanned
        result = detect(
            src_obs(seconds, row("orca:d1"), scanned=WORKERS_ONLY), state, at(seconds)
        )
        assert result.changes == () and result.candidates == {}
        state = result.state()
    assert "inbox:m1" in state.baseline  # kept: the read said nothing about the message

    back = detect(
        src_obs(1200, row("orca:d1"), inbox_row("m1"), scanned=WITH_INBOX),
        state,
        at(1200),
    )
    assert back.changes == ()  # still unread, and not announced as new a second time


def test_a_first_seed_is_not_blocked_by_a_failing_inbox_source(tmp_path):
    failed = seen_inbox(tmp_path, 0, [], failing=True)

    first = detect(failed, DetectorState(), at(0))

    assert failed.complete is True and first.seeded is True and first.changes == ()
    assert "inbox" not in failed.scanned_sources
    assert first.sources == {"workers": at(0)}  # no marker for the failed source
    # the source reads complete later: the messages already waiting join silently, a later one is announced
    joined = detect(seen_inbox(tmp_path, 300, ["m1"]), first.state(), at(300))
    assert joined.changes == () and joined.sources["inbox"] == at(300)
    later = detect(seen_inbox(tmp_path, 600, ["m1", "m2"]), joined.state(), at(600))
    assert kinds(later) == [("inbox_new", "inbox:m2")]


def test_a_complete_inbox_source_is_scanned_and_a_failed_one_is_not(tmp_path):
    assert "inbox" in seen_inbox(tmp_path, 0, ["m1"]).scanned_sources
    assert "inbox" not in seen_inbox(tmp_path, 0, [], failing=True).scanned_sources


# --- silence and a session's own work (issue 1599) -----------------------------------------------

SILENT = "live but silent"


def silent(row_id="orca:d1"):
    return row(row_id, cls=SILENT, rule="silent", progress="quiet")


def resting(row_id, **kw):
    return row(row_id, cls="could not determine", rule="fallback", **kw)


def feed(state, *rows):
    """One observation per row, ``HYSTERESIS_S`` apart; every change any of them sent."""
    sent = []
    for n, current in enumerate(rows, start=1):
        result = detect(obs(n * HYSTERESIS_S, current), state, at(0))
        sent += result.changes
        state = result.state()
    return sent, state


def test_a_worker_first_seen_silent_wakes_at_once():
    state = seeded(row("orca:d1"))

    result = detect(obs(300, row("orca:d1"), silent("orca:d2")), state, at(300))

    assert kinds(result) == [("new_row", "orca:d2")]


def test_a_working_row_that_becomes_silent_wakes_after_confirmation():
    state = seeded(row("orca:d1"))

    first = detect(obs(300, silent()), state, at(300))
    woke = detect(obs(300 + HYSTERESIS_S, silent()), first.state(), at(0))

    assert first.quiet
    assert kinds(woke) == [("class_changed", "orca:d1")]


def test_a_silent_row_that_replies_again_is_recorded_without_a_wake():
    working = row("orca:d1")

    sent, state = feed(seeded(silent()), working, working)

    assert not sent
    assert state.baseline["orca:d1"]["class"] == "working"


@pytest.mark.parametrize(
    ("row_id", "settled"),
    [("transcript:s1", False), ("orca:d1", True)],
    ids=["transcript", "already-settled"],
)
def test_a_session_resting_and_resuming_its_work_sends_nothing(row_id, settled):
    working = row(row_id, settled=settled)
    rest = resting(row_id, settled=settled)

    sent, state = feed(seeded(working), rest, rest, working, working)

    assert not sent and not state.candidates
    assert state.baseline[row_id]["class"] == "working"


@pytest.mark.parametrize("settled", [True, False], ids=["ends", "keeps-running"])
def test_a_running_worker_that_stops_with_no_readable_result_wakes(settled):
    rest = resting("orca:d1", settled=settled)

    sent, _ = feed(seeded(row("orca:d1")), rest, rest)

    assert [c["kind"] for c in sent] == ["class_changed"]


@pytest.mark.parametrize(
    ("before", "after"),
    [
        ({}, {"result": "succeeded"}),
        ({}, {"policy": "frozen"}),
        # a row that only enters the decision set is muted by design, so the kind is moved out of it
        ({"waiting_kind": "b"}, {}),
        ({}, {"person_started": True}),
    ],
    ids=["result", "policy", "waiting-kind", "person-started"],
)
def test_a_change_that_also_moves_another_field_wakes(before, after):
    working = replace(row("transcript:s1"), **before)
    rest = replace(resting("transcript:s1"), **after)

    sent, _ = feed(seeded(working), rest, rest)

    assert [c["kind"] for c in sent] == ["class_changed"]


def test_an_old_state_file_reads_its_rows_as_not_settled_and_then_keeps_the_flag():
    record = fold(None, row("orca:d1"), at(0))
    del record["settled"]  # a state file written before this change
    state = DetectorState(
        baseline={"orca:d1": {**record, "entered_in_ask": False}}, seeded=True
    )
    working = row("orca:d1", settled=True)

    sent, state = feed(state, working)
    assert not sent and not state.candidates
    assert state.baseline["orca:d1"]["settled"] is True

    rest = resting("orca:d1", settled=True)
    sent, _ = feed(state, rest, rest)
    assert not sent


def test_a_removed_worktree_sends_nothing_for_the_progress_it_moves():
    done = row("orca:d1", cls="finished", rule="finished", settled=True)
    gone = replace(silent(), settled=True, cleaned=True)

    sent, state = feed(seeded(done), gone, gone)

    assert not sent and not state.candidates


@pytest.mark.parametrize(
    ("lifecycle", "settled"), [("settled", True), ("running", False)]
)
def test_observe_reads_the_settled_flag_from_the_lifecycle(
    tmp_path, lifecycle, settled
):
    payload = {
        "schema_version": 1,
        "observed_at": at(0),
        "window": "6h",
        "scope": {"root": str(tmp_path), "runs": [RUN]},
        "sources": [],
        "rows": [
            {
                "row_id": "orca:d1",
                "class": "working",
                "waiting_kind": None,
                "rule": "working",
                "policy": None,
                "person_started": False,
                "notes": [],
                "detail": {"dimensions": {"lifecycle": lifecycle, "result": None}},
            }
        ],
    }

    assert observe(payload, tmp_path).rows["orca:d1"].settled is settled


# --- the request-loop mark of the sweep (issue 1264) --------------------------------------------


def test_a_row_that_becomes_hung_sends_one_wake_and_then_nothing_while_it_stays_hung():
    state = seeded(row("orca:d1"))
    hung = row("orca:d1", retry="hung")

    first = detect(obs(300, hung), state, at(300))
    assert first.quiet  # the first observation only creates a candidate

    woke = detect(obs(300 + HYSTERESIS_S, hung), first.state(), at(300 + HYSTERESIS_S))
    assert kinds(woke) == [("class_changed", "orca:d1")]
    assert (woke.changes[0]["from"], woke.changes[0]["to"]) == (
        {"retry": "none"},
        {"retry": "hung"},
    )

    state = adopted(woke)
    for n in (2, 3, 10):
        later = detect(
            obs(300 + n * HYSTERESIS_S, hung), state, at(300 + n * HYSTERESIS_S)
        )
        assert not later.changes and not later.candidates
        state = later.state()


def test_a_mark_that_clears_before_the_second_scan_wakes_nobody():
    state = seeded(row("orca:d1"))

    first = detect(obs(300, row("orca:d1", retry="hung")), state, at(300))
    second = detect(
        obs(300 + HYSTERESIS_S, row("orca:d1")), first.state(), at(300 + HYSTERESIS_S)
    )

    assert not second.changes and not second.candidates


def _sweep_scan(minute: int, second: int, hung: bool, worker: bool):
    """One real scan of one session: a worker row (D1), or a session with no Orca row (P)."""
    now = clock(12, minute, second)
    ctx = make_ctx(now)
    name = "S" if worker else "P"
    log = tail(
        name, now - timedelta(seconds=30), first=clock(10, 5), reply=clock(11, 40)
    )
    if hung:
        loop = RequestRun(
            f"{name}.jsonl",
            clock(12, 5) - timedelta(seconds=1000),
            now - timedelta(seconds=30),
            4,
        )
        log = replace(log, request_run=loop)
    d1 = pane_row("D1", clock(10), None, "dispatched", outcome="in_progress")
    inp = sweep_input(
        now,
        orca_rows=[d1] if worker else [],
        transcripts=[log],
        tab_map=(entry("S"),) if worker else (),
    )
    result = classify_all(inp, ctx)
    scan = observe(sweep_report.to_json(result, ctx, ""), ctx.root)
    assert isinstance(scan, Observation)
    return result, ctx, scan


def _three_scans(worker: bool):
    """Unmarked, then hung in two scans ``HYSTERESIS_S`` apart; the detection of the last one."""
    _, _, before = _sweep_scan(0, 0, False, worker)
    result, ctx, one = _sweep_scan(5, 0, True, worker)
    late = 300 + HYSTERESIS_S
    _, _, two = _sweep_scan(late // 60, late % 60, True, worker)
    first = detect(one, seeded(*before.rows.values()), one.observed_at)
    assert not first.changes
    return result, ctx, one, detect(two, first.state(), two.observed_at)


def test_a_worker_row_of_a_real_scan_that_becomes_hung_wakes_once_and_a_person_started_row_does_not(
    path_b,  # noqa: F811
):
    result, ctx, one, woke = _three_scans(worker=True)
    assert result.rows[0].row.retry == "hung"
    assert (one.rows["orca:D1"].retry, one.rows["orca:D1"].unread) == ("hung", False)
    assert "| orca:D1 | hung |" in sweep_report.render(result, ctx)
    assert kinds(woke) == [("class_changed", "orca:D1")]
    assert woke.changes[0]["to"] == {"retry": "hung"}

    result, ctx, one, silent = _three_scans(worker=False)
    row_p = result.rows[0].row
    assert (row_p.person_started, row_p.retry) == (True, "hung")
    assert (one.rows["transcript:P"].retry, one.rows["transcript:P"].unread) == (
        "hung",
        True,
    )
    text = sweep_report.render(result, ctx)
    assert "| transcript:P | hung |" in text
    assert sweep_report.REQUEST_LOOP_UNREAD.format(n=1) in text
    assert not silent.changes
