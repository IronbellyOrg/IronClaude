"""Collector tests (AD-6, AD-20; T4, T5, T40 in acceptance-tests.md)."""

from __future__ import annotations

import dataclasses
import json
import os
import re
import threading
import time
from pathlib import Path

import pytest

import superclaude.cli.observe.collector as collector_module
from superclaude.cli.observe.adapter import LiveSource
from superclaude.cli.observe.collector import Collector, CycleResult, FixtureSource
from superclaude.cli.observe.parse import UNKNOWN
from tests.observe.conftest import (
    FakeDiscover,
    FakeRunner,
    make_envelope,
    make_question_envelope,
    make_question_rows,
    make_rows,
    question_payload,
)

ORCA = "/opt/fake/orca"


def reply(n=2, has_more=False, cursor=None, total=None, tag="a"):
    rows = make_rows(n, 1)
    for i, row in enumerate(rows):
        row["dispatchId"] = f"w-{tag}-{i:03d}"
    envelope = make_envelope(rows, total=total, has_more=has_more)
    if cursor is not None:
        envelope["result"]["page"]["nextCursor"] = cursor
    return 0, json.dumps(envelope)


def live(responses, clock, argv_log, path=ORCA, **kw):
    runner = FakeRunner(argv_log, responses)
    discover = FakeDiscover(argv_log, path)
    return Collector(LiveSource(runner, discover), clock, **kw), runner, discover


# -- before the first poll, and no Orca ----------------------------------------------------------


def test_a_not_polled_result_exists_before_the_first_poll(fake_clock, argv_log):
    collector, runner, _ = live([reply()], fake_clock, argv_log)
    result = collector.latest()
    assert (result.cycle, result.state, result.mode) == (0, "NOT_POLLED", "live")
    assert (
        result.snapshot is None
        and result.coverage is None
        and result.last_success_mono is None
    )
    assert runner.calls == 0
    assert {f.name for f in dataclasses.fields(CycleResult)}.isdisjoint(
        {"stale", "is_stale"}
    )


def test_discovery_none_publishes_not_available_and_starts_no_cycle(
    fake_clock, argv_log
):
    collector, runner, discover = live([reply()], fake_clock, argv_log, path=None)
    first = collector.run_once()
    assert (first.state, first.cycle, first.code) == ("NOT_AVAILABLE", 1, "not-found")
    assert collector.run_once() is first and collector.run_once() is first
    assert runner.calls == 0 and discover.calls == 1


def test_the_thread_stops_by_itself_when_no_orca_is_available(fake_clock, argv_log):
    collector, runner, _ = live(
        [reply()], fake_clock, argv_log, path=None, interval=0.01
    )
    collector.start()
    wait_until(lambda: collector.latest().state == "NOT_AVAILABLE")
    wait_until(
        lambda: not any(t.name == "observe-collector" for t in threading.enumerate())
    )
    collector.stop()
    assert runner.calls == 0


def wait_until(predicate, timeout=5.0):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if predicate():
            return
        time.sleep(0.005)
    raise AssertionError("condition not reached")


# -- T4: the call cap ------------------------------------------------------------------------------


def test_a_source_that_always_has_more_stops_at_the_cap_with_500_rows(
    fake_clock, argv_log
):
    counter = {"n": 0}

    def always_more(argv, timeout):
        counter["n"] += 1
        return reply(100, True, f"c{counter['n']}", 9999, tag=str(counter["n"]))

    collector, runner, _ = live([always_more], fake_clock, argv_log)
    result = collector.run_once()
    assert runner.calls == 5
    assert (result.state, result.code, result.cycle) == ("PARTIAL", None, 1)
    assert (
        result.coverage.partial
        and result.coverage.stopped_by_cap
        and result.coverage.has_more_at_stop
    )
    assert result.coverage.collected == 500 and len(result.snapshot.rows) == 500
    assert result.coverage.reported_total == 9999


# -- T5 and T40: time ----------------------------------------------------------------------------------


