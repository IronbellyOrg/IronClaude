"""Enforce mode must block only a worker with an open dispatch (issue 1305).

Every case here runs the real script with ``SUPERCLAUDE_WORKER_STOP_GUARD=enforce``
(except the invalid-mode-file case, which must leave the variable unset) and checks the
stop is allowed: exit status 0, empty stdout, and no ``blocks`` folder. The last test
shows that the same set-up with an open row does block, so a script that always blocked
would fail the allow tests. ``HOME`` and ``PATH`` live in ``tmp_path``; ``PATH`` holds only
links to the tools the script uses plus a fake ``orca``.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

HOOK = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/hooks/scripts/worker-stop-guard.sh"
)
FIXTURE = json.loads(
    (Path(__file__).parent / "fixtures/worker_stop/orca-worker-list.json").read_text()
)
BASH = shutil.which("bash") or "bash"
OPEN = "term_00000000-0000-4000-8000-000000000001"
DONE = "term_00000000-0000-4000-8000-000000000002"
FAILED = "term_00000000-0000-4000-8000-000000000003"
NOBODY = "term_00000000-0000-4000-8000-0000000000ff"
PAYLOAD = {"session_id": "sess-1", "stop_hook_active": False, "hook_event_name": "Stop"}
ALL_TOOLS = ["cat", "stat", "mkdir", "rm", "jq", "timeout", "head"]
HEALTHY = {"mode": "pages", "pages": [FIXTURE]}

FAKE = """#!{python}
import json, os, sys, time
cfg = json.load(open(os.environ["FAKE_CFG"]))
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps(sys.argv[1:]) + "\\n")
mode = cfg["mode"]
if mode == "pages":
    print(json.dumps(cfg["pages"][0]))
elif mode == "exit":
    sys.exit(cfg["code"])
elif mode == "garbage":
    print("this is not json")
elif mode == "sleep":
    time.sleep(30)
