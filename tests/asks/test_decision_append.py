"""The locked, idempotent append of the decision ledger (issue 989, Task 2).

Every test writes under ``tmp_path``; the ``source`` fixture asserts it (M-7).
"""

from __future__ import annotations

import errno
import inspect
import json
import multiprocessing
from pathlib import Path

import pytest

from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks.decision_record import (
    Problem,
    build_event_id,
    evidence_ref,
    validate_line,
)
from superclaude.cli.asks.decision_store import LOCK_NAME, append
from superclaude.cli.asks.store import payload_hash
from superclaude.cli.engine import state
from superclaude.cli.engine.state import locked

AT = "2026-12-17T19:10:05Z"
LATER = "2026-12-17T19:11:00Z"
BY = "engine:asks"
ASK = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
TRANSCRIPT = "/home/coder/.claude/projects/-x/0b7e3a91.jsonl"


@pytest.fixture
def source(tmp_path: Path) -> Path:
    path = tmp_path / "worktree" / ".dev" / "decisions" / "issue-989.jsonl"
    assert (
        tmp_path.resolve() in path.resolve().parents
    )  # every writable root is temporary
    return path


def asked(n: int = 0, question: str = "Which branch should the fix target?", **over):
    ask_id = f"ask1:6f1c2d40:rec:00000000-0000-4000-8000-{n:012d}#0"
    fields = {
        "kind": "marker",
        "question": question,
        "options": [],
    }
    event = {
        "event": "asked",
        "event_id": build_event_id("asked", ask_id=ask_id),
        "ask_id": ask_id,
        "code": f"q-{n:06x}",
        "worktree": "issue-989",
        "session": "6f1c2d40",
        "run": None,
        "dispatch": None,
        **fields,
        "payload_hash": payload_hash(fields),
        "asked_at": AT,
    }
    event.update(over)
    return event


def answered(
    answer: str = "approved", record: str = "d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70"
):
    evidence = {"record_uuid": record, "transcript": TRANSCRIPT}
    return {
        "event": "answered",
        "event_id": build_event_id("answered", ask_id=ASK, ref=evidence_ref(evidence)),
        "ask_id": ASK,
        "answer": answer,
        "channel": "chat",
        "evidence_at": AT,
        "match": "bound_code",
        "payload_hash": "a" * 64,
        "evidence": evidence,
    }


def lines_of(path: Path) -> list[dict]:
    data = path.read_bytes()
    assert data == b"" or data.endswith(b"\n")
    out = []
    for raw in data.splitlines():
        checked = validate_line(raw)
        assert not isinstance(checked, Problem), (raw, checked)
        out.append(checked)
    return out


def test_first_append_creates_one_valid_line(source):
    result = append(source, asked(0, at=AT), by=BY)
    assert result.status == "appended" and result.ok and not result.retryable
    assert result.offset == 0
    [event] = lines_of(source)
    assert event == result.event
    assert (event["v"], event["at"], event["by"]) == (1, AT, BY)
    assert list(event)[:6] == ["v", "event", "event_id", "ask_id", "at", "by"]
    second = append(source, asked(1, at=AT), by=BY)
    assert second.offset == len(source.read_bytes().splitlines(keepends=True)[0])


def test_a_duplicate_adds_zero_lines_and_returns_the_original(source):
    first = append(source, asked(0, at=AT), by=BY)
    before = source.read_bytes()
    again = append(source, asked(0, at=LATER), by=BY)  # same body, another time
    assert again.status == "duplicate" and again.ok
    assert again.event == first.event and again.event["at"] == AT
    assert again.offset == first.offset == 0
    assert source.read_bytes() == before


def test_a_repeated_observation_of_one_ask_writes_one_line(source):
    for _ in range(
        3
    ):  # three ticks that see the same ask; ``at`` is the clock each time
        append(source, asked(7), by=BY)
    assert len(lines_of(source)) == 1


def test_event_conflict_is_refused_and_recorded_once(source):
    append(
        source,
        answered(
            "approved",
        ),
        by="coordinator:x",
    )
    bad = answered("approved with changes")
    result = append(source, bad | {"at": LATER}, by="coordinator:x")
    assert (result.status, result.reason) == ("refused", "event_conflict")
    original, flag = lines_of(source)
    assert original["answer"] == "approved"
    assert flag["event"] == "flagged" and flag["reason"] == "event_conflict"
    assert flag["event_id"] == (
        f"flagged:event_conflict:{ASK}:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70"
    )
    assert flag["refused"]["answer"] == "approved with changes"
    assert flag["candidates"] == [ASK] and flag["ask_id"] == ASK
    settled = source.read_bytes()
    again = append(source, bad | {"at": "2026-12-17T19:12:00Z"}, by="coordinator:x")
    assert again.reason == "event_conflict"
    assert (
        source.read_bytes() == settled
    )  # history is never overwritten, the flag is not repeated


