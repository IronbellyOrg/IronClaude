"""Registration of the worker Stop guard in the source hooks.json (issue 950, W1).

One registration under `Stop`, timeout 5, no matcher, no async, and no onFailure key
anywhere in the file. The plugins mirror is deliberately not read: whether the hook
belongs there is an open owner point.
"""

from __future__ import annotations

import json
from pathlib import Path

from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS

ROOT = Path(__file__).resolve().parents[2]
HOOKS_JSON = ROOT / "src/superclaude/hooks/hooks.json"
GUARD = "~/.claude/hooks/worker-stop-guard.sh"


def _hooks() -> dict:
    return json.loads(HOOKS_JSON.read_text(encoding="utf-8"))["hooks"]


def _guard_entries(registrations: list[dict]) -> list[dict]:
    return [
        hook
        for registration in registrations
        for hook in registration["hooks"]
        if hook["command"] == GUARD
    ]


def test_stop_registered_once_with_timeout_5_and_no_matcher():
    registrations = _hooks()["Stop"]
    (hook,) = _guard_entries(registrations)
    assert hook == {"type": "command", "command": GUARD, "timeout": 5}
    for registration in registrations:
        assert "matcher" not in registration
    assert "async" not in hook


def test_worker_stop_guard_is_registered_on_no_other_event():
    for event, registrations in _hooks().items():
        if event != "Stop":
            assert not _guard_entries(registrations), event


def test_no_on_failure_key_anywhere():
    assert "onFailure" not in HOOKS_JSON.read_text(encoding="utf-8")


def test_script_is_listed_in_freshness_scripts():
    assert _FRESHNESS_SCRIPTS.count("worker-stop-guard.sh") == 1
    assert (ROOT / "src/superclaude/hooks/scripts/worker-stop-guard.sh").is_file()
