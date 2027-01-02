"""The search for a worker brief in an older session's log (issue 1264)."""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.sweep import probes
from superclaude.cli.sweep.models import (
    BRIEF_CAP_REASON,
    OrcaObservation,
    TabMapEntry,
    TranscriptTail,
)
from superclaude.cli.sweep.scope import ProjectScope

START = datetime(2026, 11, 8, 10, 0, tzinfo=timezone.utc)
DISPATCH = "ctx_0123456789ab"
BRIEF = f"You are working inside Orca.\n... --dispatch-id {DISPATCH} --outcome"


def _at(seconds: float) -> str:
    return (START + timedelta(seconds=seconds)).isoformat().replace("+00:00", "Z")


def _user(seconds: float, content=BRIEF, **extra) -> dict:
    return {
        "type": "user",
        "timestamp": _at(seconds),
        "message": {"role": "user", "content": content},
        **extra,
    }


def _filler(seconds: float) -> dict:
    return {"type": "assistant", "timestamp": _at(seconds), "pad": "x" * 100}


def _log(tmp_path: Path, *records: dict) -> Path:
    path = tmp_path / "s.jsonl"
    path.write_text("".join(json.dumps(r) + "\n" for r in records))
    return path


def _search(path: Path, out_of_time=lambda: False) -> str:
    return probes._search_brief(path, DISPATCH, START, out_of_time)


@pytest.mark.parametrize("chunk", [64, 1 << 20])
def test_the_brief_is_found_behind_later_records(tmp_path, monkeypatch, chunk):
    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", chunk)
    path = _log(tmp_path, _filler(-50), _user(1), _filler(20), _filler(30))
    assert _search(path) == "found"


@pytest.mark.parametrize(
    "record",
    [
        _user(-1),  # before the Dispatch
        _user(1, isSidechain=True),
        _user(1, isMeta=True),
        _user(1, isCompactSummary=True),
        _user(1, [{"type": "text", "text": BRIEF}]),
        _user(1, f"Dispatch ID: {DISPATCH}"),  # the bare id
        {"type": "assistant", "timestamp": _at(1), "note": BRIEF},
    ],
)
def test_only_a_prompt_holding_the_brief_line_counts(tmp_path, record):
    assert _search(_log(tmp_path, _filler(-50), record, _filler(20))) == "absent"


def test_the_byte_cap_and_the_time_slice_stop_the_search(tmp_path, monkeypatch):
    path = _log(tmp_path, _user(1), *[_filler(20 + i) for i in range(20)])
    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", 256)
    assert _search(path, out_of_time=lambda: True) == "time"
    monkeypatch.setattr(probes, "BRIEF_SEARCH_CAP", 1024)
    assert _search(path) == "cap"


def _proofs(tmp_path, budget=None, status="dispatched", ended=None, first=-3600):
    path = _log(tmp_path, _filler(first), _user(1))
    tail = TranscriptTail(
        path=path,
        session_id="S",
        readable=True,
        last_record_ts=START,
        first_record_ts=START + timedelta(seconds=first),
        tail_complete=True,
        mtime=START,
        project_key="key",
    )
    row = OrcaObservation(
        dispatch=DISPATCH,
        run="R1",
        dispatch_started=START,
        dispatch_ended=ended,
        dispatch_status=status,
        pane_key="tab:leaf",
    )
    sources: list = []
    proofs = probes._brief_proofs(
        [row],
        (tail,),
        (TabMapEntry("tab+leaf", "S", "/root", "term-1"),),
        sources,
        budget or probes.Budget(),
        ProjectScope(root=tmp_path, main=None, worktree_folder=None),
    )
    return proofs, sources


def test_an_open_dispatch_with_an_older_session_is_proven(tmp_path):
    assert _proofs(tmp_path) == (((DISPATCH, "S"),), [])


@pytest.mark.parametrize(
    "case",
    [{"status": "completed"}, {"ended": START}, {"first": 5}],
    ids=["settled", "ended", "session not older"],
)
def test_nothing_else_is_searched(tmp_path, case):
    assert _proofs(tmp_path, **case) == ((), [])


def test_a_used_up_time_slice_leaves_budget_for_later_reads(tmp_path, monkeypatch):
    monkeypatch.setattr(probes, "BRIEF_SEARCH_S", 0.0)
    budget = probes.Budget()
    proofs, sources = _proofs(tmp_path, budget=budget)
    assert proofs == () and sources[0].unscanned == probes.TIME_BUDGET_REASON
    assert not budget.spent() and budget.left() > 80


def test_a_capped_search_is_recorded_with_the_cap_reason(tmp_path, monkeypatch):
    monkeypatch.setattr(probes, "BRIEF_SEARCH_CAP", 0)
    proofs, sources = _proofs(tmp_path)
    assert proofs == () and sources[0].unscanned == BRIEF_CAP_REASON


def test_a_spent_budget_is_one_unread_source(tmp_path):
    proofs, sources = _proofs(tmp_path, budget=probes.Budget(total_s=0.0))
    assert proofs == ()
    assert [(s.name, s.unscanned) for s in sources] == [
        (f"brief search {DISPATCH}", probes.TIME_BUDGET_REASON)
    ]