def test_a_call_that_exceeds_the_per_call_timeout_is_code_timeout_within_the_budget(
    fake_clock, argv_log
):
    def too_slow(argv, timeout):
        fake_clock.advance(
            timeout
        )  # the fake "sleeps" past the injected per-call timeout
        raise TimeoutError("slow")

    collector, runner, _ = live([too_slow], fake_clock, argv_log)
    result = collector.run_once()
    assert (result.state, result.code) == ("FAILED", "timeout")
    assert runner.timeouts == [10.0] and result.duration == 10.0 <= 15.0


def test_backoff_doubles_to_sixty_and_resets_after_a_success(fake_clock, argv_log):
    collector, _, _ = live(
        [(2, ""), (2, ""), (2, ""), (2, ""), reply(), (2, "")], fake_clock, argv_log
    )
    assert collector.next_interval == 15.0
    seen = []
    for _ in range(4):
        assert collector.run_once().state == "FAILED"
        seen.append(collector.next_interval)
    assert seen == [30.0, 60.0, 60.0, 60.0]
    assert collector.run_once().state == "OK" and collector.next_interval == 15.0
    assert collector.run_once().state == "FAILED" and collector.next_interval == 30.0


def test_an_overrunning_call_is_cut_at_the_budget_with_code_overrun(
    fake_clock, argv_log
):
    def first_page(argv, timeout):
        fake_clock.advance(12)
        return reply(2, True, "c1", 9)

    def second_page(argv, timeout):
        assert (
            timeout == 3.0
        )  # the time left in the 15 s budget, not the 10 s call limit
        fake_clock.advance(timeout)
        raise TimeoutError("cut")

    collector, runner, _ = live([first_page, second_page], fake_clock, argv_log)
    result = collector.run_once()
    assert (result.state, result.code, result.duration) == ("PARTIAL", "overrun", 15.0)
    assert (
        result.coverage.stopped_by_error == "overrun" and result.coverage.collected == 2
    )
    assert runner.calls == 2


def test_wall_clock_jumps_change_nothing_recorded_for_staleness(fake_clock, argv_log):
    collector, _, _ = live([reply(), (2, "")], fake_clock, argv_log)
    ok = collector.run_once()
    mono, wall = ok.last_success_mono, ok.last_success_wall
    fake_clock.jump_wall(-7200)
    fake_clock.advance(20)
    failed = collector.run_once()
    assert failed.state == "FAILED"
    assert (failed.last_success_mono, failed.last_success_wall) == (mono, wall)
    assert (
        mono == 1000.0
    )  # the fake monotonic clock's start: nothing wall-based leaked in


# -- failures keep what was read ----------------------------------------------------------------------------


def test_a_failed_first_page_keeps_the_previous_snapshot_and_last_success(
    fake_clock, argv_log
):
    collector, _, _ = live([reply(3), (2, "", "boom")], fake_clock, argv_log)
    good = collector.run_once()
    fake_clock.advance(15)
    bad = collector.run_once()
    assert (bad.state, bad.code, bad.cycle, bad.diagnostic) == (
        "FAILED",
        "exit:2",
        2,
        "boom",
    )
    assert bad.snapshot is good.snapshot and bad.coverage is good.coverage
    assert bad.last_success_mono == good.last_success_mono == 1000.0


def test_a_failed_second_page_keeps_the_rows_already_read(fake_clock, argv_log):
    collector, _, _ = live(
        [reply(2, True, "c1", 9), (3, "", "late")], fake_clock, argv_log
    )
    result = collector.run_once()
    assert (result.state, result.code) == ("PARTIAL", "exit:3")
    assert (
        result.coverage.stopped_by_error == "exit:3" and len(result.snapshot.rows) == 2
    )
    assert result.last_success_mono is not None


def test_a_shape_error_on_the_first_page_is_failed_and_on_a_later_page_partial(
    fake_clock, argv_log
):
    broken = (0, json.dumps({"result": {"workers": "x", "page": {"hasMore": False}}}))
    collector, _, _ = live([reply(2), broken], fake_clock, argv_log)
    good = collector.run_once()
    bad = collector.run_once()
    assert (bad.state, bad.code) == (
        "FAILED",
        "shape",
    ) and bad.snapshot is good.snapshot
    collector, _, _ = live([reply(2, True, "c1", 9), broken], fake_clock, argv_log)
    result = collector.run_once()
    assert (result.state, result.code, len(result.snapshot.rows)) == (
        "PARTIAL",
        "shape",
        2,
    )


