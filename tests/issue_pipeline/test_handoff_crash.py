"""Task 6: a kill at the worst moment leaves a handoff record that stays valid.

Same style as test_approval_crash.py: a child process does the write and is
killed (SIGKILL) before it can finish; the parent then reads the disk.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

from superclaude.cli.issue_pipeline import handoff as ho
from superclaude.cli.issue_pipeline import start_mark

T = "2026-12-01T10:00:00Z"
H = "ab" * 32
NONCE = "0123456789abcdef" * 2
RESERVE = {
    "cleanup.claim": "retired",
    "cleanup.by": "coord_1",
    "cleanup.at": T,
    "execution.nonce": NONCE,
    "execution.start_intent_id": "intent_1",
}


def _fields() -> dict[str, Any]:
    return {
        "repo": "Owner/repo",
        "issue": 9,
        "stage": "implement",
        "level": "full",
        "worktree_path": "/tmp/wt/issue-9",
        "worktree_key": "wt-key-9",
        "branch": "me/issue-9",
        "claim": {
            "operation_id": None,
            "session_id": "sess_1",
            "terminal": "term_1",
            "started_at": T,
        },
        "inputs": {
            name: {"path": f".dev/issues/9/{name}", "sha256": H}
            for name in ho.INPUT_NAMES
        },
        "worktree": {"status": "reused", "first_tab": "closed", "warnings": []},
        "outcome": "ready",
        "reason": None,
    }


def _killed_after(code: str, directory: Path) -> None:
    """Run ``code`` (with ``ho`` and ``d`` bound) in a child; it SIGKILLs itself at the end."""
    script = (
        "import os, signal\n"
        "from pathlib import Path\n"
        "from superclaude.cli.issue_pipeline import handoff as ho\n"
        "from superclaude.cli.issue_pipeline import start_mark\n"
        # the child reads and writes start marks in the test's temporary account home
        f"start_mark._account_home = lambda: Path({str(start_mark._account_home())!r})\n"
        f"d = {str(directory)!r}\n"
        f"{code}\n"
        "os.kill(os.getpid(), signal.SIGKILL)\n"
    )
    proc = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, timeout=60
    )
    assert proc.returncode == -9, proc.stderr.decode()[-300:]


def _made(tmp_path: Path) -> tuple[str, Path]:
    res = ho.create(tmp_path, _fields())
    assert res["status"] == "written"
    return res["handoff_id"], tmp_path / "handoff" / f"{res['handoff_id']}.json"


def test_a_kill_between_the_intent_and_the_progress_write_blocks_a_second_start(
    tmp_path: Path,
) -> None:
    hid, path = _made(tmp_path)
    before = path.read_bytes()
    code = (
        "def die(*a, **k):\n"
        "    os.kill(os.getpid(), signal.SIGKILL)\n"
        "ho._rewrite = die\n"
        f"ho.mark(d, {hid!r}, 1, 'start-reserved', {RESERVE!r})\n"
    )
    _killed_after(code, tmp_path)
    intent = tmp_path / "handoff" / f"{hid}.start-intent"
    assert intent.is_file()
    assert path.read_bytes() == before
    (rec,) = ho.read_all(tmp_path)
    assert (rec["state"], rec["revision"]) == ("handed-off", 1)
    res = ho.mark(tmp_path, hid, 1, "start-reserved", RESERVE)
    assert (res["status"], res["reason"]) == ("blocked", "intent-exists")
    assert intent.is_file()
    assert path.read_bytes() == before


def test_a_kill_between_the_temp_write_and_the_replace_keeps_the_old_record(
    tmp_path: Path,
) -> None:
    hid, path = _made(tmp_path)
    before = path.read_bytes()
    code = (
        "def die(*a, **k):\n"
        "    os.kill(os.getpid(), signal.SIGKILL)\n"
        "os.replace = die\n"
        f"ho.mark(d, {hid!r}, 1, None, {{'coordinator_id': 'c1'}})\n"
    )
    _killed_after(code, tmp_path)
    assert path.read_bytes() == before
    (rec,) = ho.read_all(tmp_path)  # the stray temp file is not a record
    assert (rec["state"], rec["revision"], rec["coordinator_id"]) == (
        "handed-off",
        1,
        None,
    )
    # the next writer is not blocked by the dead one
    res = ho.mark(tmp_path, hid, 1, None, {"coordinator_id": "c1"})
    assert (res["status"], res["revision"]) == ("written", 2)


def test_a_kill_between_the_temp_write_and_the_link_of_a_create_leaves_nothing(
    tmp_path: Path,
) -> None:
    code = (
        "import json\n"
        f"f = json.loads({json.dumps(json.dumps(_fields()))})\n"
        "def die(*a, **k):\n"
        "    os.kill(os.getpid(), signal.SIGKILL)\n"
        "os.link = die\n"
        "ho.create(d, f)\n"
    )
    _killed_after(code, tmp_path)
    assert ho.read_all(tmp_path) == []
    assert not list((tmp_path / "handoff").glob("*.json"))
    assert ho.create(tmp_path, _fields())["status"] == "written"


def test_a_kill_after_a_create_leaves_a_valid_record(tmp_path: Path) -> None:
    code = (
        "import json\n"
        f"f = json.loads({json.dumps(json.dumps(_fields()))})\n"
        "ho.create(d, f)\n"
    )
    _killed_after(code, tmp_path)
    (rec,) = ho.read_all(tmp_path)
    assert rec["state"] == "handed-off"


@pytest.mark.parametrize("target", ["start-reserved"])
def test_a_refused_mark_leaves_no_intent_even_after_a_crash_elsewhere(
    tmp_path: Path, target: str
) -> None:
    hid, _ = _made(tmp_path)
    with pytest.raises(ho.HandoffError):
        ho.mark(tmp_path, hid, 1, target, {"execution.nonce": "bad"})
    assert not list((tmp_path / "handoff").glob("*.start-intent"))
