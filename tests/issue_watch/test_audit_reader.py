"""Tests for ``AuditLog.read_tail``: the bounded, read-only audit-log tail reader.

Every expected value is worked out from the file bytes with a plain rule, never
from the reader: a window of the last ``budget`` bytes keeps the complete lines
that begin strictly after the window start (the first window byte is a look-behind
byte that cannot be told from the middle of a line), plus every line when the
window starts at byte 0. A final piece without a newline is never returned.
"""

from __future__ import annotations

import builtins
import json
import os
import random
from pathlib import Path

import pytest

from superclaude.cli.issue_watch import audit
from superclaude.cli.issue_watch.audit import STATUS_TAIL_BYTES, AuditLog

TS = "2026-12-01T10:00:00Z"
MIB = 1024 * 1024


def _cycle(i: int, exit_code: int = 0, reason: str = "cycle_complete") -> dict:
    return audit.cycle_line(
        ts=TS,
        host="test-host",
        login="owner-login",
        cycle_id=f"{i:032x}",
        dry_run=False,
        exit_code=exit_code,
        reason=reason,
        gh_calls=1,
        duration_ms=1,
    )


def _warning(i: int) -> dict:
    return audit.warning_line(
        ts=TS,
        host="test-host",
        login="owner-login",
        cycle_id=f"{i:032x}",
        dry_run=False,
        reason="clock_skew",
    )


def _raw(line: dict) -> bytes:
    return audit._encode(line)


def _ids(tail: audit.AuditTail) -> list[str]:
    return [ln["cycle_id"] for ln in tail.lines]


def _id(i: int) -> str:
    return f"{i:032x}"


class _Counting:
    """A real binary file that counts the bytes read through ``read``."""

    def __init__(self, real, name: str, log: dict[str, int]) -> None:
        self._real = real
        self._name = name
        self._log = log

    def read(self, n: int = -1) -> bytes:
        data = self._real.read(n)
        self._log[self._name] += len(data)
        return data

    def seek(self, *args):
        return self._real.seek(*args)

    def fileno(self) -> int:
        return self._real.fileno()

    def __enter__(self):
        return self

    def __exit__(self, *exc) -> None:
        self._real.close()


def _wrap_open(
    monkeypatch: pytest.MonkeyPatch, fail: dict[str, Exception] | None = None
) -> dict[str, int]:
    """Wrap ``open`` in the ``audit`` module namespace.

    The returned dict has one key per basename that was opened, holding the bytes
    read from it. A name in ``fail`` raises the given exception on open.
    """
    log: dict[str, int] = {}
    real_open = builtins.open

    def fake(path, mode="r", *args, **kwargs):
        name = Path(path).name
        if fail and name in fail:
            raise fail[name]
        real = real_open(path, mode, *args, **kwargs)  # a missing file raises here
        log.setdefault(name, 0)
        return _Counting(real, name, log)

    monkeypatch.setattr(audit, "open", fake, raising=False)
    return log


def _expected_ids(offsets: list[tuple[int, int]], size: int, budget: int) -> list[int]:
    """Indexes of the lines a window of ``budget`` bytes over ``size`` returns.

    ``offsets`` holds (begin, end) of every newline-terminated line.
    """
    start = max(0, size - budget)
    return [
        k
        for k, (begin, end) in enumerate(offsets)
        if end <= size and (start == 0 or begin > start)
    ]


def _offsets(lines: list[bytes]) -> list[tuple[int, int]]:
    out, pos = [], 0
    for chunk in lines:
        out.append((pos, pos + len(chunk)))
        pos += len(chunk)
    return out


def test_status_tail_bytes_is_below_the_rotation_size():
    assert STATUS_TAIL_BYTES == 256 * 1024
    assert STATUS_TAIL_BYTES < audit.ROTATE_BYTES


