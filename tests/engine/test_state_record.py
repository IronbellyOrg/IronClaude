"""The per-module state record: reader, writer, modes and the attempt rules (issue 1210, Task 11)."""

from __future__ import annotations

import dataclasses
import json
import os
import stat
from datetime import datetime, timezone

import pytest

from superclaude.cli.engine import state
from superclaude.cli.engine.state import ModuleState

T0 = "2026-12-11T12:00:00Z"
T1 = "2026-12-11T12:05:00Z"


def record(**changes) -> ModuleState:
    base = ModuleState(
        module_id="sweep",
        root_key="k" * 64,
        attempt_id="a1",
        started_at=T0,
        cycle_started_at=T0,
        status="success",
        finished_at=T1,
        last_success_at=T1,
        last_complete_scan_at=T1,
    )
    return dataclasses.replace(base, **changes)


def write_raw(path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data if isinstance(data, str) else json.dumps(data))


def as_dict(**changes) -> dict:
    data = dataclasses.asdict(record())
    data.update(changes)
    return data


# --- a good record reads back --------------------------------------------------------------


def test_a_written_record_reads_back_equal(tmp_path):
    path = tmp_path / "sweep" / "state.json"
    state.write_module_state(path, record())

    assert state.read_module_state(path) == (record(), "")


def test_a_missing_file_is_absent_with_a_problem(tmp_path):
    assert state.read_module_state(tmp_path / "nope.json") == (None, "no state file")


# --- every unusable case returns (None, problem) and none raises -----------------------------

BAD_FILES = {
    "not json": "{not json",
    "empty file": "",
    "a list": "[1, 2]",
    "a number": "5",
    "deeply nested": "[" * 100000 + "]" * 100000,
    "no schema_version": {k: v for k, v in as_dict().items() if k != "schema_version"},
    "unknown schema_version": as_dict(schema_version=2),
    "boolean schema_version": as_dict(schema_version=True),
    "string schema_version": as_dict(schema_version="1"),
    "status outside the five": as_dict(status="done"),
    "no status": {k: v for k, v in as_dict().items() if k != "status"},
    "retry flag not a boolean": as_dict(last_attempt_was_retry="yes"),
    "retry flag 1": as_dict(last_attempt_was_retry=1),
    "started_at missing": {k: v for k, v in as_dict().items() if k != "started_at"},
    "started_at unparsable": as_dict(started_at="yesterday"),
    "started_at not a string": as_dict(started_at=5),
    "cycle_started_at missing": {
        k: v for k, v in as_dict().items() if k != "cycle_started_at"
    },
    "cycle_started_at unparsable": as_dict(cycle_started_at="2026-12-11"),
    "last_success_at unparsable": as_dict(last_success_at="soon"),
    "last_success_at not null or a string": as_dict(last_success_at=0),
    "last_complete_scan_at unparsable": as_dict(last_complete_scan_at="x"),
    "finished_at unparsable": as_dict(finished_at="x"),
    "failure_count boolean": as_dict(failure_count=True),
    "failure_count negative": as_dict(failure_count=-1),
    "reason_code raw text": as_dict(reason_code="Traceback (most recent call last)"),
    "reason_code too long": as_dict(reason_code="a" * 65),
    "module_id not a string": as_dict(module_id=3),
    "attempt_id empty": as_dict(attempt_id=""),
    "degraded_since unparsable": as_dict(degraded_since="x"),
}


@pytest.mark.parametrize("name", list(BAD_FILES))
def test_an_unusable_file_returns_none_and_a_problem(tmp_path, name):
    path = tmp_path / "state.json"
    write_raw(path, BAD_FILES[name])

    got, problem = state.read_module_state(path)

    assert got is None and problem, name


def test_an_unreadable_file_returns_none_and_a_problem(tmp_path):
    path = tmp_path / "state.json"
    path.mkdir()  # a folder where the file should be

    got, problem = state.read_module_state(path)

    assert got is None and "unreadable" in problem


def test_a_file_that_is_not_utf8_returns_none_and_a_problem(tmp_path):
    path = tmp_path / "state.json"
    path.write_bytes(b"\xff\xfe\x00bad")

    got, problem = state.read_module_state(path)

    assert got is None and problem


def test_the_writer_refuses_a_record_the_reader_would_refuse(tmp_path):
    path = tmp_path / "state.json"

    with pytest.raises(ValueError):
        state.write_module_state(path, record(status="done"))

    assert not path.exists()


# --- the write is atomic ----------------------------------------------------------------------


