"""The change detector (issue 1347, Task 7; design-spec.md section 7).

The observations are built directly from ``Row`` objects, and time is the ``observed_at`` string of
each observation, so no clock is read or patched. ``at(n)`` is the stamp ``n`` seconds after ``T0``.
"""

from __future__ import annotations

import copy
from datetime import datetime, timedelta, timezone

from superclaude.cli.coord_watch import changes
from superclaude.cli.coord_watch.changes import (
    BOOTSTRAP_LINES,
    HEALTH_LIMIT,
    HYSTERESIS_S,
    STUCK_TICKS,
    DetectorState,
    detect,
)
from superclaude.cli.coord_watch.observation import (
    INPUT_UNUSABLE,
    Observation,
    Row,
    Unusable,
    fold,
)

T0 = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)
RUN = "run_aaaaaaaaaaaa"


def at(seconds: int) -> str:
    return (T0 + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def row(row_id, *, cls="working", kind=None, rule="running", unread=False, result=None):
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

    result = detect(obs(300, row("orca:d1"), row("orca:d2")), state, at(300))

    assert kinds(result) == [("new_row", "orca:d2")]
    assert "orca:d2" in result.snapshot
    assert (
        "orca:d2" not in result.baseline
    )  # the baseline moves only on an accepted send


def test_a_new_row_that_is_a_decision_is_also_a_new_decision():
    result = detect(
        obs(300, row("orca:d2", kind="a", cls="waiting")), seeded(), at(300)
    )

    assert kinds(result) == [("new_row", "orca:d2"), ("new_decision", "orca:d2")]


def test_a_row_that_enters_the_decision_set_is_announced_at_once():
    state = seeded(row("orca:d1"))

    result = detect(obs(300, row("orca:d1", kind="a", cls="waiting")), state, at(300))

    assert kinds(result) == [("new_decision", "orca:d1")]
    assert result.candidates == {}  # the class move rides on the same report
    assert result.snapshot["orca:d1"]["waiting_kind"] == "a"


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
            row("orca:new2"),
            row("orca:new1", kind="a", cls="waiting"),
        ),
        state,
        at(300),
    )
    result = run(
        state,
        obs(
            300,
            row("orca:b"),
            row("orca:new2"),
            row("orca:new1", kind="a", cls="waiting"),
        ),
    )

    assert kinds(result) == [
        ("new_row", "orca:new1"),
        ("new_row", "orca:new2"),
        ("new_decision", "orca:new1"),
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


def test_a_row_seeded_in_an_ask_that_leaves_into_a_decision_is_a_new_decision():
    first = detect(obs(300, asking()), DetectorState(), at(300))

    left = detect(
        obs(600, row("transcript:s1", kind="a", cls="waiting")), first.state(), at(600)
    )

    assert kinds(left) == [("new_decision", "transcript:s1")]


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
    return row(f"orca:d{i:03d}", kind="a", cls="waiting")


def test_the_first_complete_observation_seeds_every_row_and_reports_only_the_decisions():
    rows = [row("orca:run1"), decision(1), asking("transcript:s9")]

    result = detect(obs(300, *rows), DetectorState(), at(300))

    assert result.seeded is True
    assert set(result.baseline) == {"orca:run1", "orca:d001", "transcript:s9"}
    assert result.baseline == result.snapshot
    [boot] = result.changes
    assert boot["kind"] == "bootstrap" and boot["full_state"] is False
    assert [r["row_id"] for r in boot["rows"]] == ["orca:d001"] and boot["more"] == 0


def test_a_seed_with_no_outstanding_decision_sends_nothing_but_seeds():
    result = detect(obs(300, row("orca:run1")), DetectorState(), at(300))

    assert result.seeded and result.quiet and "orca:run1" in result.baseline


def test_an_incomplete_first_observation_seeds_nothing_and_sends_nothing():
    result = detect(obs(300, decision(1), complete=False), DetectorState(), at(300))

    assert not result.seeded and result.quiet and result.baseline == {}


def test_a_bootstrap_lists_at_most_20_rows_and_counts_the_rest():
    rows = [decision(i) for i in range(BOOTSTRAP_LINES + 5)]

    [boot] = detect(obs(300, *rows), DetectorState(), at(300)).changes

    assert len(boot["rows"]) == BOOTSTRAP_LINES and boot["more"] == 5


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


def test_a_bootstrap_is_emitted_from_a_complete_observation_and_not_from_an_incomplete_one():
    rows = [decision(1)]

    complete = detect(obs(300, *rows), DetectorState(), at(300))
    incomplete = detect(obs(300, *rows, complete=False), DetectorState(), at(300))

    assert [c["kind"] for c in complete.changes] == ["bootstrap"]
    assert incomplete.changes == ()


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
