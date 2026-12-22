"""The eight issue-body templates share one layout (issue 1301).

The four `/sc:issue --create` templates and the four general `ISSUE-*.md`
templates start with one `## Priority` section, hold one `## Acceptance Criteria`
section and end with their own closing headings. This module checks that layout
on the real files and on small in-memory bodies, and it reads criteria headings
through the reader that extracts them (`scripts/issue_criteria.py`), so the
templates and the reader cannot drift apart.

Counts and positions use whole lines, never substring search: line 1 of each
create template is a guide comment that quotes `## Priority, ## Fix approach and
## Test plan`.
"""

from __future__ import annotations

import importlib.util
import re
from dataclasses import dataclass
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
CREATE_DIR = ROOT / "src" / "superclaude" / "skills" / "sc-issue-protocol" / "templates"
CORE_DIR = ROOT / "src" / "superclaude" / "core"
READER = (
    ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-issue-protocol"
    / "scripts"
    / "issue_criteria.py"
)

CRITERIA = "Acceptance Criteria"
PRIORITY = "Priority"
PRIORITY_PHRASE = "Exactly one of Urgent, High, Medium or Low"
WRAPPER_TOKENS = ("[HUMAN]", "[/HUMAN]", "[AGENT]", "[/AGENT]")
FULL_BODY_END = "<!-- issue-template: full -->"

_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
_COMMENT = re.compile(r"<!--.*?-->")