def test_a_failed_replace_leaves_the_old_record_whole_and_no_temp_file(
    tmp_path, monkeypatch
):
    path = tmp_path / "sweep" / "state.json"
    state.write_module_state(path, record(attempt_id="old"))

    def refuse(src, dst):
        raise OSError("replace failed")

    monkeypatch.setattr(state.os, "replace", refuse)
    with pytest.raises(OSError):
        state.write_module_state(path, record(attempt_id="new"))
    monkeypatch.undo()

    assert state.read_module_state(path)[0].attempt_id == "old"
    assert [p.name for p in path.parent.iterdir()] == ["state.json"]


# --- the key and the path ----------------------------------------------------------------------


def test_two_roots_with_different_paths_get_different_keys(tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir()
    b.mkdir()

    assert state.root_key(a) != state.root_key(b)
    assert state.root_key(a) == state.root_key(
        a / ".." / "a"
    )  # the resolved path counts
    assert len(state.root_key(a)) == 64


def test_the_state_path_is_under_the_engine_folder_of_the_root(tmp_path):
    key = state.root_key(tmp_path)

    path = state.module_state_path(key, "sweep", state_home=tmp_path / "xdg")

    assert (
        path
        == tmp_path / "xdg" / "superclaude" / "engine" / key / "sweep" / "state.json"
    )


# --- modes -----------------------------------------------------------------------------------------


def mode(path) -> int:
    return stat.S_IMODE(os.stat(path).st_mode)


@pytest.mark.parametrize("umask", [0o022, 0o000])
def test_the_file_is_0600_in_0700_folders_whatever_the_umask(tmp_path, umask):
    key = state.root_key(tmp_path)
    path = state.module_state_path(key, "sweep", state_home=tmp_path / "xdg")
    before = os.umask(umask)
    try:
        state.write_module_state(path, record())
        after = os.umask(umask)  # reads the umask that is set now
    finally:
        os.umask(before)

    assert after == umask  # the process umask is the same after the write
    assert mode(path) == 0o600
    assert mode(path.parent) == 0o700  # <module>
    assert mode(path.parent.parent) == 0o700  # <root-key>
    assert mode(path.parent.parent.parent) == 0o700  # engine


def test_private_umask_restores_the_old_value_even_after_an_error():
    before = os.umask(0o027)
    try:
        with pytest.raises(RuntimeError):
            with state.private_umask():
                assert os.umask(0o077) == 0o077
                raise RuntimeError("boom")
        assert os.umask(0o027) == 0o027
    finally:
        os.umask(before)


# --- the attempt rules (N1) ------------------------------------------------------------------------


def test_the_running_record_copies_the_stamps_and_the_failure_count_unchanged():
    previous = record(status="failed", failure_count=2)

    running = state.start_attempt(
        previous,
        module_id="sweep",
        key=previous.root_key,
        attempt_id="a2",
        started_at="2026-12-11T12:10:00Z",
        retry=False,
    )

    assert running.status == "running"
    assert running.last_success_at == previous.last_success_at
    assert running.last_complete_scan_at == previous.last_complete_scan_at
    assert running.failure_count == 2
    assert running.last_attempt_was_retry is False


def test_a_non_retry_attempt_starts_a_cycle_and_a_retry_keeps_the_cycle_start():
    previous = record(status="failed", cycle_started_at=T0)
    args = dict(
        module_id="sweep", key=previous.root_key, attempt_id="a2", started_at=T1
    )

    fresh = state.start_attempt(previous, retry=False, **args)
    retry = state.start_attempt(previous, retry=True, **args)

    assert fresh.cycle_started_at == T1 and fresh.last_attempt_was_retry is False
    assert retry.cycle_started_at == T0 and retry.last_attempt_was_retry is True


def test_the_first_attempt_has_no_stamps_and_a_zero_count():
    running = state.start_attempt(
        None,
        module_id="sweep",
        key="k" * 64,
        attempt_id="a1",
        started_at=T0,
        retry=False,
    )

    assert (running.last_success_at, running.last_complete_scan_at) == (None, None)
    assert running.failure_count == 0


def test_a_leftover_running_becomes_interrupted_keeping_the_stamps_and_adding_one():
    leftover = record(status="running", failure_count=1, finished_at=None)
    now = datetime(2026, 12, 11, 13, 0, 0, tzinfo=timezone.utc)

    rewritten = state.interrupt_leftover(leftover, now)

    assert rewritten.status == "interrupted"
    assert rewritten.failure_count == 2
    assert rewritten.last_success_at == leftover.last_success_at
    assert rewritten.last_complete_scan_at == leftover.last_complete_scan_at
    assert rewritten.finished_at == "2026-12-11T13:00:00Z"
    assert rewritten.reason_code == "interrupted"


@pytest.mark.parametrize("status", ["success", "degraded", "failed", "interrupted"])
def test_a_record_that_is_not_running_is_left_alone(status):
    now = datetime(2026, 12, 11, 13, 0, 0, tzinfo=timezone.utc)

    assert state.interrupt_leftover(record(status=status), now) == record(status=status)
    assert state.interrupt_leftover(None, now) is None


def test_the_two_stamps_and_the_failure_count_survive_a_running_then_interrupted_pair():
    previous = record(status="degraded", failure_count=3)
    running = state.start_attempt(
        previous, module_id="sweep", key=previous.root_key, attempt_id="a2",
        started_at=T1, retry=True,
    )  # fmt: skip
    interrupted = state.interrupt_leftover(
        running, datetime(2026, 12, 11, 12, 6, 0, tzinfo=timezone.utc)
    )

    assert interrupted.last_success_at == previous.last_success_at
    assert interrupted.last_complete_scan_at == previous.last_complete_scan_at
    assert interrupted.failure_count == 4


# --- how long a module has been degraded (issue 1735) --------------------------------------


def attempt(previous, status, reason, minute):
    """One whole attempt that ends ``status`` at 13:``minute``."""
    running = state.start_attempt(
        previous, module_id="sweep", key="k" * 64, attempt_id="a",
        started_at=T0, retry=False,
    )  # fmt: skip
    now = datetime(2026, 12, 11, 13, minute, tzinfo=timezone.utc)
    return state.finish_attempt(running, status, reason, now)


def test_degraded_since_is_the_first_degraded_end_until_a_success():
    first = attempt(None, "degraded", "run_mismatch", 0)
    second = attempt(first, "degraded", "send_refused", 5)
    failed = attempt(second, "failed", "crashed", 10)
    ok = attempt(failed, "success", None, 15)
    again = attempt(ok, "degraded", "run_mismatch", 20)

    since = "2026-12-11T13:00:00Z"
    assert [first.degraded_since, second.degraded_since, failed.degraded_since] == [
        since
    ] * 3
    assert ok.degraded_since is None
    assert again.degraded_since == "2026-12-11T13:20:00Z"


@pytest.mark.parametrize("since", [None, T0])
def test_a_running_failed_or_interrupted_attempt_keeps_degraded_since(since):
    previous = record(degraded_since=since)
    now = datetime(2026, 12, 11, 14, 0, tzinfo=timezone.utc)

    running = state.start_attempt(
        previous, module_id="sweep", key=previous.root_key, attempt_id="a2",
        started_at=T1, retry=False,
    )  # fmt: skip

    assert running.degraded_since == since
    assert state.interrupt_leftover(running, now).degraded_since == since
    failed = state.finish_attempt(running, "failed", "crashed", now)
    assert failed.degraded_since == since


def test_a_record_written_before_degraded_since_reads_as_before(tmp_path):
    path = tmp_path / "state.json"
    write_raw(path, {k: v for k, v in as_dict().items() if k != "degraded_since"})

    assert state.read_module_state(path) == (record(), "")


# --- the state base is always an absolute path (issue 1330) ---------------------------------


def test_an_explicit_relative_state_home_gives_an_absolute_base(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    assert state.state_base("rel") == tmp_path / "rel"


def test_a_relative_xdg_state_home_gives_an_absolute_base(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("XDG_STATE_HOME", "rel")

    assert state.state_base() == tmp_path / "rel"


def test_the_default_home_gives_an_absolute_base(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.delenv("XDG_STATE_HOME", raising=False)

    assert state.state_base() == tmp_path / ".local" / "state"


def test_an_explicit_state_home_wins_over_xdg_state_home(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))

    assert state.state_base(tmp_path / "mine") == tmp_path / "mine"


def test_empty_values_fall_through_to_the_next_source(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
    assert state.state_base("") == tmp_path / "xdg"

    monkeypatch.setenv("XDG_STATE_HOME", "")
    assert state.state_base("") == tmp_path / ".local" / "state"


def test_the_engine_folder_is_under_the_state_base(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    assert (
        state.engine_dir("k", "rel")
        == state.state_base("rel") / "superclaude" / "engine" / "k"
    )
