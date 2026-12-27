"""The proof rule over rows the sweep builds (issue 1264, P1, P2, P3, P6, P7, P8)."""

from __future__ import annotations

import copy
from dataclasses import replace
from datetime import timedelta

import pytest

from superclaude.cli.unstick import proof
from tests.sweep.test_classify import (
    entry,
    marker_ask,
    pane_row,
)
from tests.sweep.test_request_loop_facts import T0, _record, reply, request

from .scans import (
    NOW,
    SID,
    key_of,
    log,
    records,
    scan,
    seen,
    terminals,
    worker_scan,
)

pytestmark = pytest.mark.usefixtures("path_b")


def judge(output: dict, record: proof.Record | None = None, now=NOW) -> tuple[str, str]:
    record = seen(output) if record is None else record
    (got,) = proof.decide(output, record, now)
    return got.verdict, got.reason


def no(reason: str) -> tuple[str, str]:
    return proof.NOT_CANDIDATE, reason


def test_a_row_that_meets_every_clause_is_a_candidate():
    for output in (scan(), worker_scan()):
        assert judge(output) == (proof.CANDIDATE, "proven")
    assert worker_scan()["rows"][0]["detail"]["request_loop"]["kind"] == "worker"
    assert scan()["rows"][0]["detail"]["request_loop"]["kind"] == "unknown"


def test_p1_a_helper_only_loop_is_reported_only():
    output = scan()
    output["rows"][0]["detail"]["dimensions"]["retry"] = "helper_hung"
    assert judge(output) == (proof.REPORT_ONLY, "helper_hung")


def test_p1_an_unmarked_row_is_not_a_candidate():
    output = scan(log([_record("user", 1900)]))
    assert output["rows"][0]["detail"]["dimensions"]["retry"] == "none"
    assert judge(output) == no("not_marked")


@pytest.mark.parametrize(
    ("first_age", "newest_age", "reason"),
    [
        (2699, 60, "run_too_young"),
        (2760, 421, "newest_request_too_old"),
        (2760, -1, "newest_request_after_scan"),
    ],
)
def test_p2_the_age_of_the_run(first_age, newest_age, reason):
    output = scan()
    loop = output["rows"][0]["detail"]["request_loop"]
    loop["first_request_at"] = (NOW - timedelta(seconds=first_age)).isoformat()
    loop["newest_request_at"] = (NOW - timedelta(seconds=newest_age)).isoformat()
    assert judge(output, seen(output)) == no(reason)


def test_p2_a_run_older_than_every_declared_quiet_period():
    # a worker may declare up to 45 minutes of silence (``expect_silence_min``); the sweep does
    # not read it, so the run must be older than any such window declared before it began
    assert proof.RUN_MIN_AGE_S == 45 * 60


def test_p2_the_age_limits_are_inclusive():
    output = scan()
    loop = output["rows"][0]["detail"]["request_loop"]
    loop["first_request_at"] = (NOW - timedelta(seconds=2700)).isoformat()
    loop["newest_request_at"] = (NOW - timedelta(seconds=420)).isoformat()
    assert judge(output) == (proof.CANDIDATE, "proven")


def test_p3_the_previous_scan_must_have_marked_the_same_incident():
    output = scan()
    nothing = seen(output, marks={})
    assert judge(output, nothing) == no("not_marked_on_previous_scan")
    other = scan(log(records(first=200)))
    assert key_of(other) != key_of(output)
    assert judge(output, seen(other)) == no("not_marked_on_previous_scan")


def test_p3_both_scans_must_have_read_the_log_completely():
    output = scan()
    partial = seen(output, marks={key_of(output): False})
    assert judge(output, partial) == no("previous_log_incomplete")
    cut = scan(log(records()[1:], complete=False))
    assert judge(cut, seen(cut)) == no("log_incomplete")


@pytest.mark.parametrize("build", [scan, worker_scan])
def test_p6_a_row_that_waits_on_a_person(build):
    output = build()
    output["rows"][0]["waiting_kind"] = "a"
    assert judge(output, seen(build())) == no("waits_on_a_person")


def test_p6_a_worker_at_a_permission_prompt():
    output = worker_scan(
        agent_wait={"since": "2026-11-08T11:00:00Z"}, agent_wait_present=True
    )
    row = output["rows"][0]
    assert row["waiting_kind"] == "a"
    # the sweep itself drops the mark of a waiting row ...
    assert judge(output) == no("not_marked")
    # ... and the proof still refuses it when the mark is there
    row["detail"]["dimensions"]["retry"] = "hung"
    assert judge(output, seen(worker_scan())) == no("waits_on_a_person")


@pytest.mark.parametrize("build", [scan, worker_scan])
@pytest.mark.parametrize("name", ["unknown_rows", "excluded_rows"])
def test_p6_an_open_ask_cannot_be_ruled_out(name, build):
    output = build()
    output["ask_coverage"][name] = [output["rows"][0]["row_id"]]
    assert judge(output) == no(f"ask_coverage_{name}")


@pytest.mark.parametrize("build", [scan, worker_scan])
def test_p6_a_session_that_holds_an_open_ask(build):
    output = build(log(asks=(marker_ask(NOW),)))
    assert output["asks"]
    assert judge(output, seen(build())) == no("not_marked")