def test_rows_not_returned_by_the_next_cycle_stay_not_reobserved(fake_clock, argv_log):
    collector, _, _ = live([reply(3, tag="a"), reply(2, tag="b")], fake_clock, argv_log)
    collector.run_once()
    second = collector.run_once()
    assert len(second.snapshot.rows) == 5
    assert sum(1 for r in second.snapshot.rows if not r.reobserved) == 3


# -- publication and the thread -----------------------------------------------------------------------------


def test_readers_never_see_a_half_built_result_while_cycles_publish(
    fake_clock, argv_log
):
    counter = {"n": 0}

    def varying(argv, timeout):
        counter["n"] += 1
        return reply(5 + counter["n"] % 3, False, None, None, tag=str(counter["n"]))

    collector, _, _ = live([varying], fake_clock, argv_log)
    stop = threading.Event()
    problems: list[str] = []

    def reader():
        last = 0
        while not stop.is_set():
            result = collector.latest()
            if result.cycle < last:
                problems.append("cycle went backwards")
            last = result.cycle
            if result.state == "OK" and (
                result.snapshot is None
                or result.snapshot.cycle != result.cycle
                or result.coverage is None
                or result.coverage.collected
                != sum(1 for r in result.snapshot.rows if r.cycle == result.cycle)
            ):
                problems.append(f"inconsistent result at cycle {result.cycle}")

    threads = [threading.Thread(target=reader) for _ in range(2)]
    for t in threads:
        t.start()
    for _ in range(200):
        collector.run_once()
    stop.set()
    for t in threads:
        t.join(timeout=5)
    assert problems == [] and collector.latest().cycle == 200


def test_start_then_stop_leaves_no_live_thread(fake_clock, argv_log):
    collector, runner, _ = live([reply()], fake_clock, argv_log, interval=0.005)
    collector.start()
    collector.start()  # a second start does not add a thread
    assert sum(1 for t in threading.enumerate() if t.name == "observe-collector") == 1
    wait_until(lambda: collector.latest().cycle >= 3)
    collector.stop()
    assert not any(t.name == "observe-collector" for t in threading.enumerate())
    cycles = collector.latest().cycle
    time.sleep(0.05)
    assert collector.latest().cycle == cycles  # nothing runs after stop()


def test_cycles_never_overlap_even_when_called_from_two_threads(fake_clock, argv_log):
    active = {"now": 0, "max": 0}
    guard = threading.Lock()

    def slow(argv, timeout):
        with guard:
            active["now"] += 1
            active["max"] = max(active["max"], active["now"])
        time.sleep(0.02)
        with guard:
            active["now"] -= 1
        return reply()

    collector, _, _ = live([slow], fake_clock, argv_log)
    threads = [
        threading.Thread(target=lambda: [collector.run_once() for _ in range(5)])
        for _ in range(2)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=10)
    assert active["max"] == 1 and collector.latest().cycle == 10


# -- fixture mode -----------------------------------------------------------------------------------------------


def test_source_loss_fixture_publishes_failing_cycles_that_keep_the_last_good_snapshot(
    fake_clock,
):
    collector = Collector(FixtureSource("source-loss"), fake_clock)
    results = [collector.run_once() for _ in range(6)]
    assert [r.state for r in results] == [
        "OK",
        "OK",
        "FAILED",
        "FAILED",
        "FAILED",
        "FAILED",
    ]
    assert [r.code for r in results] == [
        None,
        None,
        "timeout",
        "timeout",
        "exit:2",
        "exit:2",
    ]
    for failing in results[2:]:
        assert failing.snapshot is results[1].snapshot
        assert failing.last_success_mono == results[1].last_success_mono
        assert len(failing.snapshot.rows) == 5
    assert results[0].mode == "fixture" and results[0].fixture_variant == "source-loss"
    assert results[0].namespace == "fixture:source-loss"


