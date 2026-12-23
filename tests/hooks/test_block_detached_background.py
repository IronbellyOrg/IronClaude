"""Behavioral tests for block-detached-background.sh (issue 1599, WC-10).

The hook is a PreToolUse(Bash) gate: it blocks (exit 2, two lines on stderr) a Bash call that sets
``run_in_background`` to true and also puts a job behind a lone ``&``, allows everything else (exit 0),
and fails open (exit 0) on any input it cannot judge. Each case runs the real script with a JSON payload on
stdin and HOME inside tmp_path, like tests/hooks/test_require_orca_worktree_agent.py.
"""

from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
from pathlib import Path

import pytest

from tests.hooks.git_mode import assert_git_executable

HOOK = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "superclaude"
    / "hooks"
    / "scripts"
    / "block-detached-background.sh"
)
BASH = shutil.which("bash") or "/bin/bash"

BLOCK_MESSAGE = (
    "DETACHED BACKGROUND JOB BLOCK: this call sets run_in_background and also puts a job behind a lone "
    "`&`, so the tracked task ends at once and nothing watches the job (WC-10).\n"
    "Make the long command itself the background task: remove the `&` (and any setsid or nohup wrapper), "
    "keep run_in_background true, and write its output to a file that you read with a bounded wait "
    "(a time limit and a check that the process still runs).\n"
)


def _run(stdin: bytes, home: Path, env_path: str | None = None):
    env = os.environ.copy()
    env["HOME"] = str(home)
    if env_path is not None:
        env["PATH"] = env_path
    return subprocess.run(
        [BASH, str(HOOK)], input=stdin, capture_output=True, env=env, timeout=10
    )


def _bash(command: str, background: bool | None = True) -> bytes:
    """A Bash payload; ``background`` None leaves ``run_in_background`` out."""
    tool_input: dict = {"command": command}
    if background is not None:
        tool_input["run_in_background"] = background
    return json.dumps({"tool_name": "Bash", "tool_input": tool_input}).encode()


BLOCKED = {
    "trailing": "nohup sleep 100 > out.log 2>&1 &",
    "setsid-nohup": "setsid nohup cmd > f 2>&1 &",
    "subshell": "( cmd ) &",
    "between-commands": "cmd & other",
    "later-line": "echo start\ncmd &",
    "group": "{ cmd; } &",
    "after-and-chain": "a && b && cmd &",
    "wait-is-an-argument": "echo wait &",
    "after-fd-redirect": "cmd >&2 &",
    "no-space-before": "sleep 1& echo x",
    "keyword-as-an-argument-before-wait": "echo if wait &",
    # a real job on the same line as an arithmetic & is still refused
    "job-after-an-arithmetic-expansion": "x=$((a & b)); sleep 100 &",
    "job-after-an-arithmetic-command": "((n & 1)) && sleep 100 &",
    "job-before-an-arithmetic-command": "sleep 100 & ((n & 1))",
}

ALLOWED = {
    "and-and": "a && b",
    "fd-duplicate": "cmd 2>&1",
    "stderr-redirect": "cmd >&2",
    "both-redirect": "cmd &> f",
    "both-append": "cmd &>> f",
    "pipe-stderr": "a |& b",
    "input-duplicate": "cmd <&0",
    "single-quoted": "echo 'a & b'",
    "double-quoted": 'echo "a & b"',
    "escaped": "echo a \\& b",
    "comment": "echo hi # a &",
    "ansi-quoted": "echo $'a&b'",
    "wait-after-job": "sleep 1 & wait",
    "wait-on-a-later-line": "sleep 1 &\nwait",
    "wait-with-pid": "a & b & wait $!",
    "wait-after-brace": "{ a & }; wait",
    "wait-in-if-condition": 'sleep 1 & pid=$!; if wait "$pid"; then echo done; fi',
    "wait-in-loop-body": "sleep 1 &\nwhile true; do wait; break; done",
    "wait-after-negation": "sleep 1 & ! wait $!",
    "no-ampersand": "sleep 100 > out.log 2>&1",
    # a bitwise & inside arithmetic is not a job (Codex finding on pull request 1645)
    "arithmetic-command": "((mask & 1)) && echo hit",
    "arithmetic-command-with-spaces": "(( mask & 1 )); echo done",
    "arithmetic-expansion": "x=$((a & b)); echo $x",
    "arithmetic-nested-parens": "echo $(( (a & b) | (c & d) ))",
    "arithmetic-for-loop": "for ((i = 0; i < 4; i++)); do echo $((i & 1)); done",
    "let-quoted": 'let "x = a & b"; echo $x',
    "arithmetic-never-closed": "echo $((a & b",
}


@pytest.mark.parametrize("command", BLOCKED.values(), ids=BLOCKED.keys())
def test_blocked(command: str, tmp_path: Path) -> None:
    result = _run(_bash(command), tmp_path)
    assert result.returncode == 2, result.stderr.decode()
    assert result.stdout == b""
    assert result.stderr.decode() == BLOCK_MESSAGE
    assert BLOCK_MESSAGE.count("\n") == 2


@pytest.mark.parametrize("background", [False, None], ids=["false", "absent"])
@pytest.mark.parametrize("command", BLOCKED.values(), ids=BLOCKED.keys())
def test_the_same_commands_without_run_in_background_are_allowed(
    command: str, background: bool | None, tmp_path: Path
) -> None:
    result = _run(_bash(command, background), tmp_path)
    assert result.returncode == 0, result.stderr.decode()
    assert result.stdout == b""
    assert result.stderr == b""