def test_ten_mib_log_reads_at_most_the_budget_in_total(tmp_path, monkeypatch):
    template = _raw(_cycle(0))
    length = len(template)
    total = 10 * MIB // length + 1
    path = tmp_path / "audit.jsonl"
    with open(path, "wb") as handle:
        for i in range(total):
            handle.write(template.replace(_id(0).encode(), _id(i).encode()))
    size = path.stat().st_size
    assert size >= 10 * MIB
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_tail()

    start = size - STATUS_TAIL_BYTES
    first = next(i for i in range(total) if i * length > start)
    assert _ids(tail) == [_id(i) for i in range(first, total)]
    assert opened == {"audit.jsonl": STATUS_TAIL_BYTES}
    assert tail.files_read == ("audit.jsonl",)
    assert tail.exhausted is True
    assert tail.skipped == 0
    assert tail.read_error is None


def test_torn_final_line_is_not_returned_and_not_counted(tmp_path):
    good = _raw(_cycle(1)) + _raw(_cycle(2))
    torn = _raw(_cycle(3))[:-7]
    (tmp_path / "audit.jsonl").write_bytes(good + torn)

    tail = AuditLog(tmp_path).read_tail()

    assert _ids(tail) == [_id(1), _id(2)]
    assert tail.skipped == 0
    assert tail.files_read == ("audit.jsonl",)
    assert tail.exhausted is False
    assert tail.torn is True  # the torn line is visible without being counted


def test_torn_is_false_for_a_clean_ending_with_a_cut_first_fragment(tmp_path):
    (tmp_path / "audit.jsonl").write_bytes(A + B + C)

    tail = AuditLog(tmp_path).read_tail(budget_bytes=len(C) + 5)  # starts mid-line

    assert [ln["kind"] for ln in tail.lines] == ["c"]
    assert tail.skipped == 0
    assert tail.files_read == ("audit.jsonl",)
    assert tail.exhausted is True
    assert tail.torn is False


def test_a_torn_only_file_within_the_budget_is_read_and_reports_torn(tmp_path):
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1))[:-7])

    tail = AuditLog(tmp_path).read_tail()

    assert tail.lines == ()
    assert tail.skipped == 0
    assert tail.files_read == ("audit.jsonl",)  # bytes were read: not "no evidence"
    assert tail.exhausted is False
    assert tail.torn is True


def test_a_torn_end_of_the_older_file_reports_torn_with_a_valid_current_file(
    tmp_path,
):
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2))[:-7])
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(3)))

    tail = AuditLog(tmp_path).read_tail()

    assert _ids(tail) == [_id(1), _id(3)]
    assert tail.skipped == 0
    assert tail.files_read == ("audit.jsonl.1", "audit.jsonl")
    assert tail.exhausted is False
    assert tail.torn is True


def test_a_torn_older_file_that_is_never_opened_does_not_report_torn(
    tmp_path, monkeypatch
):
    big = b"".join(_raw(_cycle(i)) for i in range(40))
    (tmp_path / "audit.jsonl").write_bytes(big)
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(900))[:-7])
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_tail(budget_bytes=len(big) // 2)

    assert set(opened) == {"audit.jsonl"}  # the older file was not read
    assert tail.skipped == 0
    assert tail.files_read == ("audit.jsonl",)
    assert tail.exhausted is True
    assert tail.torn is False


def test_a_budget_window_with_no_newline_at_all_reports_torn(tmp_path):
    # An unterminated long final line: the last 50 bytes hold no newline.
    (tmp_path / "audit.jsonl").write_bytes(A + b'{"kind":"a","pad":"' + b"x" * 300)

    tail = AuditLog(tmp_path).read_tail(budget_bytes=50)

    assert tail.lines == ()
    assert tail.skipped == 0
    assert tail.files_read == ("audit.jsonl",)
    assert tail.exhausted is True
    assert tail.torn is True  # decided on the bytes read, before the strip empties them


def test_torn_is_false_when_the_file_is_missing_or_the_first_file_is_unreadable(
    tmp_path, monkeypatch
):
    missing = AuditLog(tmp_path).read_tail()
    assert missing == audit.AuditTail((), 0, (), False, None)
    assert missing.torn is False

    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)))
    _wrap_open(monkeypatch, fail={"audit.jsonl": PermissionError("denied")})
    tail = AuditLog(tmp_path).read_tail()
    assert tail.lines == ()
    assert tail.skipped == 0
    assert tail.files_read == ()
    assert tail.exhausted is False
    assert tail.read_error == "audit_unreadable"
    assert tail.torn is False


