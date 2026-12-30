"""The three reply texts of a coordinator that answers a Dispatch question (issue 1623, Task 6).

Invented text only. The owner kind reads the answer the ledger fold applies, so a correction wins.
"""

from __future__ import annotations

import re

import pytest

from superclaude.cli.asks import decide_commands as dcm
from superclaude.cli.asks import decision_decide as dd
from superclaude.cli.asks.decision_fold import fold
from superclaude.cli.asks.decision_record import build_event_id
from superclaude.cli.asks.decision_store import append, read_source
from superclaude.cli.sweep.asks import _is_human_reply
from tests.asks import test_decision_consumers as consumers
from tests.asks.test_decision_append import (
    ASK,
    AT,
    LATER,
    TRANSCRIPT,
    answered,
    asked,
)
from tests.asks.test_decision_decide_commands import (
    build,
    classified,
    decided_of,
    dispatch_ask,
    pinned_clock,  # noqa: F401 - autouse
    proof,  # noqa: F401 - autouse: every asker is a proven worker
    result_json,
    run,
    seeded,
    write_result,
)
from tests.asks.test_decision_matching import ask_id

world = consumers.world

ACK = "Acknowledge this answer as WC-12 says."


# ----------------------------------------------------------------------- decide kind


def test_the_decide_text_has_the_exact_first_line_the_fields_in_order_and_the_ack_last():
    text = dd.reply_text(
        "decide",
        pick="disk",
        confidence="high",
        rationale="It is kept\nacross restarts.",
    )
    lines = text.split("\n")
    assert lines[0] == (
        "Decide recommendation (not an owner decision; the owner has not reviewed it yet)."
    )
    assert lines[1:4] == [
        "Pick: disk",
        "Confidence: high",
        "Why: It is kept across restarts.",
    ]
    assert "owner sees this in the next report" in lines[4]
    assert "a later message from the coordinator overrules it" in lines[4]
    assert lines[-1] == ACK and len(lines) == 6


def test_the_decide_rationale_is_cut_to_150_words():
    text = dd.reply_text(
        "decide", pick="a", confidence="high", rationale=" ".join(["w"] * 400)
    )
    why = next(line for line in text.split("\n") if line.startswith("Why: "))
    assert len(why.removeprefix("Why: ").split()) == 150


@pytest.mark.parametrize(
    ("parts", "reason"),
    [
        ({"pick": "", "confidence": "high", "rationale": "x"}, "no_pick"),
        (
            {"pick": "a", "confidence": "moderate", "rationale": "x"},
            "confidence_not_high",
        ),
        ({"pick": "a", "rationale": "x"}, "confidence_not_high"),
        (
            {"pick": "a", "confidence": "high", "rationale": "x", "pick_text": "t"},
            "unknown_part:pick_text",
        ),
    ],
)
def test_the_decide_kind_refuses_no_pick_low_confidence_and_any_other_decide_field(
    parts, reason
):
    with pytest.raises(dd.ReplyRefused) as err:
        dd.reply_text("decide", **parts)
    assert err.value.reason == reason


def test_the_decide_text_names_decide_and_says_it_is_not_an_owner_decision():
    first = dd.reply_text("decide", pick="a", confidence="high", rationale="r").split(
        "\n"
    )[0]
    assert "Decide" in first and "not an owner decision" in first


# ------------------------------------------------------------------------ fact kind


def test_the_fact_text_has_the_label_the_fact_every_source_and_the_check_line():
    text = dd.reply_text(
        "fact", fact="The limit is 12 rows.", sources=["tests/a.py:691", "docs/b.md:3"]
    )
    lines = text.split("\n")
    assert lines[0] == "Not an owner decision."
    assert lines[1] == "Fact: The limit is 12 rows."
    assert lines[2:4] == ["Source: tests/a.py:691", "Source: docs/b.md:3"]
    assert "yourself before you act" in lines[4]
    assert "git show" in lines[4]
    assert lines[-1] == ACK and len(lines) == 6


@pytest.mark.parametrize(
    ("parts", "reason"),
    [
        ({"fact": "x", "sources": []}, "no_source"),
        ({"fact": "x"}, "no_source"),
        ({"fact": "x", "sources": ["  "]}, "no_source"),
        ({"fact": "", "sources": ["a:1"]}, "no_fact"),
        ({"fact": "x", "sources": ["a:1"], "pick": "p"}, "unknown_part:pick"),
    ],
)
def test_the_fact_kind_with_no_source_raises_the_refusal_and_builds_no_text(
    parts, reason
):
    with pytest.raises(dd.ReplyRefused) as err:
        dd.reply_text("fact", **parts)
    assert err.value.reason == reason


# ----------------------------------------------------------------------- owner kind


def resolved_of(tmp_path, *, correct: str | None = None):
    """The fold's applied answer for one ask answered in chat, optionally corrected later."""
    path = tmp_path / "Coordinator.jsonl"
    asked_event = asked(
        0, at=AT, ask_id=ASK, event_id=build_event_id("asked", ask_id=ASK)
    )
    assert append(path, asked_event, by="coordinator:test").ok
    first = {**answered("keep  the   disk\nstore"), "at": AT}
    assert append(path, first, by="coordinator:test").ok
    if correct is not None:
        record = "e5f6a7b8-c9d0-4e1f-8a2b-3c4d5e6f7081"
        correction = {
            "event": "corrected",
            "event_id": build_event_id("corrected", ask_id=ASK, record_uuid=record),
            "ask_id": ASK,
            "at": LATER,
            "corrects": first["event_id"],
            "status": "answered",
            "answer": correct,
            "channel": "chat",
            "match": "bound_code",
            "evidence_at": LATER,
            "payload_hash": "a" * 64,
            "evidence": {"record_uuid": record, "transcript": TRANSCRIPT},
        }
        assert append(path, correction, by="coordinator:test").ok
    ledger = fold([("Coordinator.jsonl", read_source(path))])
    return next(r for r in ledger.resolved if r.ask_id == ASK), ledger


