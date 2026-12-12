"""A rejected argv starts no process (issue 1210, Task 16, repointed at the live runners in Task 17).

Every process starter is patched to count. The three checked ask runners (``relay.read_runner``,
``relay.send_runner`` and ``commands.control_runner``) refuse an argv outside their policy before
the shared ``orca_runner`` is reached, and an allowed argv reaches it once. A refusal on the lookup
of the project Run leaves ``asks relay --check`` at exit 0 (fail open).
"""

from __future__ import annotations

import os
import subprocess

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import commands, relay
from superclaude.cli.asks.policy import checked_runner
from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import ArgvRejected, Policy
from superclaude.cli.main import main
from superclaude.cli.sweep import probes

STARTERS = ("run", "Popen", "call", "check_call", "check_output")
RUN = "run_0123456789ab"
READ_OK = ["orchestration", "run-list", "--json"]
SEND_OK = [
    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
    *("--subject", "s", "--body", "b", "--json"),
]
CONTROL_OK = ["automations", "list", "--json"]


@pytest.fixture
def started(monkeypatch):
    calls: list[list[str]] = []

    def count(argv, *args, **kw):
        calls.append(list(argv))
        return subprocess.CompletedProcess(argv, 0, stdout="{}", stderr="")

    for name in STARTERS:
        monkeypatch.setattr(subprocess, name, count)
    for name in ("system", "execv", "execvp", "posix_spawn"):
        if hasattr(os, name):
            monkeypatch.setattr(os, name, lambda *a, **k: calls.append(["os"]))
    monkeypatch.setattr(orca, "orca_binary_path", lambda: "/fake/orca")
    return calls


LIVE = {
    "read": (lambda: relay.read_runner, READ_OK),
    "send": (lambda: relay.send_runner, SEND_OK),
    "control": (lambda: commands.control_runner, CONTROL_OK),
}


@pytest.mark.parametrize("which", sorted(LIVE))
@pytest.mark.parametrize(
    "argv",
    [
        ["worktree", "create", "--name", "x"],
        ["orchestration", "run-list", "--json", "--include-remote"],
        ["orchestration run-list --json"],
        ["orchestration", "worker-stop", "--dispatch", "ctx_0123456789ab"],
        [],
    ],
)
def test_a_rejected_argv_starts_no_process(started, which, argv):
    runner = LIVE[which][0]()

    with pytest.raises(ArgvRejected):
        runner(argv)

    assert started == []


@pytest.mark.parametrize("which", sorted(LIVE))
def test_an_allowed_argv_reaches_the_shared_runner_once(started, which):
    runner, argv = LIVE[which][0](), LIVE[which][1]

    assert runner(argv) == (0, "{}")

    assert started == [["/fake/orca", *argv]]


@pytest.mark.parametrize("which", sorted(LIVE))
def test_each_runner_refuses_the_argv_of_the_others(started, which):
    runner = LIVE[which][0]()
    for other, (_, argv) in LIVE.items():
        if other != which:
            with pytest.raises(ArgvRejected):
                runner(argv)
    assert started == []


def test_the_runner_is_read_at_call_time(monkeypatch):
    seen = []
    monkeypatch.setattr(
        relay, "orca_runner", lambda argv: seen.append(argv) or (0, "x")
    )
    monkeypatch.setattr(
        commands, "orca_runner", lambda argv: seen.append(argv) or (0, "y")
    )

    assert relay.read_runner(READ_OK) == (0, "x")
    assert relay.send_runner(SEND_OK) == (0, "x")
    assert commands.control_runner(CONTROL_OK) == (0, "y")
    assert seen == [READ_OK, SEND_OK, CONTROL_OK]


def test_a_refusal_on_the_project_run_lookup_leaves_check_at_exit_0(
    started, monkeypatch
):
    def no_binding(budget):
        raise probes.BindingError(f"{commands.NO_BINDING_PREFIX} to this terminal")

    refuse_all = checked_runner(Policy(()), lambda: relay.orca_runner)
    monkeypatch.setattr(commands.probes, "bind_run", no_binding)
    monkeypatch.setattr(relay, "origin_repo_name", lambda: ("IronClaude", ""))
    monkeypatch.setattr(relay, "read_runner", refuse_all)

    result = CliRunner().invoke(main, ["asks", "relay", "--check"])

    assert result.exit_code == 0, result.stderr  # fails open: the agent runs
    assert "pass --run" in result.stderr
    assert started == []