@pytest.mark.parametrize(
    "junk",
    [
        b"not json at all",
        b"\xff\xfe\xc3\x28 non-ascii",
        b"[]",
        b'"x"',
        b"\x00" * 40,
        b"",
        b'{"kind": 5}',
        b'{"no_kind": true}',
        b"[" * 20_000 + b"]" * 20_000,
    ],
)
def test_damaged_complete_lines_are_counted_and_raise_nothing(tmp_path, junk):
    content = _raw(_cycle(1)) + junk + b"\n" + _raw(_cycle(2))
    (tmp_path / "audit.jsonl").write_bytes(content)

    tail = AuditLog(tmp_path).read_tail()

    assert _ids(tail) == [_id(1), _id(2)]
    assert tail.skipped == 1
    assert tail.read_error is None


def test_every_kind_is_returned(tmp_path):
    lines = [_cycle(1), _warning(2), _cycle(3, 3, "gh_timeout")]
    (tmp_path / "audit.jsonl").write_bytes(b"".join(_raw(ln) for ln in lines))

    tail = AuditLog(tmp_path).read_tail()

    assert [ln["kind"] for ln in tail.lines] == ["cycle", "warning", "cycle"]


A, B, C = b'{"kind":"a"}\n', b'{"kind":"b"}\n', b'{"kind":"c"}\n'


@pytest.mark.parametrize(
    ("content", "budget", "kinds", "start_byte_is_newline"),
    [
        # The window starts exactly at the newline that ends line a.
        (A + B, len(B) + 1, ["b"], True),
        # The window starts in the middle of line b.
        (A + B + C, len(C) + 5, ["c"], False),
        # The window holds no newline at all (one line longer than the budget).
        (b'{"kind":"a","pad":"' + b"x" * 300 + b'"}\n', 50, [], False),
        # The window starts exactly at the first byte of line b: it cannot be told
        # from the middle of a line, so line b is dropped (one line is lost, none counted).
        (A + B + C, len(C) + len(B), ["c"], False),
    ],
    ids=["at-newline", "mid-line", "no-newline", "at-line-start"],
)
def test_budget_cut_adds_nothing_to_skipped(
    tmp_path, content, budget, kinds, start_byte_is_newline
):
    (tmp_path / "audit.jsonl").write_bytes(content)
    start = len(content) - budget
    assert (content[start : start + 1] == b"\n") is start_byte_is_newline

    tail = AuditLog(tmp_path).read_tail(budget_bytes=budget)

    assert [ln["kind"] for ln in tail.lines] == kinds
    assert tail.skipped == 0
    assert tail.exhausted is True


def test_older_file_is_read_while_budget_remains(tmp_path, monkeypatch):
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2)))
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(3)))
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_tail()

    assert _ids(tail) == [_id(1), _id(2), _id(3)]
    assert tail.files_read == ("audit.jsonl.1", "audit.jsonl")
    assert tail.exhausted is False
    assert set(opened) == {"audit.jsonl", "audit.jsonl.1"}


def test_older_file_is_not_opened_when_current_was_not_read_from_its_start(
    tmp_path, monkeypatch
):
    big = b"".join(_raw(_cycle(i)) for i in range(40))
    (tmp_path / "audit.jsonl").write_bytes(big)
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(900)))
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_tail(budget_bytes=len(big) // 2)

    assert set(opened) == {"audit.jsonl"}
    assert tail.files_read == ("audit.jsonl",)
    assert tail.exhausted is True
    assert _id(900) not in _ids(tail)


def test_files_dot_2_to_dot_4_are_never_opened(tmp_path, monkeypatch):
    for n in (1, 2, 3, 4):
        (tmp_path / f"audit.jsonl.{n}").write_bytes(_raw(_cycle(n)))
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(5)))
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_tail()

    assert _ids(tail) == [_id(1), _id(5)]
    assert set(opened) == {"audit.jsonl", "audit.jsonl.1"}