def test_base_fixture_replays_two_cycles_then_repeats_and_marks_the_frozen_row(
    fake_clock,
):
    collector = Collector(FixtureSource("base"), fake_clock)
    first, second, third = (collector.run_once() for _ in range(3))
    assert len(first.snapshot.rows) == 80 and first.coverage.collected == 80
    assert [r.dispatch_id for r in first.snapshot.rows if r.fixture_frozen] == ["w-003"]
    kinds = {r.dispatch_id: r.next_action_kind for r in second.snapshot.rows}
    assert kinds["w-005"] == "approve"
    assert {r.dispatch_id: r.next_action_kind for r in first.snapshot.rows}[
        "w-005"
    ] == "none"
    assert len(third.snapshot.rows) == 80 and all(
        r.reobserved for r in third.snapshot.rows
    )


@pytest.mark.parametrize(
    "variant",
    [
        "uneven",
        "shared-unmapped",
        "historical",
        "long-identifiers",
        "missing-fields",
        "duplicate-out-of-order",
        "empty",
        "injection",
    ],
)
def test_every_other_variant_runs_through_a_cycle(fake_clock, variant):
    result = Collector(FixtureSource(variant), fake_clock).run_once()
    assert result.state in ("OK", "PARTIAL") and result.snapshot is not None


def test_empty_variant_publishes_ok_with_no_rows_and_total_zero(fake_clock):
    result = Collector(FixtureSource("empty"), fake_clock).run_once()
    assert (
        result.state == "OK"
        and result.snapshot.rows == ()
        and result.coverage.reported_total == 0
    )


def test_duplicate_variant_counts_duplicates_and_flags_the_backward_timestamp(
    fake_clock,
):
    collector = Collector(FixtureSource("duplicate-out-of-order"), fake_clock)
    first = collector.run_once()
    assert first.coverage.duplicates == 1 and first.coverage.collected == 3
    second = collector.run_once()
    flags = {r.dispatch_id: r.flags for r in second.snapshot.rows}
    assert flags["w-001"] == ("conflict (time went back)",)
    assert flags["w-003"] == ("order unknown",)


# -- hygiene --------------------------------------------------------------------------------------------------------


def test_the_collector_reads_time_only_from_the_injected_clock():
    text = Path(collector_module.__file__).read_text(encoding="utf-8")
    assert not re.search(
        r"^\s*(import time|from time|import datetime|from datetime)", text, re.M
    )
    assert not re.search(r"\btime\.(monotonic|time|sleep|perf_counter)\(", text)
    assert "subprocess" not in text and "observe.view" not in text


# -- R2: the question read inside the cycle (one named Run) ------------------------------------------------

QRUN = "run_14cfcbd8edf2"


def question_reply(ids=(1, 2), run=QRUN, n=None):
    count = len(ids) if n is None else n
    rows = [
        {
            "id": f"msg_{i:012x}",
            "run_id": run,
            "type": "question",
            "subject": f"probe question {i}",
            "created_at": f"2026-11-11T20:01:{10 + i % 40:02d}Z",
        }
        for i in (ids if n is None else range(n))
    ]
    envelope = {
        "id": "e",
        "ok": True,
        "result": {
            "acknowledged": None,
            "count": count,
            "messages": rows,
            "runId": run,
        },
    }
    return 0, json.dumps(envelope)


def error_reply(code="consumer_fenced", status=1):
    envelope = {"ok": False, "error": {"code": code, "message": "Nothing changed."}}
    return status, json.dumps(envelope)


def routed(worker, message):
    """One runner response callable for both kinds of call.

    ``worker`` and ``message`` are each a response (a pair or a callable) or a list of them:
    the nth call of that kind gets the nth response, and the last one repeats.
    """
    queues = {
        "worker": list(worker) if isinstance(worker, list) else [worker],
        "message": list(message) if isinstance(message, list) else [message],
    }
    seen = {"worker": 0, "message": 0}

    def respond(argv, timeout):
        kind = "message" if "check" in argv else "worker"
        queue = queues[kind]
        pick = queue[min(seen[kind], len(queue) - 1)]
        seen[kind] += 1
        return pick(argv, timeout) if callable(pick) else pick

    return respond


