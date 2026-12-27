"""The routing guide has one copy: the sc-recommend skill carries none of its own."""

from __future__ import annotations

from pathlib import Path

_SRC_SKILL = Path(__file__).resolve().parents[2] / "src/superclaude/skills/sc-recommend"


def test_sc_recommend_skill_carries_no_guide_copy():
    assert (_SRC_SKILL / "SKILL.md").is_file()
    assert not (_SRC_SKILL / "refs/HOW-WE-WORK.md").exists()