@pytest.mark.parametrize("lifecycle", ["settled", "unknown"])
def test_p6_a_worker_that_is_not_running(lifecycle):
    output = worker_scan()
    output["rows"][0]["detail"]["dimensions"]["lifecycle"] = lifecycle
    assert judge(output) == no("lifecycle_not_running")


def test_p6_a_replaced_worker_attempt():
    old = replace(pane_row("D1", T0, task_id="t1"), outcome="in_progress")
    later = pane_row("D2", T0 + timedelta(seconds=1), task_id="t1", join="p9")
    output = scan(orca_rows=[old, later], tab_map=[entry(SID, handle="term_1")])
    output["rows"] = [r for r in output["rows"] if r["row_id"] == "orca:D1"]
    assert output["rows"][0]["detail"]["request_loop"]["replaced"] is True
    assert judge(output) == no("replaced")


@pytest.mark.parametrize("build", [scan, worker_scan])
def test_p6_a_row_not_known_to_be_current(build):
    output = build()
    output["rows"][0]["detail"]["request_loop"]["replaced"] = None
    assert judge(output, seen(build())) == no("replaced_unknown")


@pytest.mark.parametrize("build", [scan, worker_scan])
def test_p6_a_declared_wait_or_sleep_ends_the_run(build):
    """A wait is started by a tool call, an ``assistant`` record: the row is no longer marked."""
    output = build(log([*records(), reply(2810)]))
    assert judge(output) == no("not_marked")


def test_p7_a_helper_that_wrote_since_the_run_began():
    wrote = scan(log(helper_newest_ts=T0 + timedelta(seconds=101)))
    assert judge(wrote) == no("helper_wrote")
    before = scan(log(helper_newest_ts=T0 + timedelta(seconds=100)))
    assert judge(before) == (proof.CANDIDATE, "proven")
    failed = scan(log(helpers_complete=False))
    assert judge(failed) == no("helpers_incomplete")


def test_p8_an_incident_with_a_step_is_spent():
    output = scan()
    done = seen(output, stepped=frozenset({key_of(output)}))
    assert judge(output, done) == no("incident_has_a_step")


def test_p8_one_attempt_until_a_real_reply():
    output = scan(log([reply(50), *records()[1:]]))
    reply_at = T0 + timedelta(seconds=50)
    before = seen(output, attempts={SID: reply_at - timedelta(seconds=1)})
    assert judge(output, before) == (proof.CANDIDATE, "proven")
    after = seen(output, attempts={SID: reply_at})
    assert judge(output, after) == no("no_reply_since_last_attempt")
    silent = scan()
    assert judge(silent, seen(silent, attempts={SID: T0})) == no(
        "no_reply_since_last_attempt"
    )


@pytest.mark.parametrize(
    ("handles", "reason"),
    [((), "no_terminal"), (("term_1", "term_2"), "many_terminals")],
)
def test_only_one_recorded_terminal_can_be_acted_on(handles, reason):
    output = scan(tab_map=terminals(*handles))
    assert judge(output) == (proof.REPORT_ONLY, reason)


WRONG = {
    "session_id": 1,
    "log_path": None,
    "terminals": "term_1",
    "kind": None,
    "log_complete": "yes",
    "first_request_at": "soon",
    "newest_request_at": "2026-11-08T11:31:40",
    "last_reply_at": "never",
    "helper_newest_write_at": 5,
    "helpers_complete": 1,
    "replaced": 0,
}


@pytest.mark.parametrize("name", list(WRONG))
def test_a_missing_or_wrong_field_is_never_a_pass(name):
    output = scan()
    record = seen(output)
    loop = output["rows"][0]["detail"]["request_loop"]
    assert set(loop) == set(WRONG)
    loop[name] = WRONG[name]
    assert judge(output, record) == no(f"{name}_wrong")
    del loop[name]
    assert judge(output, record) == no(f"{name}_missing")


def test_a_kind_with_no_source_for_a_state_is_reported_only():
    output = scan()
    output["rows"][0]["detail"]["request_loop"]["kind"] = "coordinator"
    assert judge(output) == (proof.REPORT_ONLY, "unknown_kind")


def test_a_failed_check_goes_behind_a_newer_incident():
    older = scan()
    newer = scan(log(records(first=130, last=2830)))
    second = copy.deepcopy(newer["rows"][0])
    second["row_id"] = "transcript:s2"
    second["detail"]["request_loop"]["session_id"] = "s2"
    both = {**older, "rows": [second, older["rows"][0]]}
    record = seen(both)

    def order(record) -> list[str]:
        return [v.session_id for v in proof.decide(both, record, NOW)]

    assert order(record) == [SID, "s2"]
    assert order(replace(record, failed=frozenset({key_of(older)}))) == ["s2", SID]


def test_a_row_without_an_id_is_never_a_pass():
    output = scan()
    record = seen(output)
    del output["rows"][0]["row_id"]
    assert judge(output, record) == no("row_id_missing")


def test_an_output_without_rows_gives_nothing():
    assert proof.decide({}, seen(scan()), NOW) == ()
    assert request(0)["type"] == "api-request"
