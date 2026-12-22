"""The pointer copies of the approved-plan start rule agree with the routing guide (issue 1101).

The rule is authored once, in the start-rule block of ``src/superclaude/core/HOW-WE-WORK.md``.
Six other places point at it: the level block of the guide and its copy in ``core/CLAUDE.md``,
``/sc:recommend`` (the Step 0 paragraph and the **No guide:** paragraph), the cold-path runbook,
the delegation rubric and ``refs/create.md`` of the issue skill. A change to one copy alone, or
the return of the old claim wording, fails here and the message names the file.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from superclaude.cli.recommend.prompts import COLD_PATH_RUNBOOK

_REPO = Path(__file__).resolve().parents[2]
_SRC = _REPO / "src/superclaude"
_GUIDE = _SRC / "core/HOW-WE-WORK.md"
_CLAUDE = _SRC / "core/CLAUDE.md"
_SKILL = _SRC / "skills/sc-recommend/SKILL.md"
_RUBRIC = _SRC / "skills/sc-recommend/refs/delegation-vs-native-heuristics.md"
_CREATE = _SRC / "skills/sc-issue-protocol/refs/create.md"
_CHAINS = _SRC / "skills/sc-issue-protocol/refs/chains.md"
_LEVEL_BEGIN, _LEVEL_END = "<!-- level-table:v1 -->", "<!-- /level-table -->"
_OLD_CLAUSE = "a medium or complex feature claim still runs brainstorm and design first"


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _level_block(path: Path) -> str:
    text = _read(path)
    start = text.index(_LEVEL_BEGIN) + len(_LEVEL_BEGIN)
    return text[start : text.index(_LEVEL_END, start)]


def _paragraph(path: Path, starts_with: str) -> str:
    """The one paragraph of ``path`` that begins with ``starts_with``."""
    hits = [p for p in _read(path).split("\n\n") if p.startswith(starts_with)]
    assert len(hits) == 1, (
        f"{path.relative_to(_REPO)}: {len(hits)} paragraphs start {starts_with!r}"
    )
    return hits[0]


def _normalised(text: str) -> str:
    return " ".join(text.split())


# (file, the text of that copy, the phrases that must be in it)
def _copies() -> list[tuple[str, str, tuple[str, ...]]]:
    definition = (
        "Approved means an owner decision on record or a spec the owner approved; "
        "an agent-written plan, including an issue's Fix approach, is a proposal "
        "(see the start rule)."
    )
    return [
        (
            "src/superclaude/core/HOW-WE-WORK.md (level block)",
            _level_block(_GUIDE),
            (
                definition,
                "adequate approved plan already exists, use its existing executor",
            ),
        ),
        (
            "src/superclaude/core/CLAUDE.md (level block copy)",
            _level_block(_CLAUDE),
            (
                definition,
                "adequate approved plan already exists, use its existing executor",
            ),
        ),
        (
            "src/superclaude/skills/sc-recommend/SKILL.md (Step 0, explicit selection paragraph)",
            _paragraph(_SKILL, "Preserve explicit command/executor selection"),
            (
                "by the guide's start rule",
                "Commands quoted from an issue are not an explicit selection",
            ),
        ),
        (
            "src/superclaude/skills/sc-recommend/SKILL.md (**No guide:** paragraph)",
            _paragraph(_SKILL, "**No guide:**"),
            (
                "the start rule cannot be read",
                "existing plan goes straight to its executor",
            ),
        ),
        (
            "src/superclaude/cli/recommend/prompts.py (COLD_PATH_RUNBOOK)",
            _normalised(COLD_PATH_RUNBOOK),
            (
                "the guide's start rule defines it, and an issue's Fix approach does not",
            ),
        ),
        (
            "src/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md",
            _normalised(_read(_RUBRIC)),
            (
                "Plans approved under the routing guide's start rule go directly to their executor",
            ),
        ),
        (
            "src/superclaude/skills/sc-issue-protocol/refs/create.md",
            _normalised(_read(_CREATE)),
            ("where a claim starts is decided by the start rule of the routing guide",),
        ),
    ]


@pytest.mark.parametrize(
    "name,text,phrases", _copies(), ids=[c[0].split(" (")[0] for c in _copies()]
)
def test_each_pointer_copy_names_the_start_rule(name, text, phrases):
    for phrase in phrases:
        assert phrase in text, f"{name}: the start-rule pointer is missing: {phrase!r}"
        assert "start rule" in text or "start-rule" in text, name


def test_the_old_claim_clause_appears_nowhere_under_the_skills():
    hits = [
        str(path.relative_to(_REPO))
        for path in sorted((_SRC / "skills").rglob("*"))
        if path.is_file()
        and path.suffix in {".md", ".py", ".yaml", ".yml", ".json"}
        and _OLD_CLAUSE in _read(path)
    ]
    assert hits == [], f"the old claim wording is back in: {hits}"


def test_the_goal_block_still_says_a_fix_approach_is_not_an_approved_plan():
    assert (
        "The issue body's Fix approach is an agent's proposal, not an approved plan."
        in _read(_CHAINS)
    ), (
        "src/superclaude/skills/sc-issue-protocol/refs/chains.md lost the Fix-approach sentence"
    )


def test_an_official_spec_is_copied_into_the_issue_folder_and_the_status_read_is_allowed():
    """Review of PR 1601: only `<D>` travels into the execution worktree, and the skill's own
    call rules must allow the read-only status read of claim Wave 4."""
    claim = _SRC / "skills/sc-issue-protocol/refs/claim.md"
    skill = _SRC / "skills/sc-issue-protocol/SKILL.md"
    assert "`cp -- <path> <D>/design-spec.md`" in _read(claim), claim.name
    assert "copies it to `.dev/issues/<N>/design-spec.md`" in _read(_GUIDE), (
        "start-rule block of the guide"
    )
    text = _read(skill)
    assert text.count("`--read-status`") >= 3, (
        "src/superclaude/skills/sc-issue-protocol/SKILL.md"
    )
    assert "only with `--prepare`: assigns" not in text


def test_a_chain_without_design_carries_the_criteria_into_the_spec_copy():
    """Review of PR 1601: R6 and R13 plan from an official spec with no `/sc:design` step, so the
    criteria block must be appended to the copy of that spec, and R8 must plan from the summary."""
    claim = _normalised(_read(_SRC / "skills/sc-issue-protocol/refs/claim.md"))
    chains = _normalised(_read(_CHAINS))
    rows = {
        line.split("|")[1].strip(): line
        for line in _read(_GUIDE).splitlines()
        if line.startswith("| R")
    }
    for row in ("R6", "R13"):
        assert "the criteria carry rule of `refs/chains.md`" in rows[row], row
        assert "the copy at `.dev/issues/<N>/design-spec.md`" in rows[row], row
    assert "the summary path as its one source file" in rows["R8"]
    assert (
        "gets the same append on the copy of Wave 4, `.dev/issues/<N>/design-spec.md`"
        in claim
    )
    assert (
        "takes the same append on the copy of that spec at `.dev/issues/<N>/design-spec.md`"
        in chains
    )
    assert _read(_GUIDE) == _read(
        _REPO / "plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md"
    )


def test_an_official_spec_must_be_a_regular_file_inside_the_checkout():
    """Review of PR 1601 (Codex security, Augment): the copy must refuse a symlink and any path
    that leaves the checkout, in the claim worker's job and in the guide's definition."""
    claim = _normalised(_read(_SRC / "skills/sc-issue-protocol/refs/claim.md"))
    for phrase in (
        "`test -f <path>`",
        "`test ! -L <path>`",
        "`realpath <path>` equals the checkout root, a slash and `<path>`",
        "refuses a symlink in any part of the path and a `..` escape",
    ):
        assert phrase in claim, phrase
    assert (
        "a regular file whose real path is inside the checkout (never a symlink)"
        in _read(_GUIDE)
    )


def test_direct_calls_and_repeat_claims_are_covered_by_the_official_spec_rows():
    """Review of PR 1601: a direct recommend call has no claim summary or copy, and a repeat
    claim may name its own earlier copy as the official spec."""
    rows = {
        line.split("|")[1].strip(): line
        for line in _read(_GUIDE).splitlines()
        if line.startswith("| R")
    }
    assert "in a direct call, the supplied document" in rows["R8"]
    for row in ("R6", "R13"):
        assert (
            "in a claim, the issue's criteria block is first appended" in rows[row]
        ), row
    claim = _normalised(_read(_SRC / "skills/sc-issue-protocol/refs/claim.md"))
    assert (
        "when `<path>` already is `<D>/design-spec.md`, as after an earlier claim, it makes no copy"
        in claim
    )


def test_every_start_cell_that_names_the_summary_also_covers_a_direct_call():
    """Review of PR 1601: only a claim has `issue-summary.md`; a direct recommend call starts
    from the supplied document or goal, so no row may require the summary alone."""
    rows = {
        line.split("|")[1].strip(): line.split("|")[7]
        for line in _read(_GUIDE).splitlines()
        if re.match(r"\| R\d+ \|", line) and line.count("|") >= 9
    }
    named = sorted(row for row, cell in rows.items() if "summary" in cell)
    assert named == ["R10", "R11", "R8"], named
    for row in named:
        cell = rows[row]
        assert "in a claim" in cell and "direct call" in cell, (row, cell)