def test_a_changed_asked_payload_is_a_payload_conflict(source):
    append(source, asked(0, at=AT), by=BY)
    revised = asked(0, "Approve the revised plan?", at=LATER)
    result = append(source, revised, by=BY)
    assert (result.status, result.reason) == ("refused", "payload_conflict")
    original, flag = lines_of(source)
    assert original["question"] == "Which branch should the fix target?"
    assert flag["reason"] == "payload_conflict"
    assert flag["event_id"] == (
        f"flagged:payload_conflict:{revised['ask_id']}:{revised['payload_hash']}"
    )
    assert flag["refused"]["question"] == "Approve the revised plan?"


def test_exact_unicode_and_newlines_round_trip(source):
    question = 'é\nü\r\n\u2028 \U0001f600 "quoted" \\ back'
    append(source, asked(0, question, at=AT), by=BY)
    raw = source.read_bytes()
    assert raw.count(b"\n") == 1  # the embedded newlines are JSON escapes
    assert lines_of(source)[0]["question"] == question


def test_an_invalid_event_is_refused_before_anything_is_created(source):
    broken = asked(0, at=AT)
    del broken["question"]
    result = append(source, broken, by=BY)
    assert (result.status, result.reason) == ("refused", "invalid_event")
    assert result.detail == "missing_field:question"
    assert not source.exists() and not source.parent.exists()


def test_a_source_holding_a_newer_version_is_refused_byte_identical(source):
    source.parent.mkdir(parents=True)
    source.write_bytes(b'{"v":2,"event":"future","event_id":"f:1"}\n')
    before = source.read_bytes()
    result = append(source, asked(0, at=AT), by=BY)
    assert (result.status, result.reason) == ("refused", "newer_version")
    assert source.read_bytes() == before


def test_a_torn_tail_gets_lf_then_a_flag_naming_its_offset_then_the_event(source):
    first = append(source, asked(0, at=AT), by=BY)
    head = source.read_bytes()
    fragment = b'{"v":1,"event":"asked","event_i'
    with open(source, "ab") as handle:
        handle.write(fragment)
    result = append(source, asked(1, at=LATER), by=BY)
    assert result.status == "appended"
    data = source.read_bytes()
    assert data.startswith(head + fragment + b"\n")  # no existing byte was changed
    rest = data[len(head) + len(fragment) + 1 :].splitlines()
    assert len(rest) == 2 and data.endswith(b"\n")
    flag, event = (validate_line(raw) for raw in rest)
    assert flag["event"] == "flagged" and flag["reason"] == "torn_tail"
    assert flag["offset"] == len(head) and flag["ask_id"] is None
    assert flag["event_id"] == f"flagged:torn_tail:{source.name}:{len(head)}"
    assert event == result.event and result.offset == data.index(rest[1])
    assert first.offset == 0
    # The fragment is now one bad line that the flag covers; a retry adds nothing more.
    assert append(source, asked(1, at=LATER), by=BY).status == "duplicate"
    assert source.read_bytes() == data


def test_a_one_line_file_without_lf_is_a_torn_tail_at_offset_zero(source):
    source.parent.mkdir(parents=True)
    source.write_bytes(b'{"v":1,"eve')
    append(source, asked(0, at=AT), by=BY)
    flag_raw, _event_raw = source.read_bytes().split(b"\n")[1:3]
    flag = validate_line(flag_raw)
    assert flag["reason"] == "torn_tail" and flag["offset"] == 0
    assert source.read_bytes().startswith(b'{"v":1,"eve\n')


def test_a_malformed_terminated_line_gets_no_flag_and_appends_still_work(source):
    other = source.with_name("other.jsonl")
    assert append(other, asked(9, at=AT), by=BY).ok
    # first line malformed, an interior line malformed, the file ends in LF
    source.write_bytes(b"not json at all\n" + other.read_bytes() + b"{bad\n")
    before = source.read_bytes()
    result = append(source, asked(0, at=AT), by=BY)
    assert result.status == "appended"
    data = source.read_bytes()
    assert data.startswith(before)
    tail = data[len(before) :]
    assert tail.count(b"\n") == 1  # exactly the event: no torn_tail flag, no other line
    assert validate_line(tail)["event"] == "asked"


def test_a_short_write_is_completed(source, monkeypatch):
    real = ds._write
    calls = []

    def short(fd, data):
        calls.append(len(data))
        return real(fd, bytes(data[:5]))

    monkeypatch.setattr(ds, "_write", short)
    result = append(source, asked(0, at=AT), by=BY)
    assert result.status == "appended" and len(calls) > 3
    assert lines_of(source) == [result.event]