def test_the_owner_text_quotes_the_ledger_answer_character_for_character(tmp_path):
    resolved, _ = resolved_of(tmp_path)
    text = dd.reply_text("owner", resolved=resolved)
    lines = text.split("\n")
    assert lines[0] == "Owner answer, quoted from the ledger."
    assert (
        "keep  the   disk\nstore" in text
    )  # internal spacing and the line break survive
    assert lines[-3:] == ["Channel: chat", f"Date: {AT}", ACK]


def test_a_later_valid_corrected_event_gives_the_corrected_answer_with_its_own_channel_and_date(
    tmp_path,
):
    resolved, _ = resolved_of(tmp_path, correct="use memory instead")
    assert resolved.via == "corrected"
    text = dd.reply_text("owner", resolved=resolved)
    assert "use memory instead" in text
    assert "keep  the   disk" not in text  # the first answer is superseded
    assert text.split("\n")[-3:] == ["Channel: chat", f"Date: {LATER}", ACK]


def test_the_owner_kind_for_an_open_ask_raises_the_refusal(tmp_path):
    path = tmp_path / "Coordinator.jsonl"
    event = asked(0, at=AT, ask_id=ASK, event_id=build_event_id("asked", ask_id=ASK))
    assert append(path, event, by="coordinator:test").ok
    ledger = fold([("Coordinator.jsonl", read_source(path))])
    assert ledger.resolved == []
    for resolved in (None, {}, {"status": "open", "answer": "x"}):
        with pytest.raises(dd.ReplyRefused) as err:
            dd.reply_text("owner", resolved=resolved)
        assert err.value.reason == "not_answered"


@pytest.mark.parametrize(
    "resolved",
    [
        {"status": "withdrawn", "answer": "x", "channel": "chat"},
        {"status": "answered", "answer": None, "channel": "chat"},
        {"status": "answered", "answer": "", "channel": "chat"},
    ],
)
def test_a_withdrawn_or_empty_answer_is_refused_even_after_a_correction(resolved):
    with pytest.raises(dd.ReplyRefused):
        dd.reply_text("owner", resolved=resolved)


# ---------------------------------------------------------------------- all the kinds


def test_the_fact_and_owner_texts_never_carry_decide_fields(tmp_path):
    resolved, _ = resolved_of(tmp_path)
    for text in (
        dd.reply_text("fact", fact="A fact.", sources=["a.py:1"]),
        dd.reply_text("owner", resolved=resolved),
    ):
        assert not re.search(r"pick_text|rationale|decide", text, re.IGNORECASE)
        assert "Pick:" not in text


def test_an_unknown_kind_is_refused_and_every_text_ends_with_the_ack_line(tmp_path):
    with pytest.raises(dd.ReplyRefused) as err:
        dd.reply_text("other")
    assert err.value.reason == "unknown_kind"
    assert dd.REPLY_KINDS == ("decide", "fact", "owner")
    resolved, _ = resolved_of(tmp_path)
    for kind, parts in (
        ("decide", {"pick": "a", "confidence": "high", "rationale": "r"}),
        ("fact", {"fact": "f", "sources": ["s:1"]}),
        ("owner", {"resolved": resolved}),
    ):
        assert dd.reply_text(kind, **parts).endswith("\n" + ACK)


def test_the_typed_line_is_one_labelled_line_that_runs_nothing_and_is_no_persons_reply():
    line = dd.typed_line(
        "q-ab12cd",
        "Which\nstore should $(hold) it? " + "x" * 100,
        pick="disk",
        confidence="high",
        rationale="a $ ` \\ ; | & < > ! b\nc\x07d",
    )
    assert line.startswith('[coordinator] For your question q-ab12cd ("Which store ')
    assert "Decide recommendation (not an owner decision" in line
    assert "Pick: disk" in line and "Acknowledge" not in line and "x" * 80 not in line
    assert not set("$`\\;|&<>!") & set(line)
    assert line.isprintable() and "  " not in line
    pasted = f'\n\n<pasted_content id="1">\n{line}\n</pasted_content id="1">\n'
    for text in (line, pasted):
        record = {"type": "user", "message": {"role": "user", "content": text}}
        assert not _is_human_reply(record)


def test_the_typed_line_refuses_a_pick_that_is_not_high():
    with pytest.raises(dd.ReplyRefused):
        dd.typed_line("q-1", "Q?", pick="a", confidence="moderate", rationale="r")


@pytest.mark.usefixtures("every_depth")
def test_a_reply_that_cannot_be_built_records_nothing(world, tmp_path, monkeypatch):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build(world, tmp_path, 1)
    write_result(built["run_dir"], result_json())

    def refuse(*args, **kwargs):
        raise ValueError("no reply")

    monkeypatch.setattr(dcm.dd, "reply_text", refuse)
    code, _ = run("route", ask_id(1), "--run-dir", built["run_dir"], "--live")[:2]
    assert code != 0
    assert decided_of(world) == []
