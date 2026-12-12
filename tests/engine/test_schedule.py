"""The due rule and the tick lock (issue 1210, Task 12 of the Stage 1 plan)."""

from __future__ import annotations

import dataclasses
import errno
import os
import stat
import time
from datetime import datetime, timedelta, timezone

import pytest

from superclaude.cli.engine import schedule, state
from superclaude.cli.engine.clock import iso_utc
from superclaude.cli.engine.contract import Allowlist, ModuleSpec
from superclaude.cli.engine.state import ModuleState

EPOCH = datetime(2026, 12, 11, 12, 0, 0, tzinfo=timezone.utc)
SPEC = ModuleSpec(
    name="sweep",
    module="fake",
    trigger="engine-tick",
    cadence_s=300.0,
    timeout_s=100.0,
    allowlist=Allowlist(),
)


def at(seconds: float) -> datetime:
    return EPOCH + timedelta(seconds=seconds)


def finished(status: str, started: float, *, cycle: float | None = None, retry=False):
    """A finished record: attempt at ``started`` s, cycle start ``cycle`` s (default: started)."""
    cycle = started if cycle is None else cycle
    return ModuleState(
        module_id="sweep",
        root_key="k" * 64,
        attempt_id=f"a{started}",
        started_at=iso_utc(at(started)),
        cycle_started_at=iso_utc(at(cycle)),
        status=status,
        finished_at=iso_utc(at(started + 1)),
        last_attempt_was_retry=retry,
    )


# --- one row per clause --------------------------------------------------------------------------


def test_an_absent_state_is_due_by_absent():
    assert schedule.is_due(SPEC, None, at(0)) == "absent"


def test_a_future_cycle_start_is_due_by_clock():
    assert schedule.is_due(SPEC, finished("success", 100), at(50)) == "clock"


def test_the_cadence_clause_fires_at_270_s_not_before():
    last = finished("success", 0)

    assert schedule.is_due(SPEC, last, at(269.5)) is None
    assert schedule.is_due(SPEC, last, at(270)) == "cadence"
    assert schedule.is_due(SPEC, last, at(299.5)) == "cadence"


@pytest.mark.parametrize("status", ["failed", "degraded", "interrupted"])
def test_a_bad_ending_that_was_not_a_retry_is_due_by_retry(status):
    assert schedule.is_due(SPEC, finished(status, 0), at(60)) == "retry"


@pytest.mark.parametrize("status", ["failed", "degraded", "interrupted"])
def test_a_bad_ending_that_was_a_retry_waits_for_the_cadence(status):
    last = finished(status, 60, cycle=0, retry=True)

    assert schedule.is_due(SPEC, last, at(120)) is None
    assert schedule.is_due(SPEC, last, at(270)) == "cadence"


def test_a_success_is_not_due_before_the_cadence():
    assert schedule.is_due(SPEC, finished("success", 0), at(60)) is None


def test_cadence_and_retry_both_holding_gives_cadence():
    last = finished("failed", 0)  # a retry is also due

    clause = schedule.is_due(SPEC, last, at(280))

    assert clause == "cadence"  # so the attempt is a non-retry
    assert (clause == "retry") is False


def test_clock_wins_over_retry():
    assert schedule.is_due(SPEC, finished("degraded", 500), at(10)) == "clock"


# --- the rule played out on an injected clock ------------------------------------------------------


def play(outcome, ticks, spec=SPEC, first=None):
    """Tick on an injected clock; each due module is attempted and ends with ``outcome``.

    Returns the attempts as ``(t, clause, cycle_started_at in s)``.
    """
    current = first
    attempts = []
    for t in ticks:
        clause = schedule.is_due(spec, current, at(t))
        if clause is None:
            continue
        retry = clause == "retry"
        running = state.start_attempt(
            current,
            module_id="sweep",
            key="k" * 64,
            attempt_id=f"a{t}",
            started_at=iso_utc(at(t)),
            retry=retry,
        )
        cycle = (parse(running.cycle_started_at) - EPOCH).total_seconds()
        attempts.append((t, clause, cycle))
        current = dataclasses.replace(
            running, status=outcome, finished_at=iso_utc(at(t + 1))
        )
    return attempts


def parse(text: str) -> datetime:
    from superclaude.cli.engine.clock import parse_time

    return parse_time(text)


def test_a_non_retry_attempt_sets_the_cycle_start_and_a_retry_leaves_it():
    attempts = play("failed", range(0, 130, 60))  # t = 0, 60, 120

    assert attempts == [(0, "absent", 0.0), (60, "retry", 0.0)]


