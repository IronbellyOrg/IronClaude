"""Pin the load-bearing rule sections of the project CLAUDE.md (issue 769).

Every session in this repo reads CLAUDE.md, so a trim of it (issue 769 stages 1 and 2)
must leave the five ABSOLUTE RULE sections and the worktree section byte-identical.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

CLAUDE_MD = Path(__file__).resolve().parents[2] / "CLAUDE.md"
_OWNER_YES = "the change needs the issue 769 owner's yes before the pin is refreshed"

_SKILL_RULE = "## ABSOLUTE RULE: Custom Command Skill Invocation"
_CLAUDE_DIR_RULE = "## ABSOLUTE RULE: Never Stage or Commit `.claude/` Contents"
_DEV_TASKS_RULE = "## ABSOLUTE RULE: `.dev/tasks/` Is Always Staged"
_PR_RULE = (
    "## ABSOLUTE RULE: PR Target = Fork (`IronbellyOrg/IronClaude`), NEVER Upstream"
)
_HARDCODE_RULE = (
    "## ABSOLUTE RULE: Never Hardcode `src/superclaude/` Paths in Installed Primitives"
)
_WORKTREE = "### Parallel Development with Git Worktrees"

# sha256 of each section: its heading line up to the next `## ` heading.
_SECTION_SHA256 = {
    _SKILL_RULE: "986f9f4bb83cdfdaec4355046cfb06528c51dc846c84bb553078eec655ac3e2e",
    _CLAUDE_DIR_RULE: "099034b26d015ee6177fc29f3940d9e0804e0123f9119e077d8e0779144d5649",
    _DEV_TASKS_RULE: "bc9ce6b9c6a46c16827c158245a37eb5728b597c42c47fdcfa10a33b1fa0ba60",
    _PR_RULE: "981aa71fde78a6a0a364672719bdf060f617a93af1f763b3a9d54e36d472b3a7",
    _HARDCODE_RULE: "32f0f53afa06ac04820237a89ec473773b519749172318a1d318a5bc82f7ee66",
    _WORKTREE: "c2d2576872fcd877220616c7209d0c117d32ced673556ad6f8cb58432570f207",
}

# (section, phrase) pairs that give a readable failure before the hash does.
_KEY_PHRASES = [
    (_PR_RULE, "--repo IronbellyOrg/IronClaude"),
    (_PR_RULE, "SuperClaude-Org"),
    (_PR_RULE, "github:ironbellyorg/ironclaude"),
    (_CLAUDE_DIR_RULE, "git add -f"),
    (_DEV_TASKS_RULE, "git add .dev/tasks"),
    (_HARDCODE_RULE, "make sync-dev"),
    (_HARDCODE_RULE, "~/.claude/skills/<name>/SKILL.md"),
    (_WORKTREE, "--agent claude"),
    (_WORKTREE, "every worktree gets an agent"),
]


def _section(heading: str, text: str | None = None) -> str:
    text = CLAUDE_MD.read_text(encoding="utf-8") if text is None else text
    assert text.count(heading) == 1, f"heading missing or repeated: {heading}"
    return text[text.index(heading) :].split("\n## ", 1)[0]


def _sha256(section: str) -> str:
    return hashlib.sha256(section.encode()).hexdigest()


@pytest.mark.parametrize("heading", list(_SECTION_SHA256))
def test_rule_section_is_unchanged(heading: str) -> None:
    assert _sha256(_section(heading)) == _SECTION_SHA256[heading], (
        f"CLAUDE.md section changed: {heading}; {_OWNER_YES}"
    )


@pytest.mark.parametrize(("heading", "phrase"), _KEY_PHRASES)
def test_rule_section_keeps_its_key_phrase(heading: str, phrase: str) -> None:
    assert phrase in _section(heading), (
        f"CLAUDE.md section {heading!r} lost {phrase!r}; {_OWNER_YES}"
    )


def test_pin_detects_a_one_word_edit() -> None:
    text = f"# t\n\n{_WORKTREE}\nevery worktree gets an agent\n\n## next\n"
    edited = text.replace("every", "some")
    assert _sha256(_section(_WORKTREE, text)) != _sha256(_section(_WORKTREE, edited))


# Size ratchet: the ceiling only ever moves down. A trim PR lowers it to the new size;
# raising it needs the issue 769 owner's yes. Later targets from issue 769 (not enforced
# here): about 20,000 characters after stage 1 and about 17,400 after stage 2.
_MAX_CLAUDE_MD_BYTES = 29163


def _over_ceiling(size: int) -> bool:
    return size > _MAX_CLAUDE_MD_BYTES


def test_claude_md_does_not_grow() -> None:
    size = len(CLAUDE_MD.read_bytes())
    assert not _over_ceiling(size), (
        f"CLAUDE.md is {size} bytes, over the ceiling of {_MAX_CLAUDE_MD_BYTES}; "
        f"the ceiling only moves down, and raising it needs the issue 769 owner's yes"
    )


def test_size_ratchet_detects_growth() -> None:
    assert not _over_ceiling(_MAX_CLAUDE_MD_BYTES)
    assert _over_ceiling(_MAX_CLAUDE_MD_BYTES + 1)
