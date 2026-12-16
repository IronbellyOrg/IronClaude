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

# name -> (file, regex of the line just above the closing marker)
BODIES = {
    "parent": (
        TEMPLATES / "parent-body.md",
        r"<!-- sc:release-testing candidate X=\{\{COMMIT\}\} -->",
    ),
    "test": (
        TEMPLATES / "test-body.md",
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
    path, marker = BODIES[name]
    text = path.read_text(encoding="utf-8")
    assert template_problems(text, create_headings, marker) == []


def test_test_body_has_runner_and_safety_above_the_first_heading():
    lines = BODIES["test"][0].read_text(encoding="utf-8").splitlines()
    first = next(i for i, line in enumerate(lines) if line.startswith("## "))
    above = lines[:first]
    assert any(line.startswith("Runner:") for line in above)
    assert any(line.startswith("Safety:") for line in above)


@pytest.mark.parametrize("name", sorted(BODIES))
def test_check_fails_when_a_heading_is_removed(name, create_headings, tmp_path):
    path, marker = BODIES[name]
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


# ---------------------------------------------------------------------------
# The stubs of the files the session writes: evidence, assignees, waiver
# ---------------------------------------------------------------------------

from tests.skills.release_testing_fakes import BASH, GIT, JQ  # noqa: E402
from tests.skills.test_release_testing_record import (  # noqa: E402,F401
    H1,
    ROW_N,
    repo,
    run_result,
)

RECORD_SH = TEMPLATES.parent / "scripts" / "record.sh"
STUBS = ("evidence.md", "assignees.md", "waiver.md")
SLOT = re.compile(r"\{\{(\w+)\}\}")
# Waiver first line, as the jq capture of record.sh (read_waivers) reads it.
WAIVE_LINE = re.compile(
    r"^WAIVE (?P<ids>[A-Z][0-9A-Za-z]*(,[A-Z][0-9A-Za-z]*)*) (?P<head>[0-9a-f]{40}) "
    r'"(?P<words>[^"]*[^" \t][^"]*)" (?P<reason>[^ ].*)$'
)
needs_tools = pytest.mark.skipif(
    GIT is None or BASH is None or JQ is None,
    reason="git, bash and jq are all needed to run the record script",
)


def block_lines(text: str) -> list[str]:
    lines, inside = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            if inside:
                break
            inside = True
        elif inside:
            lines.append(line)
    return lines


def stub_block(name: str) -> list[str]:
    """The lines of the first fenced block of a stub, the part the session copies."""
    return block_lines((TEMPLATES / name).read_text(encoding="utf-8"))


def fill(lines: list[str], values: dict[str, str]) -> list[str]:
    return [SLOT.sub(lambda m: values[m.group(1)], ln) for ln in lines]


def first_re() -> re.Pattern[str]:
    """FIRST_RE of record.sh, read from the script so the stub is held to the real pattern."""
    found = re.search(
        r"^FIRST_RE='([^']+)'$", RECORD_SH.read_text(encoding="utf-8"), re.M
    )
    assert found
    return re.compile(found.group(1))


def evidence_values(verdict: str) -> dict[str, str]:
    blocking = verdict == "FAIL"
    return {
        "ROW": "G03",
        "HEAD": H1,
        "VERDICT": verdict,
        "WHO_RAN_IT": "agent",
        "WHERE": "in a scratch checkout",
        "COMMAND": "uv run pytest -q",
        "EXIT_CODE": "0",
        "PATH_OR_LINK": "docs/out.txt",
        "GRADE": "Blocking" if blocking else "Medium",
        "BASIS": "Decision" if blocking else "-",
        "STEP_REF": "Step 4",
        "ONE_LINE": "a documented command is broken"
        if blocking
        else "a rare wrong message",
    }


@pytest.mark.parametrize("name", STUBS)
def test_each_new_stub_exists_and_starts_with_a_stub_comment_like_result_md(name):
    result_first = (TEMPLATES / "result.md").read_text(encoding="utf-8").splitlines()[0]
    first = (TEMPLATES / name).read_text(encoding="utf-8").splitlines()[0]
    assert result_first.startswith("<!-- stub: ") and result_first.endswith("-->")
    assert first.startswith("<!-- stub: ") and first.endswith("-->")
    assert "$WORK" in first and "never into the checkout" in first
    assert stub_block(name), f"{name} has no fenced block to copy"


def test_the_evidence_stub_first_line_passes_the_first_re_of_record_sh():
    first = stub_block("evidence.md")[0]
    # Unfilled, the slots keep it from matching; filled, it matches for every verdict.
    assert not first_re().fullmatch(first)
    for verdict in ("PASS", "FAIL", "SKIP"):
        filled = fill(stub_block("evidence.md"), evidence_values(verdict))
        assert first_re().fullmatch(filled[0]), filled[0]


@needs_tools
@pytest.mark.parametrize("verdict", ["PASS", "FAIL"])
def test_record_result_posts_a_filled_evidence_stub(repo, verdict):  # noqa: F811
    filled = "\n".join(fill(stub_block("evidence.md"), evidence_values(verdict))) + "\n"
    res = run_result(repo, filled)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.line == f"POSTED G03 #{ROW_N} {verdict} {H1}"


@needs_tools
def test_record_result_refuses_the_evidence_stub_with_its_slots_unfilled(repo):  # noqa: F811
    res = run_result(repo, "\n".join(stub_block("evidence.md")) + "\n")
    assert res.code == 1 and res.line.startswith("REFUSE bad_form: "), res.stdout


def test_the_assignees_and_waiver_stubs_fill_to_the_lines_the_scripts_read():
    lines = fill(
        stub_block("assignees.md"),
        {"LOGIN": "relu", "ROW_ID": "G01", "LOGIN_OR_DASH": "-"},
    )
    assert re.fullmatch(r"parent [^ -]\S*", lines[0]) and re.fullmatch(
        r"[A-Z][0-9A-Za-z]* \S+", lines[1]
    )
    values = {
        "ROW_IDS": "G03,G05",
        "HEAD": H1,
        "OWNER_WORDS": "waive them",
        "REASON": "a known rare path",
    }
    (waive,) = fill(stub_block("waiver.md"), values)
    assert WAIVE_LINE.fullmatch(waive)
    # Without the owner's quoted words the line does not count.
    assert not WAIVE_LINE.fullmatch(waive.replace('"waive them"', '""'))


def test_parent_body_still_has_the_11_headings_and_ends_with_its_two_markers(
    create_headings,
):
    text = BODIES["parent"][0].read_text(encoding="utf-8")
    assert len(headings_of(text)) == 11 and headings_of(text) == create_headings
    lines = [ln for ln in text.splitlines() if ln.strip()]
    assert lines[-1] == CLOSING_MARKER
    assert re.fullmatch(BODIES["parent"][1], lines[-2])


def empty_headings(text: str) -> list[str]:
    """Headings that are directly followed by another heading or by the end of the text."""
    lines = [ln for ln in text.splitlines() if ln.strip()]
    return [
        ln
        for i, ln in enumerate(lines)
        if ln.startswith("## ")
        and (i + 1 == len(lines) or lines[i + 1].startswith("## "))
    ]


def test_no_heading_of_the_parent_body_is_empty():
    text = BODIES["parent"][0].read_text(encoding="utf-8")
    assert empty_headings(text) == []


def test_the_empty_heading_check_can_fail():
    assert empty_headings("## A\n## B\ntext\n## C\n") == ["## A", "## C"]
    assert empty_headings("## A\ntext\n## B\nmore\n") == []
