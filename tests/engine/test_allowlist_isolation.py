"""One policy per caller (issue 1210, Task 15 of the Stage 1 plan).

The ask read check refuses every argv only the sweep policy allows, the sweep check refuses every
argv only an ask policy allows, and neither read path lets through a send, an ``automations create``,
a worker termination, ``--include-remote`` or a shell string. Every check runs with the process
starters patched to fail the test, so a refusal is proved to come before any process.
"""

from __future__ import annotations

import os
import subprocess

import pytest

from superclaude.cli.asks import module as ask_module
from superclaude.cli.engine import registry
from superclaude.cli.engine.allowlist import ArgvRejected, check
from superclaude.cli.sweep import probes

RUN = "run_0123456789ab"
SAMPLES = {
    "<run>": RUN,
    "<dispatch>": "ctx_0123456789ab",
    "<limit>": "50",
    "<cursor>": "abc",
}
SEND = [
    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
    *("--subject", "s", "--body", "b", "--from", "ask-relay", "--json"),
]
# the shape of the old ``automations create`` (issue 1399: nothing in the product builds it any more)
CREATE = [
    "automations",
    "create",
    "--name",
    "ironclaude-ask-net",
    "--workspace",
    "id:abc",
]
NOT_READS = {
    "send": SEND,
    "automations create": CREATE,
    "automations list": ["automations", "list", "--json"],
    "worker termination": [
        "orchestration",
        "worker-stop",
        "--dispatch",
        "ctx_0123456789ab",
    ],
    "terminal stop": ["terminal", "stop", "--terminal", "t1", "--json"],
    "include-remote (run-list)": [
        "orchestration",
        "run-list",
        "--json",
        "--include-remote",
    ],
    "include-remote (worktree ps)": ["worktree", "ps", "--json", "--include-remote"],
    "shell string": ["orchestration run-list --json"],
    "shell command": ["sh", "-c", "orchestration run-list --json"],
    "shell in a token": ["orchestration", "run-list", "--json; id"],
    "command substitution": ["orchestration", "run-list", "$(id)"],
}


@pytest.fixture(autouse=True)
def no_process(monkeypatch):
    def fail(*args, **kw):
        raise AssertionError("a process was started")

    for name in ("run", "Popen", "call", "check_call", "check_output"):
        monkeypatch.setattr(subprocess, name, fail)
    for name in ("system", "execv", "execvp", "posix_spawn", "fork"):
        if hasattr(os, name):
            monkeypatch.setattr(os, name, fail)


def instances(template):
    return tuple(SAMPLES.get(token, token) for token in template)


def sweep_orca_refuses(argv) -> bool:
    try:
        probes.check_orca_argv(tuple(argv))
    except ValueError:
        return True
    return False


def sweep_git_refuses(argv) -> bool:
    try:
        probes.check_git_args(tuple(argv))
    except ValueError:
        return True
    return False


def test_every_sweep_orca_argv_is_refused_by_the_ask_read_check():
    for template in probes.ALLOWED_ORCA:
        argv = instances(template)
        probes.check_orca_argv(argv)  # the sweep allows it: the vector is real
        with pytest.raises(ArgvRejected):
            check(ask_module.ASK_READ_ORCA, argv)


def test_every_sweep_git_argv_is_refused_by_the_ask_git_check():
    for argv in probes.ALLOWED_GIT:
        with pytest.raises(ArgvRejected):
            check(ask_module.ASK_READ_GIT, argv)


def test_the_decision_ledger_worktree_read_is_not_a_sweep_read_and_no_sweep_read_is_its_vector():
    argv = ["-C", "/srv/checkout", "worktree", "list", "--porcelain"]
    assert sweep_git_refuses(argv)
    check(ask_module.ASK_WORKTREE_GIT, argv)
    for sweep_argv in probes.ALLOWED_GIT:
        with pytest.raises(ArgvRejected):
            check(ask_module.ASK_WORKTREE_GIT, sweep_argv)
    with pytest.raises(ArgvRejected):
        check(ask_module.ASK_READ_GIT, argv)


def test_the_ask_read_argv_are_refused_by_the_sweep_checks():
    assert sweep_orca_refuses(("orchestration", "run-list", "--json", "--limit", "100"))
    assert sweep_git_refuses(("remote", "get-url", "origin"))
    check(
        ask_module.ASK_READ_ORCA,
        ("orchestration", "run-list", "--json", "--limit", "100"),
    )  # and allowed here
    check(ask_module.ASK_READ_GIT, ("remote", "get-url", "origin"))


def test_the_ask_control_and_send_argv_are_refused_by_the_sweep_check():
    for argv in (SEND, CREATE, ["automations", "list", "--json"]):
        assert sweep_orca_refuses(argv)


@pytest.mark.parametrize("name", sorted(NOT_READS))
def test_neither_read_path_lets_through(name):
    argv = NOT_READS[name]
    with pytest.raises(ArgvRejected):
        check(ask_module.ASK_READ_ORCA, argv)
    with pytest.raises(ArgvRejected):
        check(ask_module.ASK_READ_GIT, argv)
    assert sweep_orca_refuses(argv)
    assert sweep_git_refuses(argv)


def test_the_ask_policies_are_not_each_others_vectors():
    allowed = {
        "read": (
            ask_module.ASK_READ_ORCA,
            ["orchestration", "run-list", "--json", "--limit", "100"],
        ),
        "control": (ask_module.ASK_CONTROL, ["automations", "list", "--json"]),
        "send": (ask_module.ASK_SEND, SEND),
    }
    for own, (policy, argv) in allowed.items():
        check(policy, argv)
        for other, (other_policy, _) in allowed.items():
            if other != own:
                with pytest.raises(ArgvRejected):
                    check(other_policy, argv)


def test_the_senders_terminal_forms_are_in_no_other_jobs_list():
    specs = {spec.name: spec for spec in registry.modules()}
    forms = specs.pop("unstick").allowlist.orca
    own = [t for t in forms if t[0] == "terminal" or "unstick" in t]
    assert len(own) == 7  # six terminal forms and the report send
    for name, spec in specs.items():
        assert not set(own) & set(spec.allowlist.orca), name