@pytest.mark.parametrize("command", ALLOWED.values(), ids=ALLOWED.keys())
def test_allowed(command: str, tmp_path: Path) -> None:
    result = _run(_bash(command), tmp_path)
    assert result.returncode == 0, result.stderr.decode()
    assert result.stdout == b""
    assert result.stderr == b""


FAIL_OPEN = {
    "non-json": b"this is not json",
    "empty-stdin": b"",
    "other-tool": json.dumps(
        {
            "tool_name": "Read",
            "tool_input": {"command": "sleep 1 &", "run_in_background": True},
        }
    ).encode(),
    "no-command": json.dumps(
        {"tool_name": "Bash", "tool_input": {"run_in_background": True}}
    ).encode(),
    "empty-command": _bash(""),
    "background-is-a-string": json.dumps(
        {
            "tool_name": "Bash",
            "tool_input": {"command": "sleep 1 &", "run_in_background": "true"},
        }
    ).encode(),
}


@pytest.mark.parametrize("stdin", FAIL_OPEN.values(), ids=FAIL_OPEN.keys())
def test_fail_open(stdin: bytes, tmp_path: Path) -> None:
    result = _run(stdin, tmp_path)
    assert result.returncode == 0, result.stderr.decode()
    assert result.stdout == b""


def _bin_with(tmp_path: Path, names: list[str]) -> Path:
    """A PATH directory that holds only the named real tools."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name in names:
        real = shutil.which(name)
        assert real, f"{name} is needed on the test host"
        (bin_dir / name).symlink_to(real)
    return bin_dir


def test_fail_open_when_jq_missing(tmp_path: Path) -> None:
    bin_dir = _bin_with(tmp_path, ["awk", "cat"])
    result = _run(_bash("sleep 1 &"), tmp_path, str(bin_dir))
    assert result.returncode == 0
    assert b"block-detached-background: jq not found" in result.stderr


def test_fail_open_when_awk_missing(tmp_path: Path) -> None:
    bin_dir = _bin_with(tmp_path, ["jq", "cat"])
    result = _run(_bash("sleep 1 &"), tmp_path, str(bin_dir))
    assert result.returncode == 0
    assert b"block-detached-background: awk not found" in result.stderr


def test_fail_open_when_scanner_fails(tmp_path: Path) -> None:
    """An awk that prints the verdict word but exits non-zero must not block."""
    bin_dir = _bin_with(tmp_path, ["jq", "cat"])
    fake_awk = bin_dir / "awk"
    fake_awk.write_text("#!/bin/sh\necho detached\nexit 3\n")
    fake_awk.chmod(fake_awk.stat().st_mode | stat.S_IXUSR)
    result = _run(_bash("sleep 1 &"), tmp_path, str(bin_dir))
    assert result.returncode == 0, result.stderr.decode()
    assert result.stderr == b""


def test_the_gate_reads_only_its_standard_input(tmp_path: Path) -> None:
    """No runtime id: the same input gives the same answer whatever the session environment holds."""
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith(("CLAUDE", "ORCA", "IRONCLAUDE"))
    }
    env["HOME"] = str(tmp_path)
    result = subprocess.run(
        [BASH, str(HOOK)],
        input=_bash("sleep 1 &"),
        capture_output=True,
        env=env,
        timeout=10,
    )
    assert result.returncode == 2
    assert result.stderr.decode() == BLOCK_MESSAGE


def test_script_is_executable_and_runs_no_python() -> None:
    assert os.access(HOOK, os.X_OK)
    assert HOOK.read_text().startswith("#!/usr/bin/env bash")
    code = [
        ln for ln in HOOK.read_text().splitlines() if not ln.lstrip().startswith("#")
    ]
    assert not any(w in ("python", "python3", "uv") for ln in code for w in ln.split())


# --- registration in the source hooks.json and the installer list ---------------------------------

HOOKS_JSON = HOOK.parents[1] / "hooks.json"
COMMAND = "~/.claude/hooks/block-detached-background.sh"


def _hooks() -> dict:
    return json.loads(HOOKS_JSON.read_text(encoding="utf-8"))["hooks"]


def _entries(event: str) -> list[tuple[dict, dict]]:
    """``(registration, hook)`` pairs of the event whose command is this script."""
    return [
        (registration, hook)
        for registration in _hooks()[event]
        for hook in registration["hooks"]
        if hook["command"] == COMMAND
    ]


def test_pre_tool_use_has_one_bash_entry_with_timeout_3():
    ((registration, hook),) = _entries("PreToolUse")
    assert registration["matcher"] == "Bash"
    assert hook == {"type": "command", "command": COMMAND, "timeout": 3}


def test_the_script_is_registered_on_no_other_event():
    for event in _hooks():
        if event != "PreToolUse":
            assert not _entries(event), event


def test_the_launch_job_identity_entry_stays_last_and_the_guard_second_to_last():
    pre_tool = _hooks()["PreToolUse"]
    assert (
        pre_tool[-1]["hooks"][0]["command"] == "~/.claude/hooks/launch-job-identity.sh"
    )
    assert (
        pre_tool[-2]["hooks"][0]["command"] == "~/.claude/hooks/launch-level-guard.sh"
    )


def test_the_script_is_in_freshness_scripts_once():
    from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS

    assert _FRESHNESS_SCRIPTS.count("block-detached-background.sh") == 1


def test_the_script_is_a_file_with_mode_755():
    assert HOOK.is_file()
    assert_git_executable(HOOK)
