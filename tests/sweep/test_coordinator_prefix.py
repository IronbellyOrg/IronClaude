"""A user record that starts with ``[coordinator`` is injected text, not a person's reply (issue 1623)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from superclaude.cli.sweep import asks as asks_module
from superclaude.cli.sweep.probes import read_transcript_tail

SID = "99999999-2222-3333-4444-555555555555"
_n = 0


def _text(kind: str, text: str, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
    global _n
    _n += 1
    return {
        "type": kind,
        "uuid": f"uuid-coord-{_n:04d}",
        "sessionId": SID,
        "timestamp": ts,
        "message": {"role": kind, "content": [{"type": "text", "text": text}]},
    }


def _tail(tmp_path: Path, records: list[dict]):
    path = tmp_path / f"{SID}.jsonl"
    path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
    return read_transcript_tail(path)


def test_the_coordinator_prefix_is_a_machine_prefix_and_the_alias_is_the_same_tuple():
    assert "[coordinator" in asks_module.MACHINE_PREFIXES
    assert asks_module.MACHINE_PREFIXES is asks_module._INJECTED_PREFIXES


@pytest.mark.parametrize(
    "injected",
    [
        "[coordinator] hello",
        "[coordinator note] the sweep ran",
        "[coordinator:relay] text",
    ],
)
def test_a_coordinator_record_does_not_close_a_marker_ask(tmp_path, injected):
    ask = _text("assistant", "DECISION NEEDED: ship it?")
    tail = _tail(tmp_path, [ask, _text("user", injected)])
    assert [a.kind for a in tail.asks] == ["marker"]


def test_a_persons_reply_closes_the_same_ask(tmp_path):
    ask = _text("assistant", "DECISION NEEDED: ship it?")
    assert _tail(tmp_path, [ask, _text("user", "yes, ship it")]).asks == ()


def test_the_decision_matcher_tuple_still_contains_every_detector_prefix():
    from superclaude.cli.asks import decision_match

    assert set(asks_module.MACHINE_PREFIXES) <= set(decision_match.MACHINE_PREFIXES)
    assert "[coordinator" in decision_match.MACHINE_PREFIXES