def test_an_fsync_failure_is_not_acknowledged(source, monkeypatch):
    def boom(fd):
        raise OSError(errno.EIO, "disk gone")

    monkeypatch.setattr(ds, "_fsync", boom)
    result = append(source, asked(0, at=AT), by=BY)
    assert (result.status, result.reason) == ("refused", "io_error")
    assert result.retryable and not result.ok and result.event is None
    monkeypatch.undo()
    # The retry finds the bytes the failed attempt wrote: one line, never two.
    assert append(source, asked(0, at=AT), by=BY).status == "duplicate"
    assert len(lines_of(source)) == 1


def test_a_duplicate_is_acknowledged_only_after_an_fsync(source, monkeypatch):
    assert append(source, asked(0, at=AT), by=BY).status == "appended"
    calls = []
    real = ds._fsync
    monkeypatch.setattr(ds, "_fsync", lambda fd: (calls.append(fd), real(fd))[1])
    assert append(source, asked(0, at=LATER), by=BY).status == "duplicate"
    assert len(calls) == 1  # the duplicate path syncs the bytes it acknowledges

    def boom(fd):
        raise OSError(errno.EIO, "disk gone")

    monkeypatch.setattr(ds, "_fsync", boom)
    retry = append(source, asked(0, at=LATER), by=BY)
    assert (retry.status, retry.reason) == ("refused", "io_error") and not retry.ok
    assert len(lines_of(source)) == 1


def test_a_lock_held_past_the_wait_returns_lock_timeout_unacknowledged(source):
    assert state.LOCK_TIMEOUT_SECONDS == 10
    assert inspect.signature(append).parameters["lock_timeout"].default == 10
    source.parent.mkdir(parents=True)
    with locked(source, lock_name=LOCK_NAME):
        result = append(source, asked(0, at=AT), by=BY, lock_timeout=0.2)
    assert (result.status, result.reason) == ("refused", "lock_timeout")
    assert result.retryable and not result.ok
    assert not source.exists()  # nothing was acknowledged or written
    assert append(source, asked(0, at=AT), by=BY).status == "appended"


def _worker(path: str, start, mine: int, shared: int) -> None:
    start.wait()
    source = Path(path)
    for i in range(mine):  # distinct events of this process
        assert append(source, asked(1000 * (mine + 1) + i, at=AT), by=BY).ok
    for i in range(shared):  # the same events from both processes
        assert append(source, asked(i, at=AT), by=BY).ok


def test_two_processes_appending_at_once_lose_no_line(source):
    ctx = multiprocessing.get_context("fork")
    start = ctx.Event()
    procs = [
        ctx.Process(target=_worker, args=(str(source), start, n, 10)) for n in (30, 40)
    ]
    for proc in procs:
        proc.start()
    start.set()
    for proc in procs:
        proc.join(60)
        assert proc.exitcode == 0
    events = lines_of(source)
    ids = [event["event_id"] for event in events]
    assert (
        len(ids) == len(set(ids)) == 30 + 40 + 10
    )  # nothing lost, the shared ten once


def mountinfo(tmp_path: Path, fs: str) -> str:
    here = tmp_path.resolve()
    path = tmp_path / "mountinfo"
    path.write_text(
        "22 1 8:1 / / rw,relatime - ext4 /dev/sda1 rw\n"
        f"40 22 0:30 / {here} rw - {fs} server:/export rw\n"
    )
    return str(path)


def test_a_source_on_a_network_filesystem_is_refused(source, tmp_path, monkeypatch):
    monkeypatch.setattr(ds, "_MOUNTINFO", mountinfo(tmp_path, "nfs4"))
    result = append(source, asked(0, at=AT), by=BY)
    assert (result.status, result.reason) == ("refused", "not_local_disk")
    assert not source.exists() and not source.parent.exists()


def test_local_and_unreadable_mountinfo_both_count_as_local(
    source, tmp_path, monkeypatch
):
    monkeypatch.setattr(ds, "_MOUNTINFO", mountinfo(tmp_path, "ext4"))
    assert append(source, asked(0, at=AT), by=BY).status == "appended"
    monkeypatch.setattr(ds, "_MOUNTINFO", str(tmp_path / "missing"))
    assert append(source, asked(1, at=AT), by=BY).status == "appended"
    assert len(lines_of(source)) == 2


def test_the_flag_lines_are_valid_json_of_one_line_each(source):
    append(source, answered(), by="coordinator:x")
    append(source, answered("other"), by="coordinator:x")
    for raw in source.read_bytes().splitlines():
        assert b"\n" not in raw and isinstance(json.loads(raw), dict)
