"""Registration of the ask format check in the source hooks.json (issue 1298, Task 25).

Three entries, each appended to an existing list: `PreToolUse` (matcher for Bash, AskUserQuestion, Write
and Edit), `SubagentStop` (async: it only logs) and `Stop`, all with timeout 5. The plugins mirror is
deliberately not read: it is left as it is.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS
from tests.hooks.git_mode import assert_git_executable

ROOT = Path(__file__).resolve().parents[2]
HOOKS_JSON = ROOT / "src/superclaude/hooks/hooks.json"
SCRIPT = ROOT / "src/superclaude/hooks/scripts/ask-format-check.sh"
COMMAND = "~/.claude/hooks/ask-format-check.sh"
MATCHER = "^(Bash|AskUserQuestion|Write|Edit)$"


def _hooks() -> dict:
    return json.loads(HOOKS_JSON.read_text(encoding="utf-8"))["hooks"]


def _entries(event: str) -> list[tuple[dict, dict]]:
    """``(registration, hook)`` pairs of the event whose command is this script."""
    return [
        (registration, hook)
        for registration in _hooks()[event]
        for hook in registration["hooks"]
        if hook["command"].split(" ")[0] == COMMAND
    ]


def test_pre_tool_use_has_one_entry_with_the_matcher_and_timeout_5():
    ((registration, hook),) = _entries("PreToolUse")
    assert registration["matcher"] == MATCHER
    assert hook == {"type": "command", "command": f"{COMMAND} pre-tool", "timeout": 5}


def test_subagent_stop_has_one_async_entry_with_timeout_5():
    ((registration, hook),) = _entries("SubagentStop")
    assert "matcher" not in registration
    assert hook == {
        "type": "command",
        "command": f"{COMMAND} subagent-stop",
        "timeout": 5,
        "async": True,
    }


def test_stop_has_one_entry_with_timeout_5_and_it_is_not_async():
    ((registration, hook),) = _entries("Stop")
    assert "matcher" not in registration
    assert hook == {"type": "command", "command": f"{COMMAND} stop", "timeout": 5}


def test_the_script_is_registered_on_no_other_event():
    for event in _hooks():
        if event not in ("PreToolUse", "SubagentStop", "Stop"):
            assert not _entries(event), event


def test_the_existing_stop_and_subagent_stop_entries_are_kept():
    stop = [h["command"] for r in _hooks()["Stop"] for h in r["hooks"]]
    assert "~/.claude/hooks/worker-stop-guard.sh" in stop
    sub = [h["command"] for r in _hooks()["SubagentStop"] for h in r["hooks"]]
    assert "~/.claude/hooks/freshness-subagent-stop.sh" in sub


def test_the_script_is_in_freshness_scripts_once():
    assert _FRESHNESS_SCRIPTS.count("ask-format-check.sh") == 1


def test_the_script_is_a_file_with_mode_755():
    assert SCRIPT.is_file()
    assert_git_executable(SCRIPT)
    assert os.access(SCRIPT, os.X_OK)
