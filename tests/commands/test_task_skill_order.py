"""/sc:task states one order: the skill call, then the classification header (issue 1783)."""

from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("tree", ["src/superclaude", "plugins/superclaude"])
def test_task_states_one_order(tree):
    text = (_ROOT / tree / "commands/task.md").read_text(encoding="utf-8")
    assert (
        "The skill call in Activation comes before any other output, for every tier."
        in text
    )
    assert "Do NOT invoke ANY tools" not in text
    assert "No Skill invocation needed" not in text
    assert "A commit or push still needs the person's go, whatever the tier." in text


def test_skill_does_not_say_classification_already_happened():
    text = (_ROOT / "src/superclaude/skills/sc-task-protocol/SKILL.md").read_text(
        encoding="utf-8"
    )
    assert "Already Performed" not in text and "already been performed" not in text