def calls_of(argv_log):
    worker = [a for a in argv_log if a[1:3] == ["orchestration", "worker-list"]]
    message = [a for a in argv_log if a[1:3] == ["orchestration", "check"]]
    return worker, message


def questions_on(responses, clock, argv_log, **kw):
    return live(responses, clock, argv_log, run_id=QRUN, questions=True, **kw)


def test_questions_on_one_cycle_is_worker_list_pages_plus_exactly_one_message_call(
    fake_clock, argv_log
):
    counter = {"n": 0}

    def always_more(argv, timeout):
        counter["n"] += 1
        return reply(100, True, f"c{counter['n']}", 9999, tag=str(counter["n"]))

    collector, runner, _ = questions_on(
        [routed(always_more, question_reply((1, 2)))], fake_clock, argv_log
    )
    result = collector.run_once()
    worker, message = calls_of(argv_log)
    assert len(worker) == 4 and len(message) == 1
    assert (
        runner.calls == 5
    )  # never more than 5 subprocesses (discovery is not one of them)
    assert message[0] == [
        ORCA, "orchestration", "check", "--all", "--types", "question",
        "--run", QRUN, "--json",
    ]  # fmt: skip
    assert "--peek" not in message[0]
    assert (result.state, result.coverage.stopped_by_cap) == ("PARTIAL", True)
    assert result.question_state == "OK" and result.question_code is None
    assert [r.question.qid for r in result.questions.records] == [
        "msg_000000000001",
        "msg_000000000002",
    ]
    assert result.question_last_success_mono == fake_clock.monotonic()


def test_questions_off_leaves_release_1_behaviour_and_the_argv_log_unchanged(
    fake_clock, argv_log
):
    counter = {"n": 0}

    def always_more(argv, timeout):
        counter["n"] += 1
        return reply(100, True, f"c{counter['n']}", 9999, tag=str(counter["n"]))

    collector, runner, _ = live([always_more], fake_clock, argv_log)
    result = collector.run_once()
    worker, message = calls_of(argv_log)
    assert len(worker) == 5 and message == [] and runner.calls == 5  # T4 intact
    assert result.question_state == "OFF" and result.questions is None
    assert (result.question_code, result.question_read) == (None, None)
    assert result.question_last_success_mono is None
    # questions=True without a Run is the same as off: one named Run only.
    collector, runner, _ = live([reply()], fake_clock, [], run_id=None, questions=True)
    assert collector.run_once().question_state == "OFF"


def test_a_consumer_fenced_reply_leaves_the_ledger_ok_and_a_good_read_recovers(
    fake_clock, argv_log
):
    collector, _, _ = questions_on(
        [
            routed(
                [reply(2), reply(2, tag="b"), reply(2, tag="c")],
                [
                    question_reply((1,)),
                    error_reply("consumer_fenced", 1),
                    question_reply((1, 2)),
                ],
            )
        ],
        fake_clock,
        argv_log,
    )
    first = collector.run_once()
    assert first.question_state == "OK"
    fenced = collector.run_once()
    assert fenced.state == "OK"  # the worker ledger is untouched
    assert (fenced.question_state, fenced.question_code) == (
        "FAILED",
        "consumer-fenced",
    )
    assert fenced.questions is first.questions  # retained questions stay
    assert fenced.question_last_success_mono == first.question_last_success_mono
    assert collector.next_interval == 15.0  # no backoff from a question failure
    healed = collector.run_once()
    assert (healed.question_state, healed.question_code) == ("OK", None)
    assert healed.questions.retained == 2


def test_no_active_terminal_and_shape_and_json_failures_keep_retained_questions(
    fake_clock, argv_log
):
    bad = {"id": "e", "ok": True, "result": {"runId": QRUN, "messages": None}}
    collector, _, _ = questions_on(
        [
            routed(
                [reply(1, tag=t) for t in "abcd"],
                [
                    question_reply((7,)),
                    error_reply("no_active_terminal", 1),
                    (0, json.dumps(bad)),
                    (0, "not json"),
                ],
            )
        ],
        fake_clock,
        argv_log,
    )
    good = collector.run_once()
    for code in ("no-active-terminal", "shape", "json"):
        result = collector.run_once()
        assert result.state == "OK"
        assert (result.question_state, result.question_code) == ("FAILED", code)
        assert result.questions is good.questions


