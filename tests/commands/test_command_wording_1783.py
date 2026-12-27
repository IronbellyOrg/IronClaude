"""Command texts that claimed what nothing does (issue 1783)."""

from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[2]
_GONE = {
    "agent": "automatically at session start",
    "pm": "--agent",
    "cleanup": "with backup and rollback capabilities",
    "reflect": "is a STOP condition — explicit",
    "sweep": "write any file except the one report",
}


@pytest.mark.parametrize("name", sorted(_GONE))
def test_wording_is_gone_from_both_copies(name):
    for tree in ("src/superclaude", "plugins/superclaude"):
        path = _ROOT / tree / "commands" / f"{name}.md"
        if path.exists():
            assert _GONE[name] not in path.read_text(encoding="utf-8"), path


def test_troubleshoot_lists_the_handoff_flag():
    text = (_ROOT / "src/superclaude/commands/troubleshoot.md").read_text(
        encoding="utf-8"
    )
    assert "| `--diagnosability-handoff` |" in text
