"""The file-changed hook and the code that read its output stay removed (issue 1775)."""

from __future__ import annotations

import json
import os
import subprocess
import time
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[2] / "src/superclaude/hooks/scripts"
SID = "s1775"


def _run(script: str, payload: dict, home: Path) -> subprocess.CompletedProcess:
    env = {**os.environ, "HOME": str(home), "AUGGIE_FIRST_DISABLE": "1"}
    return subprocess.run(
        ["bash", str(SCRIPTS / script)],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env=env,
        timeout=20,
    )


def _state(home: Path, target: Path, read_age: int | None) -> Path:
    """Write a Read row `read_age` seconds old and a newer change row."""
    state = home / ".claude" / "state"
    state.mkdir(parents=True)
    now = int(time.time())
    if read_age is not None:
        row = {"session_id": SID, "path": str(target), "ts_unix": now - read_age}
        (state / "reads.jsonl").write_text(json.dumps(row) + "\n")
    changes = state / "changes.jsonl"
    changes.write_text(json.dumps({"path": str(target), "ts_unix": now + 5}) + "\n")
    return changes


def _edit(home: Path, target: Path) -> subprocess.CompletedProcess:
    payload = {"session_id": SID, "tool_name": "Edit", "cwd": str(home)}
    payload["tool_input"] = {"file_path": str(target)}
    return _run("freshness-pre-edit.sh", payload, home)


@pytest.fixture
def target(tmp_path: Path) -> Path:
    path = tmp_path / "existing.txt"
    path.write_text("x\n")
    return path


def test_change_row_no_longer_blocks_a_recently_read_file(tmp_path, target):
    _state(tmp_path, target, read_age=60)
    result = _edit(tmp_path, target)
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize(
    ("read_age", "message"),
    [(None, "You have not Read"), (2000, "beyond the 30-minute freshness horizon")],
)
def test_unread_and_old_read_edits_still_block(tmp_path, target, read_age, message):
    _state(tmp_path, target, read_age=read_age)
    result = _edit(tmp_path, target)
    assert result.returncode == 2
    assert message in result.stderr


def test_prompt_note_ignores_and_keeps_the_change_log(tmp_path, target):
    changes = _state(tmp_path, target, read_age=60)
    before = changes.read_text()
    payload = {"session_id": SID, "cwd": str(tmp_path)}
    result = _run("freshness-user-prompt.sh", payload, tmp_path)
    assert result.returncode == 0
    context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
    assert "turn=1" in context
    assert "changed_since_last_turn" not in context
    assert changes.read_text() == before


def test_file_changed_script_is_not_shipped():
    assert not (SCRIPTS / "freshness-file-changed.sh").exists()
