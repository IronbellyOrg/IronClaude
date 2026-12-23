"""The Dispatch-question paragraph of the worker contract (issue 1623, Task 10).

Static text checks of ``src/superclaude/core/WORKER-CONTRACT.md``. Each pinned phrase is one rule of
the paragraph; removing any one fails the check. The two S14 sentences stay as they were.
"""

from __future__ import annotations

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
    "draft-only phase": (
        "Until the owner's own chat words allow live answering, every result is a draft"
    ),
    "S14 rule unchanged": "the S14 rule above is unchanged",
    "trial exception next to the rule": (
        "the S14 rule above is unchanged. One exception, while the side-by-side trial is on "
        "(`superclaude asks decide shadow-status` prints `on`; issue 917)"
    ),
    "held back, then shown": (
        "tells the person that a Decide draft exists and is held back, and shows the draft "
        "itself right after the person's answer"
    ),
    "trial off keeps the rule": (
        "With the trial off, the draft is shown with the question, as above."
    ),
    "records through route": "through `superclaude asks decide route`",
    "three kinds and the live condition": (
        "a Decide recommendation (only after those words are recorded and only when "
        "`route --live` printed `answer`)"
    ),
    "cited fact label": 'a cited fact labelled "Not an owner decision"',
    "owner words with channel and date": (
        "the owner's recorded words quoted with channel and date"
    ),
    "fact or owner needs no live words": "(a fact or owner reply needs no live words)",
    "only a Decide answer waits": "only after those words are recorded",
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
        "other outward action, and every screen question stay with the person"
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