def test_a_fail_at_t0_is_retried_at_t60_and_due_again_at_t270_as_a_non_retry():
    ticks = [0, 60, 120, 180, 240, 270]  # every 60 s, plus one exactly at 270
    attempts = play("failed", ticks)

    assert attempts == [(0, "absent", 0.0), (60, "retry", 0.0), (270, "cadence", 270.0)]

    # the attempt at 270 starts a new cycle, so the next tick retries it once
    later = play("failed", [*ticks, 300, 330, 360])
    assert later[3:] == [(300, "retry", 270.0)]


def test_a_future_cycle_start_after_a_degraded_ending():
    first = finished("degraded", 500, cycle=500)  # the clock then moved back to t=0

    attempts = play("degraded", range(0, 700, 30), first=first)

    # attempt 1 is due by `clock`, is a non-retry and starts a cycle at t=0; the next tick is due
    # once more by `retry`; then not due until 270 s past attempt 1
    assert attempts[0] == (0, "clock", 0.0)
    assert attempts[1] == (30, "retry", 0.0)
    assert attempts[2] == (270, "cadence", 270.0)


def test_a_module_that_always_degrades_is_attempted_at_most_twice_per_cycle():
    attempts = play("degraded", range(0, 1300, 60))

    assert [a[0] for a in attempts[:4]] == [0, 60, 300, 360]
    cycles = [a for a in attempts if a[1] != "retry"]
    for start in cycles:
        in_cycle = [a for a in attempts if a[2] == start[2]]
        assert len(in_cycle) <= 2, (
            in_cycle
        )  # one non-retry attempt and at most one retry


def test_a_module_that_succeeds_runs_once_per_cadence():
    attempts = play("success", range(0, 1000, 60))

    assert [a[0] for a in attempts] == [0, 300, 600, 900]
    assert {a[1] for a in attempts} == {"absent", "cadence"}


# --- the tick lock ------------------------------------------------------------------------------------


def test_a_second_tick_lock_on_the_same_key_raises_tick_busy_at_once(tmp_path):
    with schedule.tick_lock("abc", tmp_path):
        began = time.monotonic()
        with pytest.raises(schedule.TickBusy):
            with schedule.tick_lock("abc", tmp_path):
                pass
        assert time.monotonic() - began < 0.5  # it never waits


def test_a_flock_error_that_is_not_contention_is_not_tick_busy(tmp_path, monkeypatch):
    import fcntl

    def refuse(fd, operation):
        raise OSError(errno.ENOLCK, "No locks available")

    monkeypatch.setattr(fcntl, "flock", refuse)

    with pytest.raises(OSError) as raised:
        with schedule.tick_lock("abc", tmp_path):
            pass

    assert not isinstance(raised.value, schedule.TickBusy)
    assert raised.value.errno == errno.ENOLCK


def test_the_lock_is_free_again_after_the_first_holder_leaves(tmp_path):
    with schedule.tick_lock("abc", tmp_path):
        pass

    with schedule.tick_lock("abc", tmp_path):
        pass


def test_the_lock_is_released_when_the_body_raises(tmp_path):
    with pytest.raises(RuntimeError):
        with schedule.tick_lock("abc", tmp_path):
            raise RuntimeError("boom")

    with schedule.tick_lock("abc", tmp_path):
        pass


def test_two_keys_do_not_block_each_other(tmp_path):
    with schedule.tick_lock("one", tmp_path), schedule.tick_lock("two", tmp_path):
        pass


def test_the_lock_path_is_under_the_engine_folder_and_is_not_latest_json(tmp_path):
    with schedule.tick_lock("abc", tmp_path) as fd:
        path = tmp_path / "superclaude" / "engine" / "abc" / "tick.lock"
        assert path.is_file() and os.fstat(fd).st_ino == path.stat().st_ino
    assert path.name == "tick.lock" and path.name != "latest.json"


@pytest.mark.parametrize("umask", [0o022, 0o000])
def test_the_lock_file_is_0600_in_0700_folders_and_the_umask_is_unchanged(
    tmp_path, umask
):
    before = os.umask(umask)
    try:
        with schedule.tick_lock("abc", tmp_path):
            during = os.umask(umask)  # the body runs with the caller's umask
        after = os.umask(umask)
    finally:
        os.umask(before)

    assert during == after == umask
    path = tmp_path / "superclaude" / "engine" / "abc" / "tick.lock"
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    assert stat.S_IMODE(path.parent.stat().st_mode) == 0o700
    assert stat.S_IMODE(path.parent.parent.stat().st_mode) == 0o700


def test_a_symlink_at_the_lock_path_is_refused_and_is_not_tick_busy(tmp_path):
    folder = tmp_path / "superclaude" / "engine" / "abc"
    folder.mkdir(parents=True)
    target = tmp_path / "elsewhere"
    target.write_text("x")
    (folder / "tick.lock").symlink_to(target)

    with pytest.raises(OSError) as caught:
        with schedule.tick_lock("abc", tmp_path):
            pass

    assert not isinstance(caught.value, schedule.TickBusy)
    assert target.read_text() == "x"
