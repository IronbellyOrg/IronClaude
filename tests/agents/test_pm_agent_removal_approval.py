"""The project manager agent asks before it removes documents (issue 1783)."""

import re
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("tree", ["src/superclaude", "plugins/superclaude"])
def test_pm_agent_needs_approval_to_remove(tree):
    text = (_ROOT / tree / "agents/pm-agent.md").read_text(encoding="utf-8")
    assert "Never delete, archive, move or merge a document on your own." in text
    assert not re.search(r"(?m)^\s*- (Delete|Archive|Merge) ", text)
    assert not re.search(r"(?m)(^\s*(\d\.|-)|→) Move docs/|Scheduled activation", text)
    assert "auto-activated" not in text.lower() and "auto-triggered" not in text.lower()
