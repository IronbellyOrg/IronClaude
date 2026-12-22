"""The written escalation rule and the code cannot drift apart (issue 1623, Task 11).

The section "Routing a Decide result" of ``docs/reference/decision-ledger.md`` must name every route
token, every reserved word and every build refusal of ``decision_decide``.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from superclaude.cli.asks import decision_decide as dd

DOC = Path(__file__).resolve().parents[2] / "docs" / "reference" / "decision-ledger.md"
HEADING = "## Routing a Decide result"


def section(text: str) -> str:
    start = text.index(HEADING)
    end = text.find("\n## ", start + len(HEADING))
    return text[start : end if end != -1 else len(text)]


def missing(text: str, route_tokens=None, words=None, refusals=None) -> list[str]:
    body = section(text)
    names = [
        *(route_tokens if route_tokens is not None else dd.ROUTE_TOKENS),
        *(words if words is not None else dd.RESERVED_WORDS),
        *(refusals if refusals is not None else dd.BUILD_REFUSALS),
    ]
    return [n for n in dict.fromkeys(names) if f"`{n}`" not in body]


def test_every_token_every_reserved_word_and_every_refusal_is_in_the_section():
    assert missing(DOC.read_text(encoding="utf-8")) == []


def test_the_tokens_appear_in_the_order_the_checks_run():
    body = section(DOC.read_text(encoding="utf-8"))
    positions = [body.index(f"| `{token}` |") for token in dd.ROUTE_TOKENS]
    assert positions == sorted(positions)
    assert len(dd.ROUTE_TOKENS) == 15 and len(dd.BUILD_REFUSALS) == 9
    assert len(dd.RESERVED_WORDS) == 40
    assert "a second net behind the category rule, not proof of safety" in body


@pytest.mark.parametrize(
    "name", [*dd.ROUTE_TOKENS, *dd.RESERVED_WORDS, *dd.BUILD_REFUSALS]
)
def test_removing_one_name_from_the_section_fails_the_check(name):
    text = DOC.read_text(encoding="utf-8")
    body = section(text)
    broken = text.replace(body, body.replace(f"`{name}`", name))
    assert name in missing(broken)


def test_a_token_added_to_the_code_without_a_row_fails_the_check():
    text = DOC.read_text(encoding="utf-8")
    assert missing(text, route_tokens=(*dd.ROUTE_TOKENS, "invented_token")) == [
        "invented_token"
    ]
    assert missing(text, words=(*dd.RESERVED_WORDS, "invented word")) == [
        "invented word"
    ]
    assert missing(text, refusals=(*dd.BUILD_REFUSALS, "invented_refusal")) == [
        "invented_refusal"
    ]


def test_the_document_holds_the_v0_mapping_and_no_longer_says_the_fields_are_provisional():
    text = DOC.read_text(encoding="utf-8")
    assert "--pipeline standard --config v0" in text
    assert "provisional until issue 917" not in text
    row = next(
        ln for ln in text.splitlines() if ln.startswith("| `decided` | `pipeline`")
    )
    for field in ("route", "reason", "would_route", "confidence", "pick"):
        assert f"`{field}`" in row
    classified = next(
        ln for ln in text.splitlines() if ln.startswith("| `classified` |")
    )
    assert "`fields`" in classified and "never backfilled" in classified


def test_the_five_subcommands_the_live_gate_and_the_lifecycle_are_documented():
    text = DOC.read_text(encoding="utf-8")
    for name in ("build", "route", "reply-text", "delivered", "sent"):
        assert f"| `{name} " in text
    # a routed answer counts as sent only after the send is recorded (PR 1644 review)
    assert (
        "`sent` lists an answer as sent only when `delivered` recorded the send" in text
    )
    assert "Routed but not sent" in text
    assert "`route` prints `answer` only when it is called with `--live`" in text
    assert "stays open in the ledger until the owner answers or withdraws it" in text


def test_the_section_states_the_worker_confidence_and_the_screen_rule_sentences():
    body = section(DOC.read_text(encoding="utf-8"))
    assert (
        "the worker side of a disagreement is never high until the ask format carries a "
        "confidence"
    ) in body
    assert "The screen-question rule of the worker contract is unchanged" in body
