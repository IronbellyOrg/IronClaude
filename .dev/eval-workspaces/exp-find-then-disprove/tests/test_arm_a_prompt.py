"""The byte copy of today's reviewer prompt (`prompts/arm_a.txt`) and the functions around it (`ftd/arm_a_prompt.py`)."""

import hashlib
from pathlib import Path

import pytest
from ftd import arm_a_prompt, trim
from ftd.arm_a_prompt import PromptError, check_copy, fill, live_block, split_task

ROOT = Path(__file__).resolve().parent.parent
LIVE_FILE = ROOT.parents[2] / "src/superclaude/skills/sc-implement-protocol/refs/qa.md"
COPY = (ROOT / "prompts" / "arm_a.txt").read_bytes().decode("utf-8")
# A made-up live text with the copy at lines 322 to 351 and the fence on lines 321 and 352.
LIVE = "filler\n" * 320 + "```\n" + COPY + "```\nrest\n"
FIRST_FOUR = arm_a_prompt.SLOTS[:4]


def test_copy_has_thirty_lines_one_final_newline_and_no_trailing_space():
    lines = COPY.split("\n")
    assert len(lines) == 31 and lines[-1] == "" and lines[-2] != ""
    assert not [line for line in lines if line.endswith(" ")]
    assert hashlib.sha256(COPY.encode("utf-8")).hexdigest() == "d811706b86357603ac213d28538b898467cc7f5bd8cd2c86c79f08a1f06fdb50"


@pytest.mark.skipif((ROOT / "plan" / "freeze.json").exists(), reason="after the freeze the frozen hash takes over (SPEC.md NFR-08)")
def test_copy_equals_the_live_prompt_lines():
    check_copy(COPY, LIVE_FILE.read_bytes().decode("utf-8"))


def test_made_up_live_text_is_accepted():
    assert live_block(LIVE) == COPY
    check_copy(COPY, LIVE)


# name: (the copy, the first differing line number of the copy)
DIFFERS = {
    "one byte changed on line 5": (COPY.replace("Start sha:", "Start shb:"), 5),
    "one byte added at the end": (COPY + "x", 31),
    "the last line is missing": (COPY[: COPY.rindex("\n", 0, -1) + 1], 30),
}


@pytest.mark.parametrize("name", sorted(DIFFERS))
def test_a_copy_that_differs_is_refused_with_its_first_differing_line(name):
    copy, line = DIFFERS[name]
    assert copy != COPY
    with pytest.raises(PromptError) as error:
        check_copy(copy, LIVE)
    assert error.value.code == "copy-differs" and f"line {line}" in str(error.value)


@pytest.mark.parametrize("live", ["new line\n" + LIVE, "\n".join(LIVE.split("\n")[:351]) + "\n"], ids=["a line added above line 321", "shorter than 352 lines"])
def test_a_live_text_whose_fence_moved_is_refused(live):
    with pytest.raises(PromptError) as error:
        live_block(live)
    assert error.value.code == "live-moved"


@pytest.mark.parametrize("values", [("BRIEF", "CONSTRAINTS", "abc123", "DIFF"), ("", "", "", "")], ids=["marker texts", "empty texts"])
def test_filled_prompt_equals_the_copy_outside_the_seven_slots(values):
    expected = COPY
    for name, value in zip(FIRST_FOUR, values):
        expected = expected.replace("{" + name + "}", value)
    for name in arm_a_prompt.SLOTS[4:]:
        expected = expected.replace("{" + name + "}", "")
    assert fill(COPY, *values) == expected
    assert len(arm_a_prompt.SLOTS) == 7 and all(COPY.count("{" + name + "}") == 1 for name in arm_a_prompt.SLOTS)


def test_fill_is_one_pass_and_puts_a_value_of_several_lines_on_its_own_lines():
    filled = fill(COPY, "one {diff} two\nthree\n\n", "", "abc123", " one\n-two\n")
    lines = filled.split("\n")
    assert lines[2:5] == ["Task brief: ", "one {diff} two", "three"]  # not filled again, own line, no trailing newline
    assert lines[5] == "Global constraints: " and lines[6] == "Start sha: abc123"  # a one-line value stays on its label's line
    assert lines[7:10] == ["Diff against the start snapshot: ", " one", "-two"]
    assert lines[10] == "Delta diff from the previous reviewed tree (empty on the first review): "
    assert lines[11] == "Earlier blocking findings of this start (empty on the first review): "
    assert lines[12] == "Saved-probe re-check hit locations (may be empty): "
    assert "{" + "delta_diff}" not in filled and "{prior_findings}" not in filled and "{recheck_list}" not in filled


@pytest.mark.parametrize(
    "template",
    [COPY.replace("{recheck_list}", ""), COPY + "{diff}\n"],
    ids=["one slot missing", "a slot name written twice"],
)
def test_a_template_without_each_slot_exactly_once_is_refused(template):
    with pytest.raises(PromptError) as error:
        fill(template, "b", "c", "s", "d")
    assert error.value.code == "slots"


PLAN = """---
schema: workflow-plan/1.2
slug: made-up
---

# A made-up plan

## Constraints

- Only `src/a.py` is changed.
- No new dependency is added,
  and no import from another package.

## Task 1: Make the second line upper case

Edit `src/a.py`.

Acceptance criteria:
- The second line of `src/a.py` is upper case.
- The first line is unchanged,
  and so is the third.
- No other file changes.
"""
BRIEF = """# Task

Make the second line upper case

Edit `src/a.py`.

Acceptance criteria:
- AC1: The second line of `src/a.py` is upper case.
- AC2: The first line is unchanged,
  and so is the third.
- AC3: No other file changes."""
CONSTRAINTS = """- Only `src/a.py` is changed.
- No new dependency is added,
  and no import from another package."""


def test_task_text_is_split_into_a_brief_with_numbered_criteria_and_the_constraints():
    text = trim.trim(PLAN, "T1").text
    assert "\nConstraints:\n" in text
    assert split_task(text) == (BRIEF, CONSTRAINTS)
    assert "Constraints:" not in BRIEF
    without = trim.trim(PLAN.replace("## Constraints", "## Notes"), "T1").text
    assert "Constraints:" not in without
    assert split_task(without) == (BRIEF, "")


TASK = trim.trim(PLAN, "T1").text


@pytest.mark.parametrize(
    "text",
    [TASK.replace("Acceptance criteria:", "Criteria:"), TASK + "Acceptance criteria:\n- x\n", TASK.replace("Constraints:\n", "") + "Constraints:\n- y\n"],
    ids=["no criteria label", "the criteria label twice", "the constraints label after the criteria label"],
)
def test_a_task_text_of_another_form_is_refused(text):
    with pytest.raises(PromptError) as error:
        split_task(text)
    assert error.value.code == "task-form"
