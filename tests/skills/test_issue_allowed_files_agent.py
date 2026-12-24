"""Static tests for the claim-time allowed-files finder agent (issue 1616).

The finder reads an issue text that other people wrote, so it holds no shell and no
Write tool. These tests read the agent file; they do not prove how a model behaves.

Enforcement type: STATIC (agent file text).
"""

from pathlib import Path

import pytest

from tests.skills.test_issue_worker_agents import split_frontmatter
from tests.skills.test_model_alias_policy import ISSUE_WORKER_PINS

ROOT = Path(__file__).resolve().parents[2]
AGENT = "src/superclaude/agents/issue-allowed-files.md"


def test_tools_are_read_grep_glob_only():
    fields, _ = split_frontmatter(ROOT / AGENT)
    assert fields["name"] == "issue-allowed-files"
    assert [t.strip() for t in fields["tools"].split(",")] == ["Read", "Grep", "Glob"]


def test_model_is_the_pinned_picker_id():
    fields, _ = split_frontmatter(ROOT / AGENT)
    assert fields["model"] == ISSUE_WORKER_PINS[AGENT]


def test_body_names_the_ref_and_writes_no_file():
    _, body = split_frontmatter(ROOT / AGENT)
    assert "~/.claude/skills/sc-issue-protocol/refs/allowed-files.md" in body
    assert ".claude/skills/sc-issue-protocol/refs/allowed-files.md" in body
    assert "**You write no file.**" in body
    assert "no `model` parameter" in body


# --- the claim gives the finder a time limit (issue 1694) ----------------------------

CLAIM = "src/superclaude/skills/sc-issue-protocol/refs/claim.md"
LIMIT_PARTS = (
    "Time limit: 20 minutes for each start of the finder.",
    "`run_in_background: true`",
    "`sleep 1200` with `timeout: 1500000`",
    "the second start after a refusal gets its own timer",
    "wait until the finder has replied or its timer has ended",
    "When the timer ends first after its full 20 minutes, stop the finder with `TaskStop`",
    "when that one is cut off too, stop the finder with `TaskStop`",
    "`allowed files unchecked: no list after 20 minutes`",
    "go on without the list",
    "A timeout is never a STOP.",
)


def finder_paragraph() -> str:
    lines = (ROOT / CLAIM).read_text(encoding="utf-8").splitlines()
    (paragraph,) = [
        ln
        for ln in lines
        if ln.startswith("**Allowed files (the claim-time finder).**")
    ]
    return paragraph


def limit_problems(paragraph: str) -> list[str]:
    # exactly once: a phrase that occurs twice would survive the removal of one copy
    return [part for part in LIMIT_PARTS if paragraph.count(part) != 1]


def test_claim_gives_each_finder_start_twenty_minutes():
    assert limit_problems(finder_paragraph()) == []


@pytest.mark.parametrize("removed", LIMIT_PARTS)
def test_the_time_limit_check_fails_when_a_part_is_removed(removed):
    assert limit_problems(finder_paragraph().replace(removed, "")) == [removed]