def test_a_failed_worker_list_read_never_discards_retained_questions(
    fake_clock, argv_log
):
    collector, _, _ = questions_on(
        [
            routed(
                [reply(2), (2, ""), (2, "")],
                [
                    question_reply((1,)),
                    question_reply((1, 2)),
                    error_reply("consumer_fenced", 1),
                ],
            )
        ],
        fake_clock,
        argv_log,
    )
    collector.run_once()
    worker_down = collector.run_once()
    assert worker_down.state == "FAILED" and worker_down.code == "exit:2"
    assert worker_down.question_state == "OK" and worker_down.questions.retained == 2
    both_down = collector.run_once()
    assert both_down.state == "FAILED" and both_down.question_state == "FAILED"
    assert both_down.questions is worker_down.questions
    assert both_down.snapshot is not None  # the last good rows stay too


def test_the_message_call_is_skipped_with_overrun_when_the_budget_is_spent(
    fake_clock, argv_log
):
    def slow_worker(argv, timeout):
        fake_clock.advance(20.0)  # the worker-list read uses up the 15 s cycle budget
        return reply(1)

    collector, runner, _ = questions_on(
        [routed(slow_worker, question_reply((1,)))], fake_clock, argv_log
    )
    result = collector.run_once()
    worker, message = calls_of(argv_log)
    assert len(worker) == 1 and message == []
    assert (result.question_state, result.question_code) == ("FAILED", "overrun")
    assert result.questions is None


def test_exactly_100_rows_sets_window_full_in_the_retained_state(fake_clock, argv_log):
    collector, _, _ = questions_on(
        [
            routed(
                [reply(1), reply(1, tag="b")],
                [question_reply(n=100), question_reply((1,))],
            )
        ],
        fake_clock,
        argv_log,
    )
    assert collector.run_once().questions.window_full is True
    assert collector.run_once().questions.window_full is False


def test_a_fixture_source_has_no_question_fixture(fake_clock):
    plain = Collector(FixtureSource("base"), fake_clock, run_id=QRUN, questions=True)
    result = plain.run_once()
    assert result.state == "OK" and result.question_state == "FAILED"
    assert result.question_code == "no-question-fixture"


# -- R3: the payload link switch -------------------------------------------------------------------------


def linked_reply():
    rows = make_question_rows(
        2, run=QRUN, payload=question_payload("disp_linked", "Ship it on Friday?")
    )
    return 0, json.dumps(make_question_envelope(rows, run=QRUN))


def test_link_on_sets_ask_and_dispatch_id_from_the_payload(fake_clock, argv_log):
    collector, _, _ = questions_on(
        [routed(reply(), linked_reply())], fake_clock, argv_log, link=True
    )
    records = collector.run_once().questions.records
    assert len(records) == 2
    for record in records:
        q = record.question
        assert (q.ask, q.dispatch_id, q.link) == (
            "Ship it on Friday?",
            "disp_linked",
            "linked",
        )


def test_link_off_leaves_the_payload_unread(fake_clock, argv_log):
    collector, _, _ = questions_on(
        [routed(reply(), linked_reply())], fake_clock, argv_log
    )
    records = collector.run_once().questions.records
    assert len(records) == 2
    assert {
        (r.question.ask, r.question.dispatch_id, r.question.link) for r in records
    } == {(UNKNOWN, UNKNOWN, "")}


def test_link_without_questions_is_off(fake_clock, argv_log):
    collector, _, _ = live([reply()], fake_clock, argv_log, run_id=QRUN, link=True)
    assert collector._link is False


# -- the sweep file (issue 706, Task 11) --------------------------------------------------------

SWEEP_NAME = "latest.json"  # the one file the reader opens


def sweep_doc(tag="a"):
    return json.dumps(
        {
            "schema_version": 1,
            "observed_at": "2026-12-03T12:00:06Z",
            "collected": {
                "start": "2026-12-03T12:00:00Z",
                "end": "2026-12-03T12:00:05Z",
            },
            "scope": {"runs": ["run_a"], "root": "/repo"},
            "report_path": f"/repo/{tag}.md",
            "rows": [],
        }
    )


