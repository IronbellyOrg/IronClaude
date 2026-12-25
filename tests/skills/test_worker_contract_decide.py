"""The Dispatch-question paragraph of the worker contract (issue 1623, Task 10).

Static text checks of ``src/superclaude/core/WORKER-CONTRACT.md``. Each pinned phrase is one rule of
the paragraph; removing any one fails the check. The two S14 sentences stay as they were.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

CONTRACT = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "superclaude"
    / "core"
    / "WORKER-CONTRACT.md"
)
HEADING = "**Decide on a relayed Dispatch question (issue 1623).**"
BEFORE = "- **Never an ask:**"
AFTER = "**Ask safety net (issue 980, decision 4).**"

CLAUSE = (
    "a `question` is answered with `reply --id` or forwarded to the person (a Dispatch "
    'question the coordinator answers itself follows the paragraph "Decide on a relayed '
    'Dispatch question"), and starts the ack clock;'
)
S14_SENTENCE = "The coordinator never answers an S14 ask by assumption"
ORDER_SENTENCE = "No order changes WC-3 and WC-13"

# name -> the words of the paragraph that carry one rule
PINNED = {
    # issue 1685: live answering is on, with one screen-question exception for a proven worker
    "live answering is on": "Live answering is on (issue 1685; owner, chat, 2026-12-24:",
    "route runs live": "so `route` runs with `--live`",
    "S14 rule stands": (
        "the S14 rule above stands, with its one exception for a proven worker's screen question"
    ),
    "trial exception next to the rule": (
        "screen question. One exception, while the side-by-side trial is on "
        "(`superclaude asks decide shadow-status` prints `on`; issue 917)"
    ),
    "probe before typing": (
        "the coordinator first probes the terminal and goes on only when it positively shows "
        "an idle, empty prompt"
    ),
    "a refusal types nothing": (
        "When the probe or `type-answer` refuses, nothing is typed and the question goes to "
        "the person."
    ),
    "never typed again": "and nothing is typed again",
    "held back, then shown": (
        "tells the person that a Decide draft exists and is held back, and shows the draft "
        "itself right after the person's answer"
    ),
    "trial off keeps the rule": (
        "With the trial off, the draft is shown with the question, as above."
    ),
    "records through route": "through `superclaude asks decide route`",
    "three kinds and the live condition": (
        "a Decide recommendation (only when `route --live` printed `answer`)"
    ),
    "cited fact label": 'a cited fact labelled "Not an owner decision"',
    "owner words with channel and date": (
        "the owner's recorded words quoted with channel and date"
    ),
    "fact or owner needs no route": "(a fact or owner reply needs no `route` result)",
    "Decide label and report duty": (
        "A Decide answer is labelled as Decide's, shown to the person in the next report "
        "so it can be overruled"
    ),
    "recommendation not a settlement": (
        "A Decide answer is a recommendation, not a settlement of the ask: the ask stays "
        "open until the person answers"
    ),
    "stays with the person": (
        "A Ruling, a grant row, a plan approval, a permission prompt, a merge, push or "
        "other outward action, and every other screen question stay with the person"
    ),
    "worker evidence check": (
        "The receiving worker validates that cited evidence exists and says what is claimed"
    ),
    "overruling acknowledged": (
        "follows a later overruling message and acknowledges it under WC-12"
    ),
}


def contract() -> str:
    return CONTRACT.read_text(encoding="utf-8")


def paragraph(text: str) -> str:
    start = text.index(HEADING)
    return text[start : text.index(AFTER, start)]


def check_paragraph(text: str) -> None:
    body = paragraph(text)
    for name, words in PINNED.items():
        assert words in body, f"the paragraph lacks: {name}"


def test_the_paragraph_sits_after_the_never_an_ask_bullet_and_before_the_safety_net():
    text = contract()
    assert text.count(HEADING) == 1
    assert text.index(BEFORE) < text.index(HEADING) < text.index(AFTER)
    between = text[text.index(BEFORE) : text.index(HEADING)]
    assert (
        between.count("\n- **") == 0
    )  # the bullet list ended: the paragraph is not a bullet
    check_paragraph(text)


@pytest.mark.parametrize("name", sorted(PINNED))
def test_removing_one_pinned_phrase_fails_the_check(name):
    text = contract()
    body = paragraph(text)
    assert body.count(PINNED[name]) >= 1
    broken = text.replace(body, body.replace(PINNED[name], "", 1))
    with pytest.raises(AssertionError, match="the paragraph lacks"):
        check_paragraph(broken)


def test_the_bullet_at_the_question_type_carries_the_one_clause():
    text = contract()
    assert text.count(CLAUSE) == 1
    line = next(ln for ln in text.splitlines() if CLAUSE in ln)
    assert line.startswith("- Per type: `heartbeat` updates")


def test_the_two_s14_sentences_still_occur_exactly_as_before():
    text = contract()
    lines = text.splitlines()
    s14 = [ln for ln in lines if ln.startswith(f"- {S14_SENTENCE}")]
    assert len(s14) == 1
    assert (
        "never treats it as covered by an earlier grant, ruling or approval. Only the "
        "person's own answer (WC-3, WC-17) settles it."
    ) in s14[0]
    order = [ln for ln in lines if ln.startswith(ORDER_SENTENCE)]
    assert len(order) == 1
    assert (
        "the S14 rule that only the person's own answer settles a terminal ask"
        in order[0]
    )


def test_the_paragraph_never_says_a_decide_answer_settles_a_screen_question():
    body = paragraph(contract())
    assert "settles" not in body.replace("not a settlement", "")


def test_a_decide_reply_is_never_copied_into_a_terminal():
    """The copy steps do not check whether the person typed there (issue 1685, final review)."""
    text = contract()
    block = text[text.index("**Answers and acks.**") : text.index("The typed copy is")]
    lines = block.splitlines()
    bullet = (
        "- A reply that carries a Decide answer, sent with `orca orchestration reply`, "
        "is never copied into a terminal either"
    )
    line = next(ln for ln in lines if ln.startswith(bullet))
    assert "A1b and A3 type nothing for it" in line
    assert "while A2 and A4 still run" in line
    assert "This does not limit `superclaude asks decide type-answer`" in line
    for step in ("A1b", "A3"):
        row = next(ln for ln in lines if ln.startswith(f"- {step},"))
        assert f"a Decide answer: {step} types nothing for it." in row
    # the Ruling sentence beside it is unchanged
    ruling = (
        "- A reply that carries a relayed Ruling is never copied into a terminal: A1b"
    )
    assert any(ln.startswith(ruling) for ln in lines)


# A text the contract quotes for the coordinator to type, and the first line of its two typed blocks.
QUOTED_TYPED = re.compile(r'(?:L2|Interrupt with|Typed:) "([^"]+)"')
TYPED_BLOCKS = ("The typed copy is one line:", "The nudge, typed with")


def untagged_typed_texts(text: str) -> list[str]:
    """Typed texts that would be read as the person's words (issue 1685)."""
    quoted = QUOTED_TYPED.findall(text)
    assert len(quoted) == 4, quoted
    blocks = [
        text[text.index(lead) :].split("```text\n", 1)[1].splitlines()[0]
        for lead in TYPED_BLOCKS
    ]
    return [t for t in (*quoted, *blocks) if not t.startswith("[coordinator")]


def test_every_typed_text_of_the_contract_starts_as_the_coordinators():
    assert untagged_typed_texts(contract()) == []


@pytest.mark.parametrize("index", range(4))
def test_a_quoted_typed_text_without_the_prefix_is_seen(index):
    text = contract()
    match = list(QUOTED_TYPED.finditer(text))[index]
    bare = match[1].removeprefix("[coordinator] ")
    broken = text[: match.start(1)] + bare + text[match.end(1) :]
    assert untagged_typed_texts(broken) == [bare]
