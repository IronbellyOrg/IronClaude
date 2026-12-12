"""The ask policies (issue 1210, Task 15 of the Stage 1 plan): accepted vectors and refusals.

Each ask policy accepts the argv the ask code really builds and refuses an extra token, a reordered
token and a malformed placeholder. ``ArgvRejected`` is an ``OSError`` so the ask path fails open.
"""

from __future__ import annotations

import pytest

from superclaude.cli.asks import module as ask_module
from superclaude.cli.asks import net, relay
from superclaude.cli.engine.allowlist import ArgvRejected, Policy, check

RUN = "run_0123456789ab"
READ = ask_module.ASK_READ_ORCA
GIT = ask_module.ASK_READ_GIT
CONTROL = ask_module.ASK_CONTROL
SEND = ask_module.ASK_SEND


def send_args(subject: str, body: str, to: str = f"run:{RUN}") -> list[str]:
    return [
        *("orchestration", "send", "--to", to, "--type", "status"),
        *("--subject", subject, "--body", body, "--json"),
    ]


def test_rejection_is_an_oserror_and_never_a_valueerror():
    assert issubclass(ArgvRejected, OSError)
    assert not issubclass(ArgvRejected, ValueError)


def test_a_rejection_is_caught_where_discover_project_run_catches_oserror(monkeypatch):
    def reject(args):
        check(READ, ["orchestration", "run-list"])  # raises ArgvRejected

    monkeypatch.setattr(relay, "origin_repo_name", lambda: ("IronClaude", ""))
    monkeypatch.setattr(relay, "orca_runner", reject)

    found = relay.discover_project_run()

    assert found.kind == "unreadable"  # fails open: no exception, no all-clear


def test_the_spec_carries_the_read_policy_and_its_checkers():
    allowlist = ask_module.SPEC.allowlist
    assert allowlist.orca == READ.templates and allowlist.git == GIT.templates
    allowlist.check_orca(["orchestration", "run-list", "--json"])
    allowlist.check_git(["remote", "get-url", "origin"])
    with pytest.raises(ArgvRejected):
        allowlist.check_orca(["orchestration", "run-current"])
    with pytest.raises(ArgvRejected):
        allowlist.check_git(["status"])


# --- read ----------------------------------------------------------------------------------------


def test_the_read_policies_accept_what_relay_runs():
    check(
        READ, ["orchestration", "run-list", "--json"]
    )  # relay.py: discover_project_run
    check(GIT, ["remote", "get-url", "origin"])  # relay.py: origin_repo_name


@pytest.mark.parametrize(
    ("policy", "argv"),
    [
        (READ, ["orchestration", "run-list", "--json", "--x"]),
        (READ, ["orchestration", "run-list"]),
        (READ, ["run-list", "orchestration", "--json"]),
        (READ, ["--json", "orchestration", "run-list"]),
        (
            READ,
            ["orchestration", "run-current"],
        ),  # reached through probes.bind_run instead
        (READ, []),
        (GIT, ["remote", "get-url", "origin", "--push"]),
        (GIT, ["get-url", "remote", "origin"]),
        (GIT, ["remote", "get-url", "upstream"]),
        (GIT, ["remote", "set-url", "origin", "x"]),
    ],
)
def test_the_read_policies_refuse_extra_reordered_and_other_tokens(policy, argv):
    with pytest.raises(ArgvRejected):
        check(policy, argv)


# --- control plane -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "argv",
    [
        ["automations", "list", "--json"],
        net.create_args("id:abc"),
        net.create_args("path:/home/coder/workspaces/worktrees/Iron Claude/coord"),
        net.create_args("coordinator"),
    ],
)
def test_the_control_policy_accepts_what_net_runs(argv):
    check(CONTROL, argv)


def test_the_create_template_is_built_from_net_create_args():
    created = [t for t in CONTROL.templates if t[1] == "create"]
    assert created == [tuple(net.create_args("<workspace>"))]


@pytest.mark.parametrize(
    "argv",
    [
        [*net.create_args("id:abc"), "--x"],  # an extra token
        ["automations", "list", "--json", "--x"],
        ["--json", "automations", "list"],  # reordered
        ["list", "automations", "--json"],
        [*net.create_args("id:abc")[:2], *reversed(net.create_args("id:abc")[2:])],
        net.create_args(
            "--enabled"
        ),  # a malformed placeholder: the workspace is a flag
        net.create_args(""),  # an empty workspace
        ["automations", "remove", "--id", "x", "--json"],
        ["automations", "runs", "--json"],
    ],
)
def test_the_control_policy_refuses_extra_reordered_and_malformed(argv):
    with pytest.raises(ArgvRejected):
        check(CONTROL, argv)


def test_a_changed_create_literal_is_refused():
    argv = net.create_args("id:abc")
    argv[argv.index("--provider") + 1] = "codex"
    with pytest.raises(ArgvRejected):
        check(CONTROL, argv)


# --- send ----------------------------------------------------------------------------------------


def test_the_send_policy_accepts_a_real_format_body_output():
    row = {
        "ask_id": "ask_0123456789ab",
        "kind": "question",
        "row_id": "r1",
        "first_seen": "2026-12-12T00:00:00Z",
        "question": "Which one?\nSecond line with --json and 'quotes'",
        "options": [{"label": "A", "description": "first"}, {"label": "B"}],
        "duplicate_possible": True,
    }
    body = relay.format_body(row)
    assert "\n" in body
    check(SEND, send_args("Ask relay: a question", body))


@pytest.mark.parametrize(
    ("subject", "body"),
    [
        ("", ""),
        ("s", "multi\nline\r\nbody\n"),
        ("--json", "--body"),
        ("x" * 5000, "y" * 50000),
    ],
)
def test_subject_and_body_are_free_text(subject, body):
    check(SEND, send_args(subject, body))


@pytest.mark.parametrize(
    "argv",
    [
        [*send_args("s", "b"), "--x"],  # an extra token
        send_args("s", "b")[:-1],  # a missing token
        [
            *send_args("s", "b")[:2],
            *send_args("s", "b")[4:6],
            *send_args("s", "b")[2:4],
            *send_args("s", "b")[6:],
        ],
        send_args("s", "b", to=RUN),  # malformed: no ``run:`` prefix
        send_args("s", "b", to="run:../x"),
        send_args("s", "b", to="run:run_legacy_local"),
        send_args("s", "b", to=""),
        send_args("s", "b", to=f"run:{RUN}\n"),
        ["orchestration", "send", "--to", f"run:{RUN}", "--type", "escalation"]
        + ["--subject", "s", "--body", "b", "--json"],
    ],
)
def test_the_send_policy_refuses_extra_reordered_and_malformed(argv):
    with pytest.raises(ArgvRejected):
        check(SEND, argv)


def test_the_send_policy_is_held_apart_from_every_read_policy():
    good = send_args("s", "b")
    for policy in (READ, GIT, CONTROL):
        with pytest.raises(ArgvRejected):
            check(policy, good)
    for argv in (["orchestration", "run-list", "--json"], net.create_args("id:abc")):
        with pytest.raises(ArgvRejected):
            check(SEND, argv)


def test_the_forbidden_token_is_refused_in_any_position():
    free = Policy((("a", "<x>"),), {"<x>": r".*"})
    with pytest.raises(ArgvRejected):
        check(free, ["a", "--include-remote"])
    check(free, ["a", "fine"])