def test_missing_current_file_reads_the_older_file_with_the_whole_budget(
    tmp_path, monkeypatch
):
    older = b"".join(_raw(_cycle(i)) for i in range(60))
    (tmp_path / "audit.jsonl.1").write_bytes(older)
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_tail(budget_bytes=2048)

    assert opened == {"audit.jsonl.1": 2048}
    assert tail.files_read == ("audit.jsonl.1",)
    assert tail.exhausted is True
    assert tail.read_error is None
    offsets = _offsets([_raw(_cycle(i)) for i in range(60)])
    assert _ids(tail) == [_id(k) for k in _expected_ids(offsets, len(older), 2048)]


def test_both_files_missing_gives_no_evidence(tmp_path):
    tail = AuditLog(tmp_path).read_tail()

    assert tail == audit.AuditTail((), 0, (), False, None)
    assert list(tmp_path.iterdir()) == []


def test_empty_current_file_counts_as_no_evidence(tmp_path):
    (tmp_path / "audit.jsonl").write_bytes(b"")

    tail = AuditLog(tmp_path).read_tail()

    assert tail.files_read == ()
    assert tail.lines == ()
    assert tail.exhausted is False


def test_budget_is_counted_across_both_handles(tmp_path, monkeypatch):
    """A small current file under the budget plus a large ``.1`` (B-3)."""
    current_lines = [_raw(_cycle(1000 + i)) for i in range(3)]
    older_lines = [_raw(_cycle(i)) for i in range(2000)]
    older = b"".join(older_lines)
    current = b"".join(current_lines)
    assert len(current) < STATUS_TAIL_BYTES < len(older)
    (tmp_path / "audit.jsonl.1").write_bytes(older)
    (tmp_path / "audit.jsonl").write_bytes(current)
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_tail()

    assert sum(opened.values()) <= STATUS_TAIL_BYTES
    assert opened == {
        "audit.jsonl": len(current),
        "audit.jsonl.1": STATUS_TAIL_BYTES - len(current),
    }
    stream = older_lines + current_lines
    offsets = _offsets(stream)
    keep = _expected_ids(offsets, len(older) + len(current), STATUS_TAIL_BYTES)
    expected = [_id(i) for i in range(2000)] + [_id(1000 + i) for i in range(3)]
    assert _ids(tail) == [expected[k] for k in keep]
    assert tail.exhausted is True
    assert tail.files_read == ("audit.jsonl.1", "audit.jsonl")


def test_a_missing_file_is_not_an_error(tmp_path):
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)))

    tail = AuditLog(tmp_path).read_tail()

    assert tail.read_error is None
    assert _ids(tail) == [_id(1)]


def test_permission_error_on_the_current_file(tmp_path, monkeypatch):
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)))
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(2)))
    _wrap_open(monkeypatch, fail={"audit.jsonl": PermissionError("denied")})

    tail = AuditLog(tmp_path).read_tail()

    assert tail.read_error == "audit_unreadable"
    assert tail.lines == ()
    assert tail.files_read == ()


def test_permission_error_on_the_older_file_keeps_the_lines_already_read(
    tmp_path, monkeypatch
):
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2)))
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(3)))
    _wrap_open(monkeypatch, fail={"audit.jsonl.1": PermissionError("denied")})

    tail = AuditLog(tmp_path).read_tail()

    assert tail.read_error == "audit_unreadable"
    assert _ids(tail) == [_id(1), _id(2)]
    assert tail.files_read == ("audit.jsonl",)


def test_read_changes_nothing_and_creates_nothing(tmp_path, monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("the reader must not write or rotate")

    monkeypatch.setattr(AuditLog, "append", forbidden)
    monkeypatch.setattr(AuditLog, "rotate_if_needed", forbidden)
    log = AuditLog(tmp_path)

    assert log.read_tail().files_read == ()
    assert list(tmp_path.iterdir()) == []

    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)) * 3)
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(2)))
    before = {
        p.name: (p.stat().st_mtime_ns, p.stat().st_size) for p in tmp_path.iterdir()
    }

    log.read_tail()

    after = {
        p.name: (p.stat().st_mtime_ns, p.stat().st_size) for p in tmp_path.iterdir()
    }
    assert after == before


