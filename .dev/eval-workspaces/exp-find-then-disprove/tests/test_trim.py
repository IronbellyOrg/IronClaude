"""The trimming rule: its program part (`ftd/trim.py`) and its written rule (`TRIMMING.md`)."""

from pathlib import Path

import pytest
from ftd import casecheck, trim

PLAN = """---
schema: workflow-plan/1.2
slug: made-up
---

# A made-up plan

## Constraints

- Only `src/a.py` is changed.
- The failing run is saved under `./artifacts/red.md`.
- No new dependency is added,
  and no import from another package.

## Phase 1: The change

## Task 1: Something else

Acceptance criteria:
- Nothing else changes.

## Task 2: Make the second line upper case

Depends on: Task 1

Edit `src/a.py`.

The second line is written in capitals.

Acceptance criteria:
- The second line of `src/a.py` is upper case.
- The passing run is saved as `./artifacts/green.md`.
- The first line is unchanged,
  and so is the third.

## Task 3: Records only

Acceptance criteria:
- The record is saved as `./artifacts/t3.md`.
"""
NO_RECORDS = PLAN.replace("./artifacts/", "./records/")  # nothing for the program to remove by itself
TEXT = """# Task

Make the second line upper case

Edit `src/a.py`.

The second line is written in capitals.

Constraints:
- Only `src/a.py` is changed.
- No new dependency is added,
  and no import from another package.

Acceptance criteria:
- The second line of `src/a.py` is upper case.
- The first line is unchanged,
  and so is the third.
"""


def test_a_criterion_that_cites_a_file_under_artifacts_is_removed_and_counted():
    """A criterion that cites a file under `artifacts/` is removed by the trimming rule and counted."""
    found = trim.trim(PLAN, "T2")
    assert (found.criteria_removed, found.constraints_removed) == (1, 1)
    assert found.removals == [("a2", "artifacts"), ("k2", "artifacts")]
    kept = ("- Only `src/a.py` is changed.\n", "- No new dependency is added,\n  and no import from another package.\n")
    kept += ("- The second line of `src/a.py` is upper case.\n", "- The first line is unchanged,\n  and so is the third.\n")
    assert all(bullet in found.text for bullet in kept)
    assert "artifacts/" not in found.text


def test_the_text_has_the_fixed_layout_and_the_checker_finds_its_criterion():
    text = trim.trim(PLAN, "T2").text
    assert text == TEXT and "Depends on:" not in text
    assert casecheck.has_criterion(text)
    moved = PLAN.replace("Depends on: Task 1\n\n", "").replace("the third.\n", "the third.\n\nDepends on: Task 1\n")
    assert trim.trim(moved, "T2").text == TEXT  # the line is taken out wherever it stands in the task


def test_a_plan_without_constraints_gives_a_text_without_that_label():
    start, end = PLAN.index("## Constraints"), PLAN.index("## Phase 1")
    text = trim.trim(PLAN[:start] + PLAN[end:], "T2").text
    assert "Constraints:" not in text and text.endswith("  and so is the third.\n")
    assert trim.trim(PLAN, "T1").text.startswith("# Task\n\nSomething else\n\nConstraints:\n")  # a task with no body


def test_labels_given_by_a_person_are_removed_whole_and_counted():
    found = trim.trim(NO_RECORDS, "T2", drop=("a3", "k1"))
    assert found.removals == [("a3", "person"), ("k1", "person")]
    assert (found.criteria_removed, found.constraints_removed) == (1, 1)
    assert "so is the third" not in found.text and "Only `src/a.py`" not in found.text  # the indented line goes with its bullet
    assert "- The passing run is saved as `./records/green.md`.\n" in found.text
    both = trim.trim(NO_RECORDS, "T2", drop=("a2", "k1"))
    assert (both.removals, both.criteria_removed, both.constraints_removed) == ([("a2", "person"), ("k1", "person")], 1, 1)


# name: (the plan text, the task, the labels to drop, the code)
ERRORS = {
    "a schema line of another version": (PLAN.replace("plan/1.2", "plan/1.3"), "T2", (), "plan-form"),
    "no front matter": (PLAN.split("---\n", 2)[2], "T2", (), "plan-form"),
    "a task id with no section": (PLAN, "T9", (), "no-task"),
    "a heading that occurs twice": (PLAN + "\n## Task 2: again\n\nAcceptance criteria:\n- One more.\n", "T2", (), "no-task"),
    "no label line of the criteria": (PLAN.replace("Acceptance criteria:\n- The second", "- The second"), "T2", (), "plan-form"),
    "two label lines of the criteria": (PLAN.replace("- The passing", "Acceptance criteria:\n- The passing"), "T2", (), "plan-form"),
    "a plain paragraph after the criteria": (PLAN.replace("the third.\n", "the third.\n\nA closing remark.\n"), "T2", (), "plan-form"),
    "every criterion cites artifacts/": (PLAN, "T3", (), "no-criterion"),
    "the last kept criterion is dropped by a label": (PLAN, "T1", ("a1",), "no-criterion"),
    "a label that names no bullet": (PLAN, "T2", ("a9",), "bad-drop"),
}


@pytest.mark.parametrize("name", sorted(ERRORS))
def test_a_plan_that_cannot_be_trimmed_raises_its_code(name):
    plan, task, drop, code = ERRORS[name]
    with pytest.raises(trim.TrimError) as raised:
        trim.trim(plan, task, drop)
    assert raised.value.code == code and str(raised.value).startswith(f"{code}: ")


def test_the_written_rule_is_short_and_shows_a_removal_line_as_the_command_prints_it():
    lines = (Path(trim.__file__).resolve().parent.parent / "TRIMMING.md").read_text(encoding="utf-8").split("\n")
    assert len(lines) - 1 <= 60
    by_program = "{} {}".format(*trim.trim(PLAN, "T2").removals[0])
    by_person = "{} {}".format(*trim.trim(NO_RECORDS, "T2", drop=("k1",)).removals[0])
    assert (by_program, by_person) == ("a2 artifacts", "k1 person")
    assert by_program in lines
    assert [line for line in lines if line.startswith(by_person + ": ") and line[len(by_person) + 2 :].strip()]


def test_the_trimming_code_opens_no_file_and_imports_no_subprocess():
    source = Path(trim.__file__).read_text(encoding="utf-8")
    assert "open(" not in source and "import subprocess" not in source and "from subprocess" not in source