"""


def _state(tmp_path: Path) -> Path:
    return tmp_path / "home" / ".claude" / "state" / "worker-stop"


def _stop(
    tmp_path: Path,
    cfg=HEALTHY,
    *,
    handle: str | None = OPEN,
    payload=PAYLOAD,
    tools=ALL_TOOLS,
    orca: bool = True,
    mode_file: str | None = None,
    var: str | None = "enforce",
):
    """Run the script once in ``tmp_path``; links tools once per test home."""
    home = tmp_path / "home"
    home.mkdir(parents=True, exist_ok=True)
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    for tool in tools:
        link = bindir / tool
        if not link.exists():
            found = shutil.which(tool)
            assert found, tool
            link.symlink_to(found)
    if orca:
        fake = bindir / "orca"
        fake.write_text(FAKE.format(python=sys.executable))
        fake.chmod(0o755)
    cfgfile = tmp_path / "cfg.json"
    cfgfile.write_text(json.dumps(cfg))
    log = tmp_path / "orca.log"
    if mode_file is not None:
        _state(tmp_path).mkdir(parents=True, exist_ok=True)
        (_state(tmp_path) / "mode").write_text(mode_file + "\n")
    env = {
        "HOME": str(home),
        "PATH": str(bindir),
        "FAKE_CFG": str(cfgfile),
        "FAKE_LOG": str(log),
    }
    if handle is not None:
        env["ORCA_TERMINAL_HANDLE"] = handle
    if var is not None:
        env["SUPERCLAUDE_WORKER_STOP_GUARD"] = var
    stdin = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
    start = time.monotonic()
    done = subprocess.run(
        [BASH, str(HOOK)], input=stdin, capture_output=True, env=env, timeout=20
    )
    seconds = time.monotonic() - start
    calls = log.read_text().splitlines() if log.exists() else []
    rows_file = _state(tmp_path) / "decisions.jsonl"
    rows = (
        [json.loads(line) for line in rows_file.read_text().splitlines()]
        if rows_file.is_file()
        else []
    )
    return done, rows, calls, seconds


# Cases in which a stop must be allowed in enforce mode. Each value is the keyword
# arguments of ``_stop``; the names say which allow rule is being shown.
CASES = {
    "no_terminal_handle": {"handle": None},
    "stop_hook_active_true": {"payload": {**PAYLOAD, "stop_hook_active": True}},
    "non_empty_agent_id": {"payload": {**PAYLOAD, "agent_id": "sub-1"}},
    "mode_file_off_beats_variable_enforce": {"mode_file": "off"},
    "handle_with_no_row": {"handle": NOBODY},
    "completed_row": {"handle": DONE},
    "failed_row": {"handle": FAILED},
    "orca_exits_non_zero": {"cfg": {"mode": "exit", "code": 3}},
    "orca_returns_non_json": {"cfg": {"mode": "garbage"}},
    "orca_sleeps_past_the_deadline": {"cfg": {"mode": "sleep"}},
    "orca_missing_from_path": {
        "tools": [t for t in ALL_TOOLS if t != "orca"],
        "orca": False,
    },
    "jq_missing_from_path": {"tools": [t for t in ALL_TOOLS if t != "jq"]},
    "malformed_stdin": {"payload": b"not json"},
}
# Cases in which the script must not call Orca at all.
NO_ORCA_CALL = {
    "no_terminal_handle",
    "stop_hook_active_true",
    "non_empty_agent_id",
    "mode_file_off_beats_variable_enforce",
    "orca_missing_from_path",
    "jq_missing_from_path",
    "malformed_stdin",
}


@pytest.mark.parametrize("case", list(CASES))
def test_enforce_allows(tmp_path, case):
    done, _, calls, seconds = _stop(tmp_path, **CASES[case])
    assert done.returncode == 0
    assert done.stdout == b""
    assert not (_state(tmp_path) / "blocks").exists()
    if case in NO_ORCA_CALL:
        assert calls == []
    if case == "orca_sleeps_past_the_deadline":
        assert seconds < 5


def test_invalid_mode_file_with_no_variable_is_log_and_allows(tmp_path):
    # With the variable unset the file decides. A bad value is log, never enforce, so an
    # open row is logged and allowed. (Setting the variable would override the file.)
    done, rows, _, _ = _stop(tmp_path, mode_file="bogus", var=None)
    assert done.returncode == 0
    assert done.stdout == b""
    assert not (_state(tmp_path) / "blocks").exists()
    (row,) = rows
    assert (row["mode"], row["reason_code"]) == ("log", "mode_invalid")
    assert row["decision"] == "allow"


def test_enforce_with_an_open_row_and_a_healthy_orca_blocks(tmp_path):
    # The allow tests above only mean something if this set-up blocks.
    done, rows, calls, _ = _stop(tmp_path)
    assert done.returncode == 0
    (line,) = done.stdout.decode().splitlines()
    out = json.loads(line)
    assert out["decision"] == "block"
    assert len(calls) == 1
    assert (_state(tmp_path) / "blocks").is_dir()
    (row,) = rows
    assert (row["decision"], row["blocks"]) == ("block", 1)


def test_enforce_allows_and_frees_the_slot_when_the_row_cannot_be_written(tmp_path):
    # A folder where decisions.jsonl should be makes every append fail. The stop must be
    # allowed (no block line), and the slot taken for the block must be given back, so
    # the next stop with a working log still gets block number 1.
    log = _state(tmp_path) / "decisions.jsonl"
    log.mkdir(parents=True)
    done, rows, calls, _ = _stop(tmp_path)
    assert done.returncode == 0
    assert done.stdout == b""
    assert rows == []
    assert len(calls) == 1
    assert list((_state(tmp_path) / "blocks").iterdir()) == []
    log.rmdir()
    done, rows, _, _ = _stop(tmp_path)
    assert json.loads(done.stdout.decode())["decision"] == "block"
    (row,) = rows
    assert (row["decision"], row["blocks"]) == ("block", 1)