def test_a_cut_stream_never_raises_and_returns_the_last_complete_lines(tmp_path):
    rng = random.Random(816)
    stream_lines = []
    for i in range(50):
        stream_lines.append(_raw(_cycle(i, exit_code=i % 8)))
        if i % 7 == 0:
            stream_lines.append(_raw(_warning(i)))
    stream = b"".join(stream_lines)
    offsets = _offsets(stream_lines)
    log = AuditLog(tmp_path)
    path = tmp_path / "audit.jsonl"
    for _ in range(200):
        cut = rng.randint(0, len(stream))
        budget = rng.randint(1, len(stream) + 10)
        path.write_bytes(stream[:cut])

        tail = log.read_tail(budget_bytes=budget)

        keep = _expected_ids(offsets, cut, budget)
        assert list(tail.lines) == [json.loads(stream_lines[k]) for k in keep]
        assert tail.skipped == 0
        assert tail.read_error is None


def _rotate_after_current_opens(
    monkeypatch: pytest.MonkeyPatch, state_dir: Path
) -> None:
    """Rotate the files right after ``audit.jsonl`` is opened, as the writer does.

    ``.1`` moves to ``.2``, the open file moves to ``.1`` and a new ``audit.jsonl``
    appears. The reader's open handle now answers to the name ``audit.jsonl.1``.
    """
    real_open = builtins.open
    done = {"rotated": False}

    def fake(path, mode="r", *args, **kwargs):
        handle = real_open(path, mode, *args, **kwargs)
        if Path(path).name == "audit.jsonl" and not done["rotated"]:
            done["rotated"] = True
            base = state_dir / "audit.jsonl"
            if (state_dir / "audit.jsonl.1").exists():
                os.replace(state_dir / "audit.jsonl.1", state_dir / "audit.jsonl.2")
            os.replace(base, state_dir / "audit.jsonl.1")
            base.write_bytes(_raw(_cycle(9)))  # appended after the reader opened
        return handle

    monkeypatch.setattr(audit, "open", fake, raising=False)


def test_a_rotation_between_the_two_opens_counts_each_line_once(tmp_path, monkeypatch):
    """DC-1: the file opened as ``audit.jsonl`` answers to ``audit.jsonl.1`` next."""
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(0)))
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2)))
    _rotate_after_current_opens(monkeypatch, tmp_path)

    tail = AuditLog(tmp_path).read_tail()

    # Lines 1 and 2 once each. Without the guard the same inode is read twice
    # and the ids come back as [1, 2, 1, 2]. The old ``.1`` (line 0) moved to
    # ``.2``, which ``read_tail`` never opens, and the new file (line 9) was
    # appended after the reader had opened the old one.
    assert _ids(tail) == [_id(1), _id(2)]
    assert tail.files_read == ("audit.jsonl",)
    assert tail.skipped == 0
    assert tail.read_error is None


def test_no_rotation_gives_the_same_lines_as_before_the_guard(tmp_path, monkeypatch):
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(0)))
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2)))
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_tail()

    assert _ids(tail) == [_id(0), _id(1), _id(2)]
    assert tail.files_read == ("audit.jsonl.1", "audit.jsonl")
    assert tail.exhausted is False
    assert set(opened) == {"audit.jsonl", "audit.jsonl.1"}


def test_the_walk_goes_on_to_the_next_name_after_a_duplicate_is_skipped(
    tmp_path, monkeypatch
):
    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(0)))
    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2)))
    _rotate_after_current_opens(monkeypatch, tmp_path)
    log = AuditLog(tmp_path)
    names = [log.path, tmp_path / "audit.jsonl.1", tmp_path / "audit.jsonl.2"]

    tail = log._read_chain(names, 1024 * 1024)

    # ``audit.jsonl.1`` is the open inode (skipped); the old ``.1`` (line 0) now
    # sits under ``audit.jsonl.2`` and is read after it, oldest first.
    assert _ids(tail) == [_id(0), _id(1), _id(2)]
    assert tail.files_read == ("audit.jsonl.2", "audit.jsonl")
    assert tail.exhausted is False
    assert tail.skipped == 0
    assert tail.read_error is None


HISTORY_NAMES = (
    "audit.jsonl.4",
    "audit.jsonl.3",
    "audit.jsonl.2",
    "audit.jsonl.1",
    "audit.jsonl",
)


