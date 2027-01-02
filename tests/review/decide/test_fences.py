"""A judge reply with a sentence before its fenced JSON stopped a real run (issue 1720)."""

import pytest

from superclaude.cli.review.decide.pipeline import debate

BODY = '{"cards": [{"card": "d1"}]}'


@pytest.mark.parametrize(
    "reply",
    [BODY, f"```json\n{BODY}\n```", f"All lines verified.\n\n```json\n{BODY}\n```\n"],
)
def test_a_bare_or_fenced_reply_is_read(reply):
    assert debate.parse_reply(reply, "x") == [{"card": "d1"}]


@pytest.mark.parametrize(
    "reply",
    [f"Here it is: {BODY}", f"```json\n{BODY}\n```\nor\n```json\n{BODY}\n```"],
)
def test_unfenced_prose_and_two_blocks_are_refused(reply):
    with pytest.raises(debate.DebateError):
        debate.parse_reply(reply, "x")


def test_words_after_the_object_are_dropped_and_a_second_object_is_not():
    said = f"{BODY}\nSkipped: reading any other source."
    assert debate.parse_reply(said, "x") == [{"card": "d1"}]
    with pytest.raises(debate.DebateError):
        debate.parse_reply(f"{BODY}\nor {BODY}", "x")