def sweep_collector(folder, fake_clock, argv_log, max_age=None):
    collector, _, _ = live(
        [reply()], fake_clock, argv_log, sweep_dir=folder, sweep_max_age=max_age
    )
    return collector


ORCA_FIELDS = (
    "state", "code", "snapshot", "coverage", "last_success_mono", "namespace",
    "question_state",
)  # fmt: skip


def test_cycle_result_gains_only_the_sweep_field_with_a_default():
    names = {f.name for f in dataclasses.fields(CycleResult)}
    assert "sweep" in names
    assert not any(
        "stale" in n or "last_good" in n or n.endswith("_age") for n in names
    )
    assert {f.name: f.default for f in dataclasses.fields(CycleResult)}["sweep"] is None


def test_a_failed_sweep_read_leaves_every_orca_field_unchanged(
    tmp_path, fake_clock, argv_log
):
    (tmp_path / SWEEP_NAME).write_text(sweep_doc(), encoding="utf-8")
    good = sweep_collector(tmp_path, fake_clock, argv_log)
    bad = sweep_collector(tmp_path / "missing", fake_clock, argv_log)
    first, second = good.run_once(), bad.run_once()
    assert first.sweep.state == "OK" and second.sweep.state == "ABSENT"
    for name in ORCA_FIELDS:
        assert getattr(first, name) == getattr(second, name), name


def test_last_good_is_kept_after_a_failed_read_only_when_a_limit_is_set(
    tmp_path, fake_clock, argv_log
):
    path = tmp_path / SWEEP_NAME
    path.write_text(sweep_doc(), encoding="utf-8")
    with_limit = sweep_collector(tmp_path, fake_clock, argv_log, max_age=60.0)
    no_limit = sweep_collector(tmp_path, fake_clock, argv_log)
    for collector in (with_limit, no_limit):
        assert collector.run_once().sweep.state == "OK"
    path.unlink()
    for collector in (with_limit, no_limit):
        assert collector.run_once().sweep.state == "ABSENT"
    assert with_limit.sweep_last_good is not None
    assert with_limit.sweep_last_good.state == "OK"
    assert no_limit.sweep_last_good is None


def test_a_failed_read_carries_the_previous_good_read_only_when_a_limit_is_set(
    tmp_path, fake_clock, argv_log
):
    path = tmp_path / SWEEP_NAME
    path.write_text(sweep_doc(), encoding="utf-8")
    with_limit = sweep_collector(tmp_path, fake_clock, argv_log, max_age=60.0)
    no_limit = sweep_collector(tmp_path, fake_clock, argv_log)
    firsts = [c.run_once().sweep for c in (with_limit, no_limit)]
    assert all(f.state == "OK" and f.last_good is None for f in firsts)
    assert firsts[0].folder == str(tmp_path)
    path.unlink()
    failed_limit, failed_none = (c.run_once().sweep for c in (with_limit, no_limit))
    assert failed_limit.state == failed_none.state == "ABSENT"
    assert failed_limit.last_good is firsts[0]
    assert failed_none.last_good is None


def test_an_unchanged_file_is_not_read_again_and_reuses_the_read(
    tmp_path, fake_clock, argv_log, monkeypatch
):
    (tmp_path / SWEEP_NAME).write_text(sweep_doc(), encoding="utf-8")
    collector = sweep_collector(tmp_path, fake_clock, argv_log)
    calls = []
    real = collector_module.read_sweep
    monkeypatch.setattr(
        collector_module, "read_sweep", lambda *a, **k: calls.append(a) or real(*a, **k)
    )
    first = collector.run_once()
    second = collector.run_once()
    assert len(calls) == 1 and second.sweep is first.sweep


