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
    assert tail.exhausted is False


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


def test_audit_tail_has_exactly_the_designed_fields():
    assert audit.AuditTail.__dataclass_fields__.keys() == {
        "lines",
        "skipped",
        "files_read",
        "exhausted",
        "read_error",
    }