def _write_set(state_dir: Path, groups: dict[str, list[int]]) -> None:
    """Write one file per suffix (``""``, ``".1"`` ...) holding one cycle per id."""
    for suffix, ids in groups.items():
        data = b"".join(_raw(_cycle(i)) for i in ids)
        (state_dir / f"audit.jsonl{suffix}").write_bytes(data)


FIVE_FILES = {
    "": [40, 41],
    ".1": [30, 31],
    ".2": [20, 21],
    ".3": [10, 11],
    ".4": [0, 1],
}
ALL_IDS = [0, 1, 10, 11, 20, 21, 30, 31, 40, 41]


def test_history_budget_covers_the_whole_rotation_set():
    rotation_set = (audit._ROTATIONS + 1) * audit.ROTATE_BYTES
    assert audit.HISTORY_TAIL_BYTES > rotation_set
    assert AuditLog.read_history.__kwdefaults__["budget_bytes"] == (
        audit.HISTORY_TAIL_BYTES
    )


def test_history_reads_all_five_files_oldest_first(tmp_path, monkeypatch):
    _write_set(tmp_path, FIVE_FILES)
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_history()

    assert _ids(tail) == [_id(i) for i in ALL_IDS]
    assert tail.files_read == HISTORY_NAMES
    assert tail.exhausted is False
    assert tail.skipped == 0
    assert tail.read_error is None
    assert set(opened) == set(HISTORY_NAMES)


def test_history_cut_by_the_budget_keeps_the_newest_lines(tmp_path, monkeypatch):
    _write_set(tmp_path, FIVE_FILES)
    line = len(_raw(_cycle(0)))  # every line has the same length
    # Current file (2 lines) and ``.1`` (2 lines) are read whole. The remaining
    # ``line + 1`` bytes of ``.2`` are its last line plus the newline before it,
    # which is the look-behind byte: line 21 only. The budget is then spent.
    budget = 4 * line + line + 1
    opened = _wrap_open(monkeypatch)

    tail = AuditLog(tmp_path).read_history(budget_bytes=budget)

    assert _ids(tail) == [_id(i) for i in (21, 30, 31, 40, 41)]
    assert tail.files_read == ("audit.jsonl.2", "audit.jsonl.1", "audit.jsonl")
    assert tail.exhausted is True
    assert tail.skipped == 0
    assert tail.read_error is None
    # No gap is bridged: an older file is never opened after a newer one was cut.
    assert set(opened) == {"audit.jsonl", "audit.jsonl.1", "audit.jsonl.2"}
    assert sum(opened.values()) == budget


def test_history_passes_over_a_missing_file_in_the_middle(tmp_path):
    _write_set(tmp_path, {"": [40], ".1": [30], ".2": [20], ".4": [0]})

    tail = AuditLog(tmp_path).read_history()

    assert _ids(tail) == [_id(i) for i in (0, 20, 30, 40)]
    assert tail.files_read == (
        "audit.jsonl.4",
        "audit.jsonl.2",
        "audit.jsonl.1",
        "audit.jsonl",
    )
    assert tail.read_error is None
    assert tail.exhausted is False


def test_history_with_a_missing_current_file_is_not_an_error(tmp_path):
    _write_set(tmp_path, {".1": [30], ".2": [20]})

    tail = AuditLog(tmp_path).read_history()

    assert _ids(tail) == [_id(20), _id(30)]
    assert tail.read_error is None
    assert tail.exhausted is False


def test_history_with_no_file_gives_no_evidence(tmp_path):
    assert AuditLog(tmp_path).read_history() == audit.AuditTail((), 0, (), False, None)


