"""The depth rules of the coordinator's Decide step (issue 917, `refs/watch.md`).

Static text checks: each pinned sentence is one rule, and the check fails when it is removed.
"""

from __future__ import annotations

import re

import pytest

from tests.skills.test_coordinator_protocol import SKILL_DIR

WATCH = SKILL_DIR / "refs" / "watch.md"

# name -> the exact words that carry the rule
PINNED = {
    "class F": "| F (`fact`) | No Decide run: look the answer up",
    "class P": "| P (`prior-answer`) | As class D;",
    "the owner's earlier words are not reused": "never reuse the earlier answer yourself",
    "class D": "| D (`open-decision`, and the default when unsure) | One `v0` run. |",
    "class H": "| H (`high-stakes`) | One `v0` run; a rule never answers it. |",
    "class N": "| N (`owner-only`) | No Decide run. |",
    "only v0": "Only the single-model `v0` runs for now.",
    "no depth": "`build` writes it for every category and refuses `--depth` (`depth_not_ready`)",
    "a deeper run asked for by a person": "a person who asks for one is told it is switched off",
    "unverified is no evidence": (
        "A result with `verified: false` is never relayed as an owner label or as class P "
        "evidence."
    ),
    "the launched session's constraints": (
        "it never sets `CLAUDE_CODE_SUBAGENT_MODEL` or a remapping spawn hook, and that it "
        "starts only after the Decide seat files are installed."
    ),
    "loop guard": (
        "A relay whose worktree is the Coordinator checkout is shown to the person and never "
        "run through Decide"
    ),
    "once per pipeline": "Never run Decide twice for one ask id and pipeline",
    "live since the owner's words": "Live answers are on (owner, chat, 2026-12-24:",
}


def check(text: str) -> None:
    for name, words in PINNED.items():
        assert words in text, f"refs/watch.md lacks: {name}"


def commands_with_live(text: str) -> list[str]:
    """Command lines in backticks that pass `--live`."""
    return [
        c
        for c in re.findall(r"`([^`]+)`", text)
        if "superclaude" in c and "--live" in c
    ]


def test_watch_carries_every_depth_rule():
    check(WATCH.read_text(encoding="utf-8"))


@pytest.mark.parametrize("name", sorted(PINNED))
def test_removing_one_rule_fails_the_check(name):
    text = WATCH.read_text(encoding="utf-8")
    with pytest.raises(AssertionError, match="refs/watch.md lacks"):
        check(text.replace(PINNED[name], "", 1))


def test_only_the_normal_route_command_passes_live():
    """Issue 1685 turned live answers on; the shadow trial's runs stay without ``--live``."""
    text = WATCH.read_text(encoding="utf-8")
    normal = "superclaude asks decide route <ask id> --run-dir <folder> --live"
    assert commands_with_live(text) == [normal]
    mutated = text + "\n`superclaude asks decide route <ask id> --live`\n"
    assert len(commands_with_live(mutated)) == 2