def _load_reader():
    # A module name that differs from the one tests/skills/test_issue_criteria.py uses.
    spec = importlib.util.spec_from_file_location(
        "issue_criteria_layout_under_test", READER
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ic = _load_reader()


@dataclass(frozen=True)
class Row:
    """One template: its file, the headings that close it, and extra criteria names."""

    path: Path
    closing: tuple[str, ...]
    extra_criteria: tuple[str, ...] = ()


_CREATE_CLOSING = ("Fix approach", "Test plan")

ROWS = (
    Row(CREATE_DIR / "issue-bug-simple.md", _CREATE_CLOSING, ("Expected Behavior",)),
    Row(CREATE_DIR / "issue-bug-complex.md", _CREATE_CLOSING, ("Expected Behavior",)),
    Row(CREATE_DIR / "issue-feature-simple.md", _CREATE_CLOSING),
    Row(CREATE_DIR / "issue-feature-complex.md", _CREATE_CLOSING),
    Row(CORE_DIR / "ISSUE-HANDOFF.md", ("Who it is for",)),
    Row(CORE_DIR / "ISSUE-BACKLOG.md", ("Pick-up note",)),
    Row(CORE_DIR / "ISSUE-STANDARD.md", ("Pick-up note",)),
    Row(CORE_DIR / "ISSUE-FULL.md", ("Pick-up note",)),
)
ROW_IDS = [row.path.name for row in ROWS]


def _cut_body(text: str, row: Row) -> str:
    """ISSUE-FULL.md carries a second part after its body marker; the rest is whole."""
    if row.path.name != "ISSUE-FULL.md":
        return text
    end = text.index(FULL_BODY_END)
    return text[: end + len(FULL_BODY_END)]


def _visible_lines(body: str) -> list[str]:
    """Body lines with fenced code and HTML comments blanked; <details> stays visible.

    Test-local on purpose: the reader's own visibility rules also hide <details>.
    """
    out: list[str] = []
    fence: str | None = None
    in_comment = False
    for line in body.splitlines():
        if fence is not None:
            match = _FENCE.match(line)
            if (
                match
                and match.group(1)[0] == fence[0]
                and len(match.group(1)) >= len(fence)
            ):
                fence = None
            out.append("")
            continue
        if in_comment:
            if "-->" not in line:
                out.append("")
                continue
            in_comment = False
            line = line.split("-->", 1)[1]
        match = _FENCE.match(line)
        if match:
            fence = match.group(1)
            out.append("")
            continue
        while "<!--" in line:
            if "-->" in line.split("<!--", 1)[1]:
                line = _COMMENT.sub("", line, count=1)
            else:
                line = line.split("<!--", 1)[0]
                in_comment = True
                break
        out.append(line)
    return out


def layout_problems(text: str, row: Row) -> list[str]:
    """One message per broken rule of the shared layout; empty when the body follows it."""
    lines = [line.rstrip() for line in _visible_lines(_cut_body(text, row))]
    problems: list[str] = []

    criteria_at = [i for i, line in enumerate(lines) if line == f"## {CRITERIA}"]
    priority_at = [i for i, line in enumerate(lines) if line == f"## {PRIORITY}"]
    if len(criteria_at) != 1:
        problems.append(f"## {CRITERIA} appears {len(criteria_at)} times, expected 1")

    # What the reader treats as the start of a criteria section (D-1 of the design).
    found_sources = set()
    for line in lines:
        info = ic._classify(line)
        if info is not None and ic._starts_section(info[2]):
            found_sources.add(info[2])
    expected_sources = {
        CRITERIA.casefold(),
        *(n.casefold() for n in row.extra_criteria),
    }
    if found_sources != expected_sources:
        problems.append(
            f"criteria sources are {sorted(found_sources)}, expected {sorted(expected_sources)}"
        )

    if len(priority_at) != 1:
        problems.append(f"## {PRIORITY} appears {len(priority_at)} times, expected 1")
    if priority_at:
        value_line = next((ln for ln in lines[priority_at[0] + 1 :] if ln.strip()), "")
        if PRIORITY_PHRASE not in value_line:
            problems.append("Priority value line lacks the level phrase")
    if any(line.startswith("**Priority.**") for line in lines):
        problems.append("old bold Priority line present")

    headings = [
        (i, line[3:].strip()) for i, line in enumerate(lines) if line.startswith("## ")
    ]
    if not headings or headings[0][1] != PRIORITY:
        problems.append("Priority is not the first heading")
    if (
        len(criteria_at) == 1
        and len(priority_at) == 1
        and criteria_at[0] < priority_at[0]
    ):
        problems.append("Acceptance Criteria is not after Priority")

    # The criteria heading is left out here, so that a criteria section sitting inside or
    # after the closing run is reported by its own message below and not only as a
    # wrong tail.
    shared = [
        (i, name)
        for i, name in headings
        if name != CRITERIA and not any(t in name for t in WRAPPER_TOKENS)
    ]
    tail = shared[-len(row.closing) :]
    found_tail = [name for _, name in tail]
    if found_tail != list(row.closing):
        problems.append(
            f"headings at the end are {found_tail}, expected {list(row.closing)}"
        )
    elif len(criteria_at) == 1 and criteria_at[0] > tail[0][0]:
        problems.append("Acceptance Criteria is not before the closing headings")
    return problems


# In-memory bodies that follow the layout; the starting points of the mutation tests.
_CREATE_BODY = (
    "<!-- guide: ## Priority, ## Fix approach and ## Test plan stay -->\n"
    "\n"
    "## Priority\n"
    "\n"
    "<Exactly one of Urgent, High, Medium or Low, then a colon and a reason. Never blank.>\n"
    "\n"
    "## Feature Summary\n"
    "\n"
    "One sentence.\n"
    "\n"
    "## Acceptance Criteria\n"
    "\n"
    "- it works\n"
    "\n"
    "## Fix approach\n"
    "\n"
    "Do it.\n"
    "\n"
    "## Test plan\n"
    "\n"
    "Run it.\n"
    "\n"
    "<!-- sc:issue:create template=issue-feature-simple -->\n"
)
_CREATE_ROW = Row(CREATE_DIR / "issue-feature-simple.md", _CREATE_CLOSING)

_CORE_BODY = (
    "<!-- guide: Priority, the plan and Acceptance Criteria are never N/A -->\n"
    "\n"
    "## Priority\n"
    "\n"
    "<REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a reason:>\n"
    "- Urgent: data loss\n"
    "- High: a gate fails\n"
    "\n"
    "## [HUMAN]\n"
    "\n"
    "**TL;DR.** One sentence.\n"
    "\n"
    "## [/HUMAN]\n"
    "\n"
    "## [AGENT]\n"
    "\n"
    "## What was tried\n"
    "\n"
    "Nothing.\n"
    "\n"
    "## Acceptance Criteria\n"
    "\n"
    "- [ ] it works\n"
    "\n"
    "## Pick-up note\n"
    "\n"
    "Start here.\n"
    "\n"
    "## [/AGENT]\n"
    "\n"
    "<!-- issue-template: standard -->\n"
)
_CORE_ROW = Row(CORE_DIR / "ISSUE-STANDARD.md", ("Pick-up note",))

LEVEL_PREFIXES = ("Urgent:", "High:", "Medium:", "Low:")
_CORE_NAMES = (
    "ISSUE-HANDOFF.md",
    "ISSUE-BACKLOG.md",
    "ISSUE-STANDARD.md",
    "ISSUE-FULL.md",
)


@pytest.mark.parametrize("row", ROWS, ids=ROW_IDS)
def test_every_template_follows_the_shared_layout(row):
    problems = layout_problems(row.path.read_text(encoding="utf-8"), row)
    assert problems == [], f"{row.path.name}: {problems}"


def test_rows_cover_exactly_the_eight_templates():
    # `issue-summary.md` has one hyphen and is not a body template.
    expected = set(CREATE_DIR.glob("issue-*-*.md")) | {
        CORE_DIR / n for n in _CORE_NAMES
    }
    assert {row.path for row in ROWS} == expected


@pytest.mark.parametrize("row", ROWS, ids=ROW_IDS)
def test_live_templates_never_yield_a_priority_level_as_a_criterion(row):
    body = _cut_body(row.path.read_text(encoding="utf-8"), row)
    items, dropped = ic.extract_items(body)
    texts = items + [d["text"] for d in dropped]
    assert texts, f"{row.path.name}: the reader found no criteria text at all"
    leaks = [t for t in texts if t.startswith(LEVEL_PREFIXES)]
    assert leaks == [], f"{row.path.name}: {leaks}"


def test_create_shaped_body_follows_the_layout():
    assert layout_problems(_CREATE_BODY, _CREATE_ROW) == []


def test_core_wrapper_shaped_body_follows_the_layout():
    assert layout_problems(_CORE_BODY, _CORE_ROW) == []


# One defect applied to the good create-shaped body, and the message it must produce.
MUTATIONS = {
    "criteria-renamed-done-when": (
        _CREATE_BODY.replace("## Acceptance Criteria", "## Done when"),
        "criteria sources are",
    ),
    "route-heading-above-priority": (
        _CREATE_BODY.replace(
            "\n## Priority\n", "\n## Related Issues\n\nNone\n\n## Priority\n", 1
        ),
        "Priority is not the first heading",
    ),
    "extra-heading-after-the-closing-set": (
        _CREATE_BODY + "\n## Extra\n\ntext\n",
        "headings at the end are",
    ),
    "old-bold-priority-line": (
        _CREATE_BODY.replace(
            "## Feature Summary", "**Priority.** High: x\n\n## Feature Summary"
        ),
        "old bold Priority line present",
    ),
    "expected-behavior-on-a-feature-row": (
        _CREATE_BODY.replace(
            "## Fix approach", "## Expected Behavior\n\nIt works.\n\n## Fix approach"
        ),
        "criteria sources are",
    ),
    "wrong-case-criteria-heading": (
        _CREATE_BODY.replace("## Acceptance Criteria", "## Acceptance criteria"),
        "## Acceptance Criteria appears 0 times",
    ),
    "level-3-priority-heading": (
        _CREATE_BODY.replace("\n## Priority\n", "\n### Priority\n", 1),
        "## Priority appears 0 times",
    ),
    "criteria-heading-only-in-a-comment": (
        _CREATE_BODY.replace(
            "## Acceptance Criteria", "<!-- ## Acceptance Criteria -->"
        ),
        "## Acceptance Criteria appears 0 times",
    ),
}


@pytest.mark.parametrize("name", sorted(MUTATIONS))
def test_a_broken_layout_is_reported(name):
    assert layout_problems(_CREATE_BODY, _CREATE_ROW) == [], (
        "the base body must be good"
    )
    body, message = MUTATIONS[name]
    problems = layout_problems(body, _CREATE_ROW)
    assert any(p.startswith(message) for p in problems), problems


TIERS_DOC = CORE_DIR / "ISSUE-TIERS.md"
TIERS_HEADING = "## Shared layout of issue bodies"


def test_tiers_doc_names_the_contract_strings():
    lines = TIERS_DOC.read_text(encoding="utf-8").splitlines()
    assert TIERS_HEADING in lines, f"{TIERS_DOC.name} has no {TIERS_HEADING!r} section"
    section = "\n".join(lines[lines.index(TIERS_HEADING) :])
    names = {CRITERIA, PRIORITY}.union(*(row.closing for row in ROWS))
    missing = sorted(n for n in names if f"`## {n}`" not in section)
    assert missing == [], f"the section does not name {missing} as code spans"
