"""The ``classified`` annotation written when an ask is first ingested (issue 1623, Task 2).

A new ask whose parsed block has a readable category gets one ``classified`` line beside its
``asked`` line, with the parsed fields and the quality list. An ask with no readable category, and
every ask already in the ledger, gets none, which is what makes the later routing fail closed.
"""

from __future__ import annotations

import json

import pytest

from superclaude.cli.asks import decision_ingest as di
from superclaude.cli.asks import decision_view
from superclaude.cli.asks.decision_ingest import (
    TAXONOMY_VERSION,
    Unwritten,
    record_scan,
)
from superclaude.cli.asks.decision_record import Problem, validate_line
from superclaude.cli.asks.decision_store import AppendResult, read_source
from tests.asks.test_decision_append import lines_of
from tests.asks.test_decision_cursor import LATER, NOW, World, world  # noqa: F401

ASK = "ask1:A:rec:a#0"


def _fields(**over) -> dict:
    base = {
        "question": "Which store should hold the cache?",
        "category": "Open-Decision",
        "context": "The cache is read on every request.",
        "options": [
            {"label": "memory", "effect": "fast, lost on restart"},
            {"label": "disk", "effect": "slower, kept"},
        ],
        "recommend": {"label": "disk", "authority": "Agent triage", "reason": "kept"},
        "risk": "none",
        "evidence": ["docs/cache.md:3"],
        "complexity": "Standard",
        "prior_answer": None,
    }
    base.update(over)
    return base


def _events(path, name: str) -> list[dict]:
    return [e for e in lines_of(path) if e["event"] == name]


def test_a_new_ask_gets_one_classified_line_with_the_parsed_fields(world):  # noqa: F811
    ask = world.ask(
        ASK,
        world.w1,
        fields=_fields(),
        quality=["multi_question"],
        multi_select=False,
        kind="dispatch",
        row_id="orca:ctx_aaaa",
    )
    payload = world.payload(ask)
    first = record_scan(payload, NOW, sources=world.sources)

    assert (first.asked, first.classified, first.flagged) == (1, 1, 0)
    asked = _events(world.w1_file, "asked")
    classified = _events(world.w1_file, "classified")
    assert len(asked) == 1 and len(classified) == 1
    line = classified[0]
    assert line["ask_id"] == ASK
    assert line["category"] == "open-decision"
    assert line["complexity"] == "standard"
    assert line["taxonomy_version"] == TAXONOMY_VERSION == "ask-format/1"
    assert line["event_id"] == f"classified:{ASK}:{TAXONOMY_VERSION}"
    fields = line["fields"]
    assert fields["options"] == _fields()["options"]
    assert fields["quality"] == ["multi_question"]
    assert fields["multi_select"] is False
    assert fields["recommend"]["label"] == "disk"
    assert fields["question"] == "Which store should hold the cache?"
    assert fields["evidence"] == ["docs/cache.md:3"]

    before = world.w1_file.read_bytes()
    second = record_scan(payload, LATER, sources=world.sources)
    assert (second.asked, second.classified, second.unchanged) == (0, 0, 1)
    assert world.w1_file.read_bytes() == before


def test_an_unknown_complexity_is_unspecified_and_multi_select_is_a_bool(world):  # noqa: F811
    ask = world.ask(
        ASK,
        world.w1,
        fields=_fields(complexity="huge"),
        multi_select=True,
    )
    record_scan(world.payload(ask), NOW, sources=world.sources)
    (line,) = _events(world.w1_file, "classified")
    assert line["complexity"] == "unspecified"
    assert line["fields"]["multi_select"] is True
    assert line["fields"]["quality"] == []


@pytest.mark.parametrize(
    "extra",
    [
        {},  # no fields at all
        {"fields": None},
        {"fields": _fields(category="bogus")},
        {"fields": _fields(category=None)},
        {"fields": _fields(category="   ")},
    ],
)
def test_an_ask_with_no_readable_category_gets_no_classified_line(world, extra):  # noqa: F811
    summary = record_scan(
        world.payload(world.ask(ASK, world.w1, **extra)), NOW, sources=world.sources
    )
    assert (summary.asked, summary.classified) == (1, 0)
    assert len(_events(world.w1_file, "asked")) == 1
    assert _events(world.w1_file, "classified") == []


def test_an_ask_already_in_the_ledger_is_never_backfilled(world):  # noqa: F811
    record_scan(world.payload(world.ask(ASK, world.w1)), NOW, sources=world.sources)
    assert _events(world.w1_file, "classified") == []

    later = world.ask(ASK, world.w1, fields=_fields())
    summary = record_scan(world.payload(later), LATER, sources=world.sources)
    assert (summary.asked, summary.classified, summary.unchanged) == (0, 0, 1)
    assert _events(world.w1_file, "classified") == []

    notes, _ = decision_view._notes(
        decision_view.annotations_of([("issue-989", read_source(world.w1_file))])
    )
    assert notes[ASK].category is None  # an old ledger still loads, category null


def test_a_failed_classified_append_is_not_retried_and_is_listed(world, monkeypatch):  # noqa: F811
    real = di.append

    def flaky(dest, event, **kw):
        if event["event"] == "classified":
            return AppendResult("refused", reason="lock_timeout")
        return real(dest, event, **kw)

    monkeypatch.setattr(di, "append", flaky)
    payload = world.payload(world.ask(ASK, world.w1, fields=_fields()))
    summary = record_scan(payload, NOW, sources=world.sources)

    assert summary.asked == 1 and summary.classified == 0
    assert summary.unwritten == [Unwritten(ASK, "lock_timeout")]
    assert len(_events(world.w1_file, "asked")) == 1
    assert _events(world.w1_file, "classified") == []

    monkeypatch.setattr(di, "append", real)
    retry = record_scan(
        payload, LATER, sources=world.sources
    )  # the next tick: not retried
    assert (retry.asked, retry.classified, retry.unchanged) == (0, 0, 1)
    assert _events(world.w1_file, "classified") == []


def test_a_classified_line_validates_with_and_without_fields(world):  # noqa: F811
    record_scan(
        world.payload(world.ask(ASK, world.w1, fields=_fields())),
        NOW,
        sources=world.sources,
    )
    (line,) = _events(world.w1_file, "classified")
    with_fields = json.dumps(line).encode()
    assert not isinstance(validate_line(with_fields), Problem)

    bare = {k: v for k, v in line.items() if k != "fields"}
    assert not isinstance(validate_line(json.dumps(bare).encode()), Problem)

    bad = validate_line(json.dumps({**line, "fields": "text"}).encode())
    assert isinstance(bad, Problem) and bad.reason == "bad_field:fields"
