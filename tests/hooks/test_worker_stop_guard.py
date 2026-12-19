"""Tests for the worker Stop guard (issue 950 skeleton, issue 1305 dormant block path).

The script is run for real with ``bash``, one JSON payload on stdin, ``HOME`` in
``tmp_path`` and a ``PATH`` that holds only links to the tools it uses.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

HOOK = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/hooks/scripts/worker-stop-guard.sh"
)
BASH = shutil.which("bash") or "bash"
PAYLOAD = {
    "session_id": "sess-1",
    "stop_hook_active": False,
    "hook_event_name": "Stop",
}


def _bin(tmp_path: Path, with_jq: bool = True) -> Path:
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    for tool in ["cat", "stat", "mkdir", "rm"] + (["jq"] if with_jq else []):
        found = shutil.which(tool)
        assert found, tool
        (bindir / tool).symlink_to(found)
    return bindir


def _state(tmp_path: Path) -> Path:
    return tmp_path / "home" / ".claude" / "state" / "worker-stop"


def _run(
    tmp_path: Path,
    payload=PAYLOAD,
    *,
    handle: str | None = "term_x",
    var: str | None = None,
    mode_file: str | None = None,
    extra_env: dict[str, str] | None = None,
    with_jq: bool = True,
    script: Path = HOOK,
):
    home = tmp_path / "home"
    home.mkdir(exist_ok=True)
    if mode_file is not None:
        _state(tmp_path).mkdir(parents=True, exist_ok=True)
        (_state(tmp_path) / "mode").write_text(mode_file + "\n")
    env = {
        "HOME": str(home),
        "PATH": str(
            _bin(tmp_path, with_jq)
            if not (tmp_path / "bin").exists()
            else tmp_path / "bin"
        ),
    }
    if handle is not None:
        env["ORCA_TERMINAL_HANDLE"] = handle
    if var is not None:
        env["SUPERCLAUDE_WORKER_STOP_GUARD"] = var
    env.update(extra_env or {})
    stdin = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
    done = subprocess.run(
        [BASH, str(script)], input=stdin, capture_output=True, env=env, timeout=10
    )
    assert done.returncode == 0
    assert done.stdout == b""
    return done


def _rows(tmp_path: Path) -> list[dict]:
    log = _state(tmp_path) / "decisions.jsonl"
    assert log.exists()
    return [json.loads(line) for line in log.read_text().splitlines()]


def _faulty_copy(tmp_path: Path, marker: str) -> Path:
    """Copy of the script with one known line replaced by ``exit 7``."""
    text = HOOK.read_text()
    assert text.count(marker) == 1
    copy = tmp_path / "guard-fault.sh"
    copy.write_text(text.replace(marker, "exit 7"))
    return copy


# --- script text -----------------------------------------------------------


def test_script_is_executable_with_version_line_and_passes_bash_n():
    assert os.access(HOOK, os.X_OK)
    lines = HOOK.read_text().splitlines()
    assert lines[0] == "#!/bin/bash"
    assert "# worker-stop-guard-version: 3" in lines[:10]
    assert subprocess.run([BASH, "-n", str(HOOK)]).returncode == 0


def test_script_text_names_only_the_worker_list_verb_and_no_transcript():
    text = HOOK.read_text()
    assert "launch-level" not in text
    assert "transcript_path" not in text
    verbs = set(re.findall(r"orca orchestration ([a-z-]+)", text))
    assert verbs <= {"worker-list"}
    for verb in (
        "send",
        "ask",
        "check",
        "task-list",
        "dispatch-show",
        "heartbeat",
        "status",
    ):
        assert f"orca orchestration {verb}" not in text


NONCE = "0123456789abcdef0123456789abcdef"


def test_the_stop_text_asks_for_worker_done_and_the_brief_shows_the_call():
    """Issue 1446: the report the Stop text asks for is a call the launch brief documents."""
    from superclaude.cli.issue_pipeline import brief

    block = re.search(r"^WSG_BLOCK_TEXT='(.*)'$", HOOK.read_text(), re.M)
    assert block is not None
    assert "send worker_done when you are finished." in block.group(1)
    assert "If worker_done was already sent, answer with one line and stop." in (
        block.group(1)
    )
    text = brief.build(9, "plan", None, NONCE, "full-submit")
    report = [line for line in text.splitlines() if line.startswith("Report:")]
    assert len(report) == 1
    spans = re.findall(r"`(orca orchestration send --from [^`\n]*)`", report[0])
    assert len(spans) == 1 and "--type worker_done" in spans[0]


# --- filters: nothing is written ---------------------------------------------


def test_no_handle_writes_nothing(tmp_path):
    _run(tmp_path, handle=None)
    assert not (tmp_path / "home" / ".claude" / "state").exists()


def test_stop_hook_active_true_writes_nothing(tmp_path):
    _run(tmp_path, {**PAYLOAD, "stop_hook_active": True})
    assert not (_state(tmp_path) / "decisions.jsonl").exists()


def test_agent_id_writes_nothing(tmp_path):
    _run(tmp_path, {**PAYLOAD, "agent_id": "sub-1"})
    assert not (_state(tmp_path) / "decisions.jsonl").exists()


@pytest.mark.parametrize("agent_id", [0, {}, [], False, None, ""])
def test_non_string_or_empty_agent_id_is_logged(tmp_path, agent_id):
    _run(tmp_path, {**PAYLOAD, "agent_id": agent_id})
    assert len(_rows(tmp_path)) == 1


def test_file_off_beats_env_enforce_and_writes_nothing(tmp_path):
    _run(tmp_path, var="enforce", mode_file="off")
    assert not (_state(tmp_path) / "decisions.jsonl").exists()


def test_overlong_mode_line_starting_with_off_is_not_off(tmp_path):
    _run(tmp_path, var="enforce", mode_file="off" + " " * 70 + "junk")
    (row,) = _rows(tmp_path)
    assert (row["mode"], row["mode_source"]) == ("enforce", "env")
    (tmp_path / "second").mkdir()
    _run(tmp_path / "second", mode_file="off" + " " * 70 + "junk")
    (row2,) = _rows(tmp_path / "second")
    assert (row2["mode"], row2["reason_code"]) == ("log", "mode_invalid")


# --- mode resolution ---------------------------------------------------------


@pytest.mark.parametrize(
    ("file_value", "var", "mode", "source", "reason"),
    [
        (None, None, "log", "default", "ok"),
        (None, "enforce", "enforce", "env", "ok"),
        ("enforce", None, "enforce", "file", "ok"),
        ("log", "enforce", "enforce", "env", "ok"),
        ("bogus", None, "log", "file", "mode_invalid"),
        ("OFF", None, "log", "file", "mode_invalid"),
        (None, "bogus", "log", "env", "mode_invalid"),
        # a variable that is set but empty counts as unset (owner decision, PR 981)
        (None, "", "log", "default", "ok"),
        ("enforce", "", "enforce", "file", "ok"),
    ],
)
def test_mode_resolution(tmp_path, file_value, var, mode, source, reason):
    _run(tmp_path, var=var, mode_file=file_value)
    (row,) = _rows(tmp_path)
    assert (row["mode"], row["mode_source"], row["reason_code"]) == (
        mode,
        source,
        reason,
    )
    assert row["decision"] == "allow"


def test_mode_resolution_variable_off_writes_nothing(tmp_path):
    _run(tmp_path, var="off")
    assert not (_state(tmp_path) / "decisions.jsonl").exists()


def test_enforce_mode_never_blocks(tmp_path):
    done = _run(tmp_path, var="enforce")
    assert done.stdout == b""
    assert _rows(tmp_path)[0]["decision"] == "allow"


# --- fail-open envelope ------------------------------------------------------


def test_internal_failure_exits_zero_with_empty_stdout(tmp_path):
    copy = _faulty_copy(tmp_path, "WSG_INPUT=$(cat)")
    _run(tmp_path, script=copy)
    # a state folder that cannot be made: .claude/state is a regular file
    other = tmp_path / "other"
    other.mkdir()
    (other / "home" / ".claude").mkdir(parents=True)
    (other / "home" / ".claude" / "state").write_text("x")
    _run(other)


def test_malformed_stdin_logs_payload_malformed_and_allows(tmp_path):
    _run(tmp_path, b"not json")
    (row,) = _rows(tmp_path)
    assert row["reason_code"] == "payload_malformed"
    assert row["decision"] == "allow"


def test_missing_stop_hook_active_logs_payload_malformed(tmp_path):
    _run(tmp_path, {"session_id": "sess-1"})
    (row,) = _rows(tmp_path)
    assert row["reason_code"] == "payload_malformed"


def test_no_jq_with_handle_logs_jq_missing_row(tmp_path):
    _run(tmp_path, with_jq=False)
    (row,) = _rows(tmp_path)
    assert row["reason_code"] == "jq_missing"
    assert row["decision"] == "allow"


def test_no_jq_without_handle_writes_nothing(tmp_path):
    _run(tmp_path, handle=None, with_jq=False)
    assert not (tmp_path / "home" / ".claude" / "state").exists()


# --- the log row -------------------------------------------------------------

FIELDS = {
    "version",
    "time",
    "session_id",
    "payload_session_id",
    "task_id",
    "dispatch_id",
    "mode",
    "mode_source",
    "mode_file_mtime",
    "signals",
    "decision",
    "reason_code",
    "blocks",
    "would_block",
    "identity_reason",
    "elapsed_ms",
    "orca_exit",
    "ask_message_id",
    "env_session_id",
    "hook_event_name",
    "payload_keys",
    "orca_on_path",
    "env_orca",
    "env_claude_code",
}


def test_row_has_every_field_and_decision_allow_with_unknown_signals(tmp_path):
    _run(tmp_path)
    (row,) = _rows(tmp_path)
    assert set(row) == FIELDS
    assert row["version"] == 1
    assert row["decision"] == "allow"
    assert row["identity_reason"] == "tool_missing"
    assert row["session_id"] == "sess-1"
    assert row["hook_event_name"] == "Stop"
    assert row["signals"] == dict.fromkeys(
        ["identity", "settled", "fenced", "pending_ask", "interrupt"], "unknown"
    )
    assert row["payload_keys"] == ["hook_event_name", "session_id", "stop_hook_active"]


def test_payload_keys_are_names_only_and_values_never_logged(tmp_path):
    payload = {
        **PAYLOAD,
        "transcript_path": "MARK-TRANSCRIPT",
        "last_assistant_message": "MARK-LASTMSG",
    }
    _run(tmp_path, payload)
    text = (_state(tmp_path) / "decisions.jsonl").read_text()
    (row,) = _rows(tmp_path)
    assert {"transcript_path", "last_assistant_message"} <= set(row["payload_keys"])
    assert "MARK-TRANSCRIPT" not in text
    assert "MARK-LASTMSG" not in text


def test_env_names_logged_values_never(tmp_path):
    _run(
        tmp_path,
        handle="MARK-HANDLE",
        extra_env={
            "ORCA_AGENT_HOOK_TOKEN": "MARK-TOKEN",
            "CLAUDE_CODE_SESSION_ID": "csess-9",
            "CLAUDE_CODE_FOO": "MARK-FOO",
        },
    )
    text = (_state(tmp_path) / "decisions.jsonl").read_text()
    (row,) = _rows(tmp_path)
    assert row["env_orca"] == ["ORCA_AGENT_HOOK_TOKEN", "ORCA_TERMINAL_HANDLE"]
    assert row["env_claude_code"] == ["CLAUDE_CODE_FOO", "CLAUDE_CODE_SESSION_ID"]
    assert row["env_session_id"] == "csess-9"
    for marker in ("MARK-HANDLE", "MARK-TOKEN", "MARK-FOO"):
        assert marker not in text


def test_orca_on_path_yes_and_no_without_running_orca(tmp_path):
    (tmp_path / "no").mkdir()
    (tmp_path / "yes").mkdir()
    _run(tmp_path / "no")
    assert _rows(tmp_path / "no")[0]["orca_on_path"] == "no"
    bindir = _bin(tmp_path / "yes")
    marker = tmp_path / "orca-ran"
    fake = bindir / "orca"
    fake.write_text(f"#!/bin/sh\ntouch {marker}\n")
    fake.chmod(0o755)
    _run(tmp_path / "yes")
    assert _rows(tmp_path / "yes")[0]["orca_on_path"] == "yes"
    assert not marker.exists()


def test_invalid_session_id_is_logged_as_null(tmp_path):
    _run(tmp_path, {**PAYLOAD, "session_id": "bad id!"})
    (row,) = _rows(tmp_path)
    assert row["session_id"] is None
    assert row["payload_session_id"] is None


def test_two_stops_write_two_rows(tmp_path):
    _run(tmp_path)
    _run(tmp_path)
    assert len(_rows(tmp_path)) == 2


def test_elapsed_ms_is_a_non_negative_integer_or_null(tmp_path):
    _run(tmp_path)
    (row,) = _rows(tmp_path)
    value = row["elapsed_ms"]
    assert value is None or (isinstance(value, int) and value >= 0)


def test_state_folder_0700_and_log_0600(tmp_path):
    _run(tmp_path)
    assert (_state(tmp_path).stat().st_mode & 0o777) == 0o700
    assert ((_state(tmp_path) / "decisions.jsonl").stat().st_mode & 0o777) == 0o600


# --- rotation and write guards ------------------------------------------------


def _big_log(tmp_path):
    state = _state(tmp_path)
    state.mkdir(parents=True)
    old = '{"old":"' + "a" * (1048576 - 11) + '"}\n'
    assert len(old) == 1048576
    (state / "decisions.jsonl").write_text(old)
    return state, old


def _files(state):
    return sorted(p.name for p in state.glob("decisions.jsonl*"))


def _numbered(state, n, text):
    (state / f"decisions.jsonl.{n}").write_text(text)


def test_a_full_log_is_never_renamed_the_next_numbered_file_starts(tmp_path):
    state, old = _big_log(tmp_path)
    inode = (state / "decisions.jsonl").stat().st_ino
    _run(tmp_path)
    assert (state / "decisions.jsonl").stat().st_ino == inode
    assert (state / "decisions.jsonl").read_text() == old
    assert _files(state) == ["decisions.jsonl", "decisions.jsonl.1"]
    assert len((state / "decisions.jsonl.1").read_text().splitlines()) == 1
    _run(tmp_path)
    assert len((state / "decisions.jsonl.1").read_text().splitlines()) == 2


def test_stops_append_to_the_highest_number_in_numeric_order(tmp_path):
    state = _state(tmp_path)
    state.mkdir(parents=True)
    (state / "decisions.jsonl").write_text("zero\n")
    _numbered(state, 2, "two\n")
    _numbered(state, 10, "ten\n")
    _run(tmp_path)
    assert len((state / "decisions.jsonl.10").read_text().splitlines()) == 2
    assert (state / "decisions.jsonl.2").read_text() == "two\n"
    assert (state / "decisions.jsonl").read_text() == "zero\n"


def test_only_the_newest_three_numbers_are_kept(tmp_path):
    state = _state(tmp_path)
    state.mkdir(parents=True)
    (state / "decisions.jsonl").write_text("g0\n")
    for n in (1, 2, 3):
        _numbered(state, n, f"g{n}\n")
    big = '{"old":"' + "a" * (1048576 - 11) + '"}\n'
    _numbered(state, 4, big)
    _run(tmp_path)
    assert _files(state) == [
        "decisions.jsonl.3",
        "decisions.jsonl.4",
        "decisions.jsonl.5",
    ]
    assert (state / "decisions.jsonl.4").read_text() == big


def test_a_writer_paused_between_open_and_write_loses_no_row(tmp_path):
    state, old = _big_log(tmp_path)
    paused = open(state / "decisions.jsonl", "a")  # opened before any rotation
    try:
        _run(tmp_path)
        _run(tmp_path)
        paused.write('{"late":1}\n')
        paused.flush()
    finally:
        paused.close()
    assert (state / "decisions.jsonl").read_text() == old + '{"late":1}\n'
    assert len((state / "decisions.jsonl.1").read_text().splitlines()) == 2


def test_parallel_stops_at_the_limit_lose_no_row_and_keep_the_old_log(tmp_path):
    state, old = _big_log(tmp_path)
    bindir = _bin(tmp_path)
    procs = [
        subprocess.Popen(
            [BASH, str(HOOK)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            env={
                "HOME": str(tmp_path / "home"),
                "PATH": str(bindir),
                "ORCA_TERMINAL_HANDLE": "term_x",
            },
        )
        for _ in range(8)
    ]
    for proc in procs:
        proc.communicate(json.dumps(PAYLOAD).encode(), timeout=20)
        assert proc.returncode == 0
    assert (state / "decisions.jsonl").read_text() == old
    rows = sum(
        1
        for name in _files(state)
        for line in (state / name).read_text().splitlines()
        if line.startswith('{"version"')
    )
    assert rows == 8


def test_symlinked_log_file_is_not_written(tmp_path):
    state = _state(tmp_path)
    state.mkdir(parents=True)
    victim = tmp_path / "victim.txt"
    victim.write_text("keep\n")
    (state / "decisions.jsonl").symlink_to(victim)
    _run(tmp_path)
    assert victim.read_text() == "keep\n"


def test_symlinked_state_folder_is_not_written(tmp_path):
    state = _state(tmp_path)
    state.parent.mkdir(parents=True)
    victim_dir = tmp_path / "victim-dir"
    victim_dir.mkdir()
    state.symlink_to(victim_dir)
    _run(tmp_path)
    assert list(victim_dir.iterdir()) == []


def test_hook_never_writes_the_mode_file(tmp_path):
    _run(tmp_path, mode_file="bogus")
    mode = _state(tmp_path) / "mode"
    before = (mode.read_bytes(), mode.stat().st_mtime_ns)
    _run(tmp_path)
    assert (mode.read_bytes(), mode.stat().st_mtime_ns) == before
    assert mode.read_text() == "bogus\n"


def test_hook_never_touches_launch_level_state(tmp_path):
    sentinel = tmp_path / "home" / ".claude" / "state" / "launch-level" / "sentinel"
    sentinel.parent.mkdir(parents=True)
    sentinel.write_text("keep\n")
    before = sentinel.stat().st_mtime_ns
    _run(tmp_path)
    assert sentinel.read_text() == "keep\n"
    assert sentinel.stat().st_mtime_ns == before
    assert sorted(p.name for p in sentinel.parent.iterdir()) == ["sentinel"]
