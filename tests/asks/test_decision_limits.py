"""Exact size limits, file modes and symlink refusal of the decision append (issue 989, Task 2).

Every test writes under ``tmp_path``; the ``source`` fixture asserts it (M-7).
"""

from __future__ import annotations

import hashlib
import json
import os
import stat
from pathlib import Path

import pytest

from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks.decision_record import (
    MAX_EVENT_BYTES,
    MAX_SOURCE_BYTES,
    build_event_id,
    validate_line,
)
from superclaude.cli.asks.decision_store import append
from superclaude.cli.asks.store import payload_hash

AT = "2026-12-17T19:10:05Z"
BY = "engine:asks"


@pytest.fixture
def source(tmp_path: Path) -> Path:
    path = tmp_path / "worktree" / ".dev" / "decisions" / "issue-989.jsonl"
    assert (
        tmp_path.resolve() in path.resolve().parents
    )  # every writable root is temporary
    return path


def asked(question: str = "Which?", n: int = 0) -> dict:
    ask_id = f"ask1:6f1c2d40:rec:00000000-0000-4000-8000-{n:012d}#0"
    fields = {"kind": "marker", "question": question, "options": []}
    return {
        "v": 1,
        "event": "asked",
        "event_id": build_event_id("asked", ask_id=ask_id),
        "ask_id": ask_id,
        "at": AT,
        "by": BY,
        "code": "q-000000",
        "worktree": "issue-989",
        "session": "6f1c2d40",
        "run": None,
        "dispatch": None,
        **fields,
        "payload_hash": payload_hash(fields),
        "asked_at": AT,
    }


