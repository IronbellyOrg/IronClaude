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
from superclaude.cli.coord_watch import policy as watch_policy
from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import ArgvRejected, Policy
from superclaude.cli.main import main
from superclaude.cli.sweep import probes

STARTERS = ("run", "Popen", "call", "check_call", "check_output")
RUN = "run_0123456789ab"
READ_OK = ["orchestration", "run-list", "--json", "--limit", "100"]
SEND_OK = [
    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
    *("--subject", "s", "--body", "b", "--from", "ask-relay", "--json"),
]
CONTROL_OK = ["automations", "list", "--json"]
WATCH_OK = [
    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
    *("--subject", "s", "--body", "b", "--payload", '{"source":"coord-watch"}'),
    *(
        "--from",
        "coord-watch",
    ),  # Orca refuses a send from cron without a sender (X-006)
    "--json",
]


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
    "watch": (lambda: watch_policy.send_runner, WATCH_OK),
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


def _watch_variants():
    swap = lambda i, v: [*WATCH_OK[:i], v, *WATCH_OK[i + 1 :]]  # noqa: E731
    return {
        "type escalation": swap(WATCH_OK.index("status"), "escalation"),
        "to a dispatch": swap(WATCH_OK.index("--to") + 1, "dispatch:x"),
        "to a malformed run id": swap(WATCH_OK.index("--to") + 1, "run:x"),
        "an extra flag": [*WATCH_OK, "--priority", "high"],
        "a second --from": [*WATCH_OK[:-1], "--from", "someone", "--json"],
        "another sender name": swap(WATCH_OK.index("--from") + 1, "someone"),
        "a terminal handle as the sender": swap(
            WATCH_OK.index("--from") + 1, "term_2ccef6e3-5594-458c-bc64-2d3d2b0670ac"
        ),
        "no --from": [*WATCH_OK[: WATCH_OK.index("--from")], "--json"],
        "no --json": WATCH_OK[:-1],
        "no --payload": [
            *WATCH_OK[: WATCH_OK.index("--payload")],
            *WATCH_OK[WATCH_OK.index("--from") :],
        ],
        "a changed verb": swap(1, "check"),
    }


@pytest.mark.parametrize("name", sorted(_watch_variants()))
def test_the_wake_send_refuses_a_changed_argv_before_any_process_starts(started, name):
    with pytest.raises(ArgvRejected):
        watch_policy.send_runner(_watch_variants()[name])

    assert started == []


def test_the_wake_send_runner_is_read_at_call_time(monkeypatch):
    seen = []
    monkeypatch.setattr(orca, "orca_runner", lambda argv: seen.append(argv) or (0, "w"))

    assert watch_policy.send_runner(WATCH_OK) == (0, "w")
    assert seen == [WATCH_OK]


# --- the watcher's Run lookup: one read argv through its own checked runner (issue 1347) ----------

WATCH_READ_OK = ["orchestration", "run-list", "--json", "--limit", "100"]


def test_the_watcher_run_list_reaches_the_shared_runner_once_through_read_runner(
    started,
):
    assert watch_policy.read_runner(WATCH_READ_OK) == (0, "{}")

    assert started == [["/fake/orca", *WATCH_READ_OK]]


def test_the_watcher_runners_refuse_each_others_argv_before_any_process_starts(
    started,
):
    with pytest.raises(ArgvRejected):
        watch_policy.read_runner(WATCH_OK)  # the send argv through the read runner
    with pytest.raises(ArgvRejected):
        watch_policy.send_runner(
            WATCH_READ_OK
        )  # the run-list argv through the send runner

    assert started == []


@pytest.mark.parametrize(
    "argv",
    [
        ["orchestration", "run-list"],  # no --json
        ["orchestration", "run-list", "--json", "--x"],  # an extra flag
        ["orchestration", "run-list", "--json", "--include-remote"],
        ["orchestration", "run-current", "--json"],  # another subcommand
        ["orchestration", "worker-list", "--run", RUN, "--json"],
        [
            "orchestration",
            "check",
            "--run",
            RUN,
            "--json",
        ],  # a read that marks messages read
        ["orchestration", "run-create", "--objective", "x", "--json"],  # a write verb
        ["worktree", "create", "--name", "x"],
        [],
    ],
)
def test_the_watcher_read_runner_refuses_anything_but_run_list(started, argv):
    with pytest.raises(ArgvRejected):
        watch_policy.read_runner(argv)

    assert started == []


def test_the_watcher_read_runner_is_read_at_call_time(monkeypatch):
    seen = []
    monkeypatch.setattr(orca, "orca_runner", lambda argv: seen.append(argv) or (0, "r"))

    assert watch_policy.read_runner(WATCH_READ_OK) == (0, "r")
    assert seen == [WATCH_READ_OK]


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