def test_changed_failed_deleted_and_swapped_files_are_read_again(
    tmp_path, fake_clock, argv_log, monkeypatch
):
    path = tmp_path / SWEEP_NAME
    path.write_text(sweep_doc("a"), encoding="utf-8")
    collector = sweep_collector(tmp_path, fake_clock, argv_log)
    calls = []
    real = collector_module.read_sweep
    monkeypatch.setattr(
        collector_module, "read_sweep", lambda *a, **k: calls.append(a) or real(*a, **k)
    )
    collector.run_once()
    path.write_text(sweep_doc("bb"), encoding="utf-8")  # different size
    assert collector.run_once().sweep.report_path == "/repo/bb.md"
    assert len(calls) == 2
    path.write_text("not json at all", encoding="utf-8")  # a failed read
    assert collector.run_once().sweep.state == "UNAVAILABLE"
    assert collector.run_once().sweep.state == "UNAVAILABLE"
    assert len(calls) == 4  # the failed read is never reused
    path.write_text(sweep_doc("a"), encoding="utf-8")
    assert collector.run_once().sweep.state == "OK"
    path.unlink()  # a deleted file
    assert collector.run_once().sweep.state == "ABSENT"
    path.write_text(sweep_doc("a"), encoding="utf-8")
    assert collector.run_once().sweep.report_path == "/repo/a.md"
    n = len(calls)
    # a file replaced by rename (the sweep's first run): a new inode, so it is read again even
    # when the size and the modification time are equal
    old = path.stat()
    swap = tmp_path / ".swap.tmp"
    swap.write_text(sweep_doc("z"), encoding="utf-8")  # the same length as "a"
    os.utime(swap, ns=(old.st_atime_ns, old.st_mtime_ns))
    os.replace(swap, path)
    new = path.stat()
    assert (new.st_size, new.st_mtime_ns) == (old.st_size, old.st_mtime_ns)
    assert new.st_ino != old.st_ino
    assert collector.run_once().sweep.report_path == "/repo/z.md"
    assert len(calls) == n + 1
    assert collector.run_once().sweep.state == "OK" and len(calls) == n + 1
    # the sweep's later runs rewrite the same inode in place: the modification time moves
    # (set by hand here, since two writes can fall in one clock tick), so it is read again
    stamp = path.stat()
    with open(path, "r+b") as handle:
        handle.write(sweep_doc("y").encode("utf-8"))  # the same length again
    os.utime(path, ns=(stamp.st_atime_ns, stamp.st_mtime_ns + 1_000_000_000))
    assert path.stat().st_ino == stamp.st_ino
    assert collector.run_once().sweep.report_path == "/repo/y.md"
    assert len(calls) == n + 2


def test_a_fixture_collector_reads_its_own_sweep_folder_and_never_searches(
    fake_clock, monkeypatch, tmp_path
):
    seen = []
    real = collector_module.find_sweep_dir
    monkeypatch.setattr(
        collector_module,
        "find_sweep_dir",
        lambda d, auto, *a: seen.append((d, auto)) or real(d, auto, *a),
    )
    # a real .dev/sweeps above the working folder must stay unopened
    (tmp_path / ".dev" / "sweeps").mkdir(parents=True)
    monkeypatch.chdir(tmp_path)
    collector = Collector(
        FixtureSource("base"), fake_clock, sweep_dir=tmp_path, sweep_auto_search=True
    )
    result = collector.run_once()
    assert result.sweep.state == "OK" and result.sweep.file_name == "latest.json"
    assert all(
        d == FixtureSource("base").sweep_dir and auto is False for d, auto in seen
    )


def test_a_failing_cycle_is_published_and_polling_goes_on(fake_clock, argv_log):
    collector, _, _ = live([reply()], fake_clock, argv_log, interval=0.001)
    collector._max_backoff = 0.005
    real, calls = collector.run_once, []

    def once():
        calls.append(1)
        if len(calls) == 1:
            raise KeyError("x")
        return real()

    seen = []
    publish = collector._publish
    collector._publish = lambda result: seen.append(result) or publish(result)
    collector.run_once = once
    collector.start()
    wait_until(lambda: len(seen) >= 2)
    collector.stop()
    assert (seen[0].state, seen[0].code, seen[0].diagnostic) == (
        "FAILED",
        "error:KeyError",
        "KeyError",
    )
    assert seen[1].state == "OK"
