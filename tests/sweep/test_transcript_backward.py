"""A transcript above ``TRANSCRIPT_TAIL`` is read backward in chunks (issue 1142, third follow-up).

The limits are patched small (tail window 64 KiB, chunk 16 KiB, scan cap 256 KiB) so no file is
larger than a few hundred KiB; ``test_byte_limits_are_pinned`` pins the real values.
"""

from __future__ import annotations

import itertools
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.sweep import probes
from superclaude.cli.sweep.probes import read_transcript_tail

SID = "11111111-2222-3333-4444-555555555555"
TAIL, CHUNK, CAP = 64 * 1024, 16 * 1024, 256 * 1024
_ids = itertools.count(1)


def _text(kind: str, text: str, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
    return {
        "type": kind,
        "uuid": f"uuid-{next(_ids):05d}",
        "sessionId": SID,
        "timestamp": ts,
        "message": {"role": kind, "content": [{"type": "text", "text": text}]},
    }


def _json(record: dict) -> str:
    return json.dumps(record) + "\n"


def _filler(size: int = 1000) -> str:
    """A record with no person and no ask, a little over ``size`` bytes."""
    record = {
        "type": "attachment",
        "sessionId": SID,
        "timestamp": "2026-12-02T10:09:00.000Z",
        "x": "p" * size,
    }
    return _json(record)


def _write(tmp_path: Path, lines: list[str], name: str = f"{SID}.jsonl") -> Path:
    path = tmp_path / name
    path.write_bytes("".join(lines).encode("utf-8"))
    return path


def _long_file(tmp_path: Path) -> Path:
    """A person's reply first, then 120 filler records: about 135 KiB, nine chunks."""
    path = _write(tmp_path, [_json(_text("user", "Use format A."))] + [_filler()] * 120)
    assert path.stat().st_size > 8 * CHUNK
    return path


@pytest.fixture
def limits(monkeypatch):
    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", TAIL)
    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", CHUNK)
    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", CAP)


def test_a_reply_in_the_last_chunk_of_a_large_file_is_read_in_one_chunk(
    tmp_path, limits, reads
):
    lines = [_filler()] * 100 + [_json(_text("user", "Use format A."))]
    path = _write(tmp_path, lines)
    assert path.stat().st_size > TAIL

    tail = read_transcript_tail(path)

    assert reads == [CHUNK]
    assert (tail.tail_complete, tail.ask_coverage_unknown) == (False, False)


def test_a_file_up_to_the_tail_is_still_read_whole(tmp_path, limits, reads):
    """Decision D1: up to ``TRANSCRIPT_TAIL`` the file is read whole, as before the change."""
    first = _text("assistant", "first", ts="2026-12-02T08:00:00.000Z")
    lines = [_json(first)] + [_filler()] * 30 + [_json(_text("user", "go"))]
    path = _write(tmp_path, lines)
    size = path.stat().st_size
    assert size < TAIL

    tail = read_transcript_tail(path)

    assert reads == [size]
    assert tail.tail_complete is True
    assert tail.first_record_ts == datetime(2026, 12, 2, 8, 0, tzinfo=timezone.utc)


def test_a_record_larger_than_a_chunk_across_chunk_boundaries_is_parsed_whole(
    tmp_path, limits, reads
):
    big = _text("assistant", "x" * 40_000 + "\n\nDECISION NEEDED: big?")
    lines = (
        [_filler()] * 30
        + [_json(_text("user", "Use format A."))]
        + [_json(big)]
        + [_filler()] * 10
    )
    path = _write(tmp_path, lines)
    assert path.stat().st_size > TAIL

    tail = read_transcript_tail(path)

    assert len(reads) >= 3  # the record spans at least two chunk boundaries
    assert [a.question for a in tail.asks] == ["big?"]
    assert tail.last_record_ts is not None
    assert tail.ask_coverage_unknown is False


def test_each_chunk_is_parsed_once_and_never_again_with_the_later_ones(
    tmp_path, limits, reads, monkeypatch
):
    path = _long_file(tmp_path)
    calls: list[int] = []
    real = probes._json_or_none
    monkeypatch.setattr(
        probes, "_json_or_none", lambda text: (calls.append(1), real(text))[1]
    )

    tail = read_transcript_tail(path)

    lines = len(path.read_text(encoding="utf-8").splitlines())
    assert tail.tail_complete is True and len(reads) >= 4
    # once in the loop, once in the final parse; a loop that parsed the earlier chunks again
    # on every chunk would pass about 4 times the lines here
    assert len(calls) <= 2 * lines + len(reads)


def test_the_records_of_a_chunk_are_asked_about_once_not_all_read_so_far(
    tmp_path, limits, reads, monkeypatch
):
    path = _long_file(tmp_path)
    asked: list[int] = []
    real = probes.has_human_reply
    monkeypatch.setattr(
        probes,
        "has_human_reply",
        lambda records: (asked.append(len(records)), real(records))[1],
    )

    read_transcript_tail(path)

    records = len(path.read_text(encoding="utf-8").splitlines())
    assert len(reads) >= 4
    assert sum(asked) <= 2 * records  # once in the loop, once in the final parse


def test_a_reply_that_is_the_first_whole_line_after_a_chunk_boundary_is_kept(
    tmp_path, limits, reads
):
    reply = _json(_text("user", "Use format A."))
    filler = _filler()
    after, size = [reply], len(reply)
    while size + len(filler) < CHUNK:  # the last chunk then starts inside a filler line
        after.append(filler)
        size += len(filler)
    path = _write(tmp_path, [filler] * 60 + after)
    assert path.stat().st_size > TAIL

    tail = read_transcript_tail(path)

    assert reads == [
        CHUNK
    ]  # the reply was found in the first chunk, not lost to the drop
    assert (tail.tail_complete, tail.ask_coverage_unknown) == (False, False)


def test_a_reply_with_a_raw_line_separator_is_seen_alike_by_the_loop_and_the_final_parse(
    tmp_path, limits
):
    """INV-002: both split with ``splitlines``, which cuts the reply at U+2028 and loses it."""
    reply = json.dumps(_text("user", "Use format A."), ensure_ascii=False) + "\n"
    assert " " in reply
    path = _write(tmp_path, [_filler()] * 20 + [reply] + [_filler()] * 120)

    tail = read_transcript_tail(path)

    assert (
        tail.tail_complete is True
    )  # no reply was seen, so the read went on to byte 0
    assert tail.ask_coverage_unknown is False


def test_an_empty_file_a_one_chunk_file_and_a_one_record_file(
    tmp_path, limits, reads, monkeypatch
):
    empty = _write(tmp_path, [], name="empty.jsonl")
    tail = read_transcript_tail(empty)
    assert (tail.tail_complete, tail.readable, tail.asks) == (True, False, ())

    one = _write(tmp_path, [_json(_text("user", "hi"))], name="one.jsonl")
    tail = read_transcript_tail(one)
    assert (tail.tail_complete, tail.readable) == (True, True)

    monkeypatch.setattr(
        probes, "TRANSCRIPT_TAIL", CHUNK // 2
    )  # one chunk, read backward
    base = len(_filler(0))
    exact = _write(tmp_path, [_filler(CHUNK - base)], name="exact.jsonl")
    assert exact.stat().st_size == CHUNK
    reads.clear()
    tail = read_transcript_tail(exact)
    assert reads == [CHUNK]
    assert (tail.tail_complete, tail.readable) == (True, True)
