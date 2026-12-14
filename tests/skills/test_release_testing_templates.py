"""Tests for the templates of the sc-release-testing-protocol skill.

The headings are read from the issue skill's create template at test time, so no
heading list is copied here: a later change to that template fails these tests until
``parent-body.md`` and ``test-body.md`` follow it. ``template_problems`` is the one
check; the second test runs it on a damaged copy and expects it to fail.

The key sets of ``record.md`` and ``result.md`` are pinned from the fenced block of
each file against a hard-coded list; ``key_problems`` is the check, and the result
block must end with the key ``next``.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS = REPO_ROOT / "src" / "superclaude" / "skills"
CREATE_TEMPLATE = SKILLS / "sc-issue-protocol" / "templates" / "issue-feature-simple.md"
TEMPLATES = SKILLS / "sc-release-testing-protocol" / "templates"

CLOSING_MARKER = "<!-- sc:issue:create template=issue-feature-simple -->"
SHA_40 = re.compile(r"\b[0-9a-fA-F]{40}\b")

# name -> (file, line budget, regex of the line just above the closing marker)
BODIES = {
    "parent": (
        TEMPLATES / "parent-body.md",
        20,
        r"<!-- sc:release-testing candidate X=\{\{COMMIT\}\} -->",
    ),
    "test": (
        TEMPLATES / "test-body.md",
        36,
        r"<!-- sc:release-testing row=\{\{ROW\}\} parent=\{\{PARENT\}\} -->",
    ),
}


def headings_of(text: str) -> list[str]:
    return [line for line in text.splitlines() if line.startswith("## ")]


def template_problems(text: str, expected: list[str], marker: str) -> list[str]:
    """Return what is wrong with a body template; an empty list means it is right."""
    problems = []
    if headings_of(text) != expected:
        problems.append("headings differ from the create template or are out of order")
    lines = [line for line in text.splitlines() if line.strip()]
    if not lines or lines[-1] != CLOSING_MARKER:
        problems.append("the last non-empty line is not the closing marker")
    if len(lines) < 2 or not re.fullmatch(marker, lines[-2]):
        problems.append(
            "the line above the closing marker is not the row or candidate marker"
        )
    if SHA_40.search(text):
        problems.append("a 40-hex commit sha is in the template")
    return problems


@pytest.fixture(scope="module")
def create_headings() -> list[str]:
    headings = headings_of(CREATE_TEMPLATE.read_text(encoding="utf-8"))
    assert len(headings) == 11
    return headings


@pytest.mark.parametrize("name", sorted(BODIES))
def test_body_template_keeps_the_create_headings_and_markers(name, create_headings):
    path, budget, marker = BODIES[name]
    text = path.read_text(encoding="utf-8")
    assert template_problems(text, create_headings, marker) == []
    assert len(text.splitlines()) <= budget


def test_test_body_has_runner_and_safety_above_the_first_heading():
    lines = BODIES["test"][0].read_text(encoding="utf-8").splitlines()
    first = next(i for i, line in enumerate(lines) if line.startswith("## "))
    above = lines[:first]
    assert any(line.startswith("Runner:") for line in above)
    assert any(line.startswith("Safety:") for line in above)


@pytest.mark.parametrize("name", sorted(BODIES))
def test_check_fails_when_a_heading_is_removed(name, create_headings, tmp_path):
    path, _, marker = BODIES[name]
    copy = tmp_path / path.name
    copy.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    assert (
        template_problems(copy.read_text(encoding="utf-8"), create_headings, marker)
        == []
    )
    damaged = [
        ln
        for ln in copy.read_text(encoding="utf-8").splitlines()
        if ln != create_headings[6]
    ]
    copy.write_text("\n".join(damaged) + "\n", encoding="utf-8")
    assert template_problems(copy.read_text(encoding="utf-8"), create_headings, marker)


# Keys of the record in design paragraph D9.1, in order.
RECORD_KEYS = [
    "scorecard",
    "commit",
    "version",
    "rows",
    "coverage",
    "passes",
    "findings",
    "follow_up",
    "waivers",
    "fixes",
    "verdict",
    "reasons",
    "owner_decision",
    "decided_by",
    "decided_at",
]
# Keys of the fixed result block; the design names only the last one, next.
RESULT_KEYS = [
    "status",
    "candidate",
    "parent",
    "promotion_pr",
    "passes",
    "rows",
    "verdict",
    "owner_decision",
    "record_check",
    "human_open",
    "escalations",
    "stop",
    "next",
]
RECORD_FIRST_LINE = (
    "<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->"
)


def block_keys(text: str) -> list[str]:
    """Keys (text before the first colon) of the lines in the first fenced block."""
    keys, inside = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            if inside:
                break
            inside = True
        elif inside and ":" in line:
            keys.append(line.split(":", 1)[0])
    return keys


def key_problems(text: str, expected: list[str], last: str | None = None) -> list[str]:
    """Return what is wrong with a template's key set; an empty list means it is right."""
    keys = block_keys(text)
    problems = []
    if keys != expected:
        problems.append(f"keys differ from the design: {keys}")
    if last is not None and (not keys or keys[-1] != last):
        problems.append(f"the last key is not {last}")
    return problems


def test_record_template_keys_equal_the_design_list():
    text = (TEMPLATES / "record.md").read_text(encoding="utf-8")
    assert text.splitlines()[0] == RECORD_FIRST_LINE
    assert key_problems(text, RECORD_KEYS) == []


def test_result_template_keys_end_with_next():
    text = (TEMPLATES / "result.md").read_text(encoding="utf-8")
    assert key_problems(text, RESULT_KEYS, last="next") == []


@pytest.mark.parametrize("damage", ["drop", "move"])
def test_key_check_fails_when_next_is_removed_or_not_last(damage, tmp_path):
    source = TEMPLATES / "result.md"
    copy = tmp_path / source.name
    copy.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    assert key_problems(copy.read_text(encoding="utf-8"), RESULT_KEYS, "next") == []
    lines = copy.read_text(encoding="utf-8").splitlines()
    at = next(i for i, ln in enumerate(lines) if ln.startswith("next:"))
    nxt = lines.pop(at)
    if damage == "move":
        lines.insert(at - 1, nxt)
    copy.write_text("\n".join(lines) + "\n", encoding="utf-8")
    problems = key_problems(copy.read_text(encoding="utf-8"), RESULT_KEYS, "next")
    assert any("last key is not next" in p for p in problems)