def test_history_creates_and_changes_nothing(tmp_path, monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("the reader must not write or rotate")

    monkeypatch.setattr(AuditLog, "append", forbidden)
    monkeypatch.setattr(AuditLog, "rotate_if_needed", forbidden)
    log = AuditLog(tmp_path)

    assert log.read_history().files_read == ()
    assert list(tmp_path.iterdir()) == []

    _write_set(tmp_path, FIVE_FILES)
    before = {
        p.name: (p.stat().st_mtime_ns, p.stat().st_size) for p in tmp_path.iterdir()
    }

    log.read_history()

    after = {
        p.name: (p.stat().st_mtime_ns, p.stat().st_size) for p in tmp_path.iterdir()
    }
    assert after == before


def test_history_counts_a_damaged_line_in_an_older_file(tmp_path):
    groups = {k: v for k, v in FIVE_FILES.items() if k != ".2"}
    _write_set(tmp_path, groups)
    (tmp_path / "audit.jsonl.2").write_bytes(
        _raw(_cycle(20)) + b"this is not json\n" + _raw(_cycle(21))
    )

    tail = AuditLog(tmp_path).read_history()

    assert _ids(tail) == [_id(i) for i in ALL_IDS]
    assert tail.skipped == 1
    assert tail.read_error is None


def test_history_permission_error_keeps_the_lines_already_read(tmp_path, monkeypatch):
    _write_set(tmp_path, FIVE_FILES)
    opened = _wrap_open(monkeypatch, fail={"audit.jsonl.3": PermissionError("denied")})

    tail = AuditLog(tmp_path).read_history()

    # The walk stops at ``.3``: current, ``.1`` and ``.2`` were read, ``.4`` was not.
    assert _ids(tail) == [_id(i) for i in (20, 21, 30, 31, 40, 41)]
    assert tail.read_error == "audit_unreadable"
    assert tail.files_read == ("audit.jsonl.2", "audit.jsonl.1", "audit.jsonl")
    assert tail.exhausted is False
    assert set(opened) == {"audit.jsonl", "audit.jsonl.1", "audit.jsonl.2"}


def _rotate_after_open_of(
    monkeypatch: pytest.MonkeyPatch, state_dir: Path, name: str
) -> None:
    """Run a whole rotation right after the file called ``name`` is opened.

    ``.3`` to ``.4`` (the old ``.4`` is dropped), ``.2`` to ``.3``, ``.1`` to
    ``.2``, the current file to ``.1``, then a new current file with line 99.
    """
    real_open = builtins.open
    done = {"rotated": False}

    def fake(path, mode="r", *args, **kwargs):
        handle = real_open(path, mode, *args, **kwargs)
        if Path(path).name == name and not done["rotated"]:
            done["rotated"] = True
            for n in (3, 2, 1):
                os.replace(
                    state_dir / f"audit.jsonl.{n}", state_dir / f"audit.jsonl.{n + 1}"
                )
            os.replace(state_dir / "audit.jsonl", state_dir / "audit.jsonl.1")
            (state_dir / "audit.jsonl").write_bytes(_raw(_cycle(99)))
        return handle

    monkeypatch.setattr(audit, "open", fake, raising=False)


def test_history_rotation_between_the_second_and_third_open_counts_once(
    tmp_path, monkeypatch
):
    """DC-1 for the longer walk: the rotation lands right after ``.1`` is opened."""
    _write_set(tmp_path, FIVE_FILES)
    _rotate_after_open_of(monkeypatch, tmp_path, "audit.jsonl.1")

    tail = AuditLog(tmp_path).read_history()

    # The reader holds the current file (40, 41) and the old ``.1`` (30, 31). The
    # rotation then renames the old ``.1`` to ``.2``: opening ``.2`` returns the
    # inode already read and is skipped. ``.3`` now holds the old ``.2`` (20, 21)
    # and ``.4`` the old ``.3`` (10, 11). The old ``.4`` (0, 1) was dropped by the
    # rotation, and line 99 was appended after the reader opened the old current.
    assert _ids(tail) == [_id(i) for i in (10, 11, 20, 21, 30, 31, 40, 41)]
    assert tail.files_read == (
        "audit.jsonl.4",
        "audit.jsonl.3",
        "audit.jsonl.1",
        "audit.jsonl",
    )
    assert tail.skipped == 0
    assert tail.read_error is None
    assert tail.exhausted is False


def test_audit_tail_has_exactly_the_designed_fields():
    assert audit.AuditTail.__dataclass_fields__.keys() == {
        "lines",
        "skipped",
        "files_read",
        "exhausted",
        "read_error",
        "torn",
    }