def encode(event: dict) -> bytes:
    return json.dumps(event, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def asked_of_size(size: int, unicode: bool, n: int = 0) -> dict:
    """An ``asked`` event whose line, without its LF, is exactly ``size`` bytes."""
    gap = size - len(encode(asked("", n)))
    # two-byte characters, one ASCII filler when the gap is odd
    question = "é" * (gap // 2) + "a" * (gap % 2) if unicode else "a" * gap
    event = asked(question, n)
    assert len(encode(event)) == size
    return event


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


@pytest.mark.parametrize("unicode", [False, True])
@pytest.mark.parametrize("delta", [-1, 0, 1])
def test_event_limit_is_exact_for_ascii_and_unicode(source, unicode, delta):
    size = MAX_EVENT_BYTES + delta
    event = asked_of_size(size, unicode)
    result = append(source, event, by=BY)
    if delta <= 0:
        assert result.status == "appended"
        assert len(source.read_bytes()) == size + 1  # the line and its LF, nothing cut
        assert validate_line(source.read_bytes()) == result.event
    else:
        assert (result.status, result.reason, result.detail) == (
            "refused",
            "oversized",
            "event",
        )
        assert not source.exists()  # never truncated, never partly written


def test_a_refused_event_leaves_an_existing_file_byte_identical(source):
    assert append(source, asked("first"), by=BY).ok
    before = source.read_bytes()
    result = append(source, asked_of_size(MAX_EVENT_BYTES + 1, True, n=1), by=BY)
    assert (result.reason, result.detail) == ("oversized", "event")
    assert source.read_bytes() == before


def pad_line(size: int) -> bytes:
    """One unknown-annotation line of exactly ``size`` bytes including its LF."""
    note = {
        "v": 1,
        "event": "note",
        "event_id": "note:x",
        "ask_id": None,
        "at": AT,
        "by": "x",
    }
    room = size - 1 - len(encode({**note, "pad": ""}))
    assert room >= 0
    return encode({**note, "pad": "é" * (room // 2) + "a" * (room % 2)}) + b"\n"


def filler(size: int) -> bytes:
    """Valid lines of at most one event each that add up to exactly ``size`` bytes."""
    parts, floor = [], 400
    while size:
        part = min(size, MAX_EVENT_BYTES)
        if 0 < size - part < floor:
            part = size - floor
        parts.append(pad_line(part))
        size -= part
    return b"".join(parts)


@pytest.mark.parametrize("delta", [-1, 0, 1])
def test_source_limit_is_exact(source, delta):
    event = asked("Which branch?")
    added = len(encode(event)) + 1
    source.parent.mkdir(parents=True)
    source.write_bytes(filler(MAX_SOURCE_BYTES - added + delta))
    assert source.stat().st_size == MAX_SOURCE_BYTES - added + delta
    before = digest(source)
    result = append(source, event, by=BY)
    if delta <= 0:  # the file ends at cap minus one, or exactly at the cap
        assert result.status == "appended"
        assert source.stat().st_size == MAX_SOURCE_BYTES + delta
    else:
        assert (result.status, result.reason, result.detail) == (
            "refused",
            "oversized",
            "source",
        )
        assert digest(source) == before  # byte-identical


def test_a_torn_tail_that_pushes_the_source_over_the_cap_writes_nothing(
    source, monkeypatch
):
    event = asked("Which branch?")
    source.parent.mkdir(parents=True)
    source.write_bytes(b"x" * 100)  # a fragment with no LF
    # Room for the fragment's LF and the event, but not for the torn_tail flag between them.
    monkeypatch.setattr(ds, "MAX_SOURCE_BYTES", 100 + 1 + len(encode(event)) + 1 + 20)
    before = source.read_bytes()
    result = append(source, event, by=BY)
    assert (result.reason, result.detail) == ("oversized", "source")
    assert source.read_bytes() == before


def test_files_are_0600_and_new_folders_0700(source):
    assert append(source, asked(), by=BY).ok
    assert stat.S_IMODE(source.stat().st_mode) == 0o600
    for folder in (source.parent, source.parent.parent):  # .dev/decisions and .dev
        assert stat.S_IMODE(folder.stat().st_mode) == 0o700
    assert stat.S_IMODE((source.parent / ds.LOCK_NAME).stat().st_mode) == 0o600


def test_a_folder_created_under_umask_0022_is_0700_and_the_umask_is_restored(source):
    old = os.umask(0o022)
    try:
        assert not source.parent.exists()
        assert append(
            source, asked(), by=BY
        ).ok  # the private umask is entered before the lock
        assert os.umask(0o022) == 0o022
    finally:
        os.umask(old)
    assert stat.S_IMODE(source.parent.stat().st_mode) == 0o700
    assert stat.S_IMODE(source.stat().st_mode) == 0o600


def test_the_umask_is_restored_when_the_append_is_refused(source):
    old = os.umask(0o022)
    try:
        assert (
            append(source, asked_of_size(MAX_EVENT_BYTES + 1, False), by=BY).reason
            == "oversized"
        )
        assert os.umask(0o022) == 0o022
    finally:
        os.umask(old)


def test_a_symlink_source_is_refused_and_its_target_untouched(source, tmp_path):
    source.parent.mkdir(parents=True)
    target = tmp_path / "elsewhere.jsonl"
    target.write_bytes(b"")
    source.symlink_to(target)
    result = append(source, asked(), by=BY)
    assert (result.status, result.reason) == ("refused", "symlink")
    assert target.read_bytes() == b""


def test_a_dangling_symlink_source_is_refused_without_creating_its_target(
    source, tmp_path
):
    source.parent.mkdir(parents=True)
    target = tmp_path / "missing.jsonl"
    source.symlink_to(target)
    assert append(source, asked(), by=BY).reason == "symlink"
    assert not target.exists()


def test_a_symlink_folder_is_refused(source, tmp_path):
    real = tmp_path / "real-folder"
    real.mkdir()
    source.parent.parent.mkdir(parents=True)
    source.parent.symlink_to(real)
    assert append(source, asked(), by=BY).reason == "symlink"
    assert list(real.iterdir()) == []
