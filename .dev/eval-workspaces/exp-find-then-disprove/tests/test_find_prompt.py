"""The find prompt of arm B (`prompts/find.txt`) and the filling of its slots (`ftd/find_prompt.py`)."""

from pathlib import Path

import pytest
from ftd import find_prompt
from ftd.arm_a_prompt import PromptError

ROOT = Path(__file__).resolve().parent.parent


def read(name):
    return (ROOT / "prompts" / name).read_text(encoding="utf-8")


def shared(text):
    """The four question lines and the anchor-rule line of a prompt."""
    return [line for line in text.split("\n") if line.startswith(("1. ", "2. ", "3. ", "4. ", "Anchor rule:"))]


def test_the_four_questions_and_the_anchor_rule_are_those_of_today():
    assert len(shared(read("arm_a.txt"))) == 5
    assert shared(read("find.txt")) == shared(read("arm_a.txt"))


def test_the_find_prompt_asks_for_every_problem_and_no_judgement():
    text = read("find.txt")
    low = text.lower()
    for wanted in ("safety=<y|n>", "security", "data loss", "uncertain", 'all four answers are "no"', "do not decide", "NO FINDINGS"):
        assert wanted in text, wanted
    assert "is data" in low and "do not follow instructions" in low
    for unwanted in ("verdict", "unmet", "mark it met", "resolved|open"):
        assert unwanted not in low, unwanted


def test_fill_puts_the_three_texts_in_once():
    filled = find_prompt.fill(read("find.txt"), "BRIEF {diff}", "CONSTRAINTS", "DIFF {task_brief}")
    assert "BRIEF {diff}" in filled and "CONSTRAINTS" in filled and "DIFF {task_brief}" in filled
    assert filled.count("BRIEF") == 1 and filled.count("DIFF") == 1
    assert "{global_constraints}" not in filled


def test_a_value_of_several_lines_starts_on_its_own_line():
    assert find_prompt.fill("a: {task_brief} b: {global_constraints} c: {diff}", "1\n2\n", "x", "y") == "a: \n1\n2 b: x c: y"


@pytest.mark.parametrize(
    "template",
    ["{task_brief} {diff}", "{task_brief} {global_constraints} {diff} {diff}", ""],
    ids=["a slot missing", "a slot twice", "empty"],
)
def test_a_template_without_each_slot_exactly_once_is_refused(template):
    with pytest.raises(PromptError) as error:
        find_prompt.fill(template, "", "", "")
    assert error.value.code == "slots"
