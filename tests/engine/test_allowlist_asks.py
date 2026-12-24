"""The ask policies (issue 1210, Task 15 of the Stage 1 plan): accepted vectors and refusals.

Each ask policy accepts the argv the ask code really builds and refuses an extra token, a reordered
token and a malformed placeholder. ``ArgvRejected`` is an ``OSError`` so the ask path fails open.
"""

from __future__ import annotations

import pytest

from superclaude.cli.asks import module as ask_module
from superclaude.cli.asks import policy as ask_policy
from superclaude.cli.asks import relay
from superclaude.cli.coord_watch.policy import WATCH_READ_GIT
from superclaude.cli.engine.allowlist import ArgvRejected, Policy, check

RUN = "run_0123456789ab"
READ = ask_module.ASK_READ_ORCA
GIT = ask_module.ASK_READ_GIT
CONTROL = ask_module.ASK_CONTROL
SEND = ask_module.ASK_SEND
ROOT_GIT = ask_module.ASK_ROOT_GIT
WORKTREE_GIT = ask_module.ASK_WORKTREE_GIT

# the shape of the old ``automations create`` (issue 1399: nothing in the product builds it any more)
OLD_CREATE = [
    *(
        "automations",
        "create",
        "--name",
        "ironclaude-ask-net",
        "--trigger",
        "*/5 * * * *",
    ),
    *("--provider", "claude", "--workspace", "id:abc", "--reuse-session"),
    *("--precheck", "superclaude asks relay --check", "--enabled", "--json"),
]


def send_args(subject: str, body: str, to: str = f"run:{RUN}") -> list[str]:
    return [
        *("orchestration", "send", "--to", to, "--type", "status"),
        *("--subject", subject, "--body", body, "--from", "ask-relay", "--json"),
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


def test_the_old_one_page_form_is_refused_by_the_ask_read_and_module_policies():
    bare = ["orchestration", "run-list", "--json"]
    for checker in (lambda a: check(READ, a), ask_module.SPEC.allowlist.check_orca):
        with pytest.raises(ArgvRejected):
            checker(bare)


def test_the_spec_carries_the_lookup_and_send_policies_and_their_checkers():
    allowlist = ask_module.SPEC.allowlist
    assert allowlist.orca == (*READ.templates, *SEND.templates)
    assert allowlist.git == (
        *GIT.templates,
        *ROOT_GIT.templates,
        *WORKTREE_GIT.templates,
    )
    allowlist.check_orca(["orchestration", "run-list", "--json", "--limit", "100"])
    allowlist.check_orca(
        ["orchestration", "run-list", "--json", "--limit", "100", "--cursor", "c1"]
    )
    allowlist.check_orca(send_args("s", "b"))
    allowlist.check_git(["remote", "get-url", "origin"])
    allowlist.check_git(["-C", "/srv/checkout", "remote", "get-url", "origin"])
    allowlist.check_git(["-C", "/srv/checkout", "worktree", "list", "--porcelain"])
    with pytest.raises(ArgvRejected):
        allowlist.check_orca(["orchestration", "run-current"])
    with pytest.raises(ArgvRejected):
        allowlist.check_orca(OLD_CREATE)
    with pytest.raises(ArgvRejected):
        allowlist.check_git(["status"])
    with pytest.raises(ArgvRejected):
        allowlist.check_git(["-C", "relative/path", "remote", "get-url", "origin"])


def test_the_git_allowlist_gained_exactly_one_read_only_template_in_the_root_form():
    # the decision ledger (issue 989) lists the registered checkouts: one fixed template, no wildcard
    assert WORKTREE_GIT.templates == (
        ("-C", "<root>", "worktree", "list", "--porcelain"),
    )
    assert (
        WORKTREE_GIT.placeholders == ROOT_GIT.placeholders == {"<root>": r"/[^\x00]*"}
    )
    allowed = ask_module.SPEC.allowlist.git
    assert len(allowed) == len(GIT.templates) + len(ROOT_GIT.templates) + 1
    assert all("*" not in token for template in allowed for token in template)
    for argv in (
        ["-C", "/srv/checkout", "worktree", "list", "--porcelain"],
        ["-C", "/srv/a b/checkout", "worktree", "list", "--porcelain"],
    ):
        check(WORKTREE_GIT, argv)
        ask_module.SPEC.allowlist.check_git(argv)


@pytest.mark.parametrize(
    "argv",
    [
        ["worktree", "list", "--porcelain"],  # not in the -C form
        ["-C", "relative", "worktree", "list", "--porcelain"],
        ["-C", "", "worktree", "list", "--porcelain"],
        ["-C", "/srv/checkout", "worktree", "list"],
        ["-C", "/srv/checkout", "worktree", "list", "--porcelain", "-z"],
        ["-C", "/srv/checkout", "worktree", "list", "--porcelain", "--verbose"],
        ["-C", "/srv/checkout", "--porcelain", "worktree", "list"],
        ["-C", "/srv/checkout", "worktree", "add", "/srv/new"],
        ["-C", "/srv/checkout", "worktree", "remove", "/srv/old"],
        ["-C", "/srv/checkout", "worktree", "prune"],
        ["-C", "/srv/checkout", "worktree", "lock", "/srv/old"],
        ["-C", "/srv/checkout", "status"],
        ["-C", "/srv/a\x00b", "worktree", "list", "--porcelain"],
    ],
)
def test_the_worktree_read_refuses_every_other_shape(argv):
    with pytest.raises(ArgvRejected):
        check(WORKTREE_GIT, argv)
    with pytest.raises(ArgvRejected):
        ask_module.SPEC.allowlist.check_git(argv)


def test_the_root_read_is_the_watchers_read_and_the_sender_name_is_one_literal(
    monkeypatch,
):
    assert ROOT_GIT.templates == WATCH_READ_GIT.templates
    assert ROOT_GIT.placeholders == WATCH_READ_GIT.placeholders
    send = SEND.templates[0]
    assert send[send.index("--from") + 1] == ask_policy.ASK_FROM == "ask-relay"
    # relay.orca_send spells the same literal; the argv it builds passes the send policy
    seen: list[list[str]] = []

    def runner(argv):
        seen.append(argv)
        return 0, '{"ok": true}'

    monkeypatch.setattr(relay, "orca_runner", runner)
    relay.orca_send(RUN, "s", "b")
    check(SEND, seen[0])
    assert seen[0][seen[0].index("--from") + 1] == ask_policy.ASK_FROM


# --- read ----------------------------------------------------------------------------------------


def test_the_read_policies_accept_what_relay_runs():
    check(
        READ, ["orchestration", "run-list", "--json", "--limit", "100"]
    )  # relay.py: discover_project_run
    check(
        READ,
        ["orchestration", "run-list", "--json", "--limit", "100", "--cursor", "c1"],
    )
    check(GIT, ["remote", "get-url", "origin"])  # relay.py: origin_repo_name


@pytest.mark.parametrize(
    ("policy", "argv"),
    [
        (READ, ["orchestration", "run-list", "--json"]),
        (READ, ["orchestration", "run-list", "--json", "--limit", "100", "--x"]),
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
        ["automations", "remove", "auto_1"],
        ["automations", "remove", "0b7e-41"],
    ],
)
def test_the_control_policy_accepts_the_list_and_the_removal_by_id(argv):
    check(CONTROL, argv)


def test_the_control_policy_holds_only_the_list_and_the_removal():
    assert CONTROL.templates == (
        ("automations", "list", "--json"),
        ("automations", "remove", "<id>"),
    )


@pytest.mark.parametrize(
    "argv",
    [
        ["automations", "remove", "auto_1", "--json"],  # the harness's own shape
        ["automations", "remove", "--id", "auto_1"],
        ["automations", "remove", "-rf"],  # an id that is a flag
        ["automations", "remove", ""],
        ["automations", "remove"],
        ["automations", "remove", "a b"],
        ["automations", "remove", "auto_1", "auto_2"],
        ["automations", "edit", "auto_1", "--enabled"],
    ],
)
def test_a_variant_of_the_removal_or_an_edit_is_refused(argv):
    with pytest.raises(ArgvRejected):
        check(CONTROL, argv)


@pytest.mark.parametrize(
    "argv",
    [
        OLD_CREATE,  # issue 1399: nothing creates the job any more
        [*OLD_CREATE[:-1], "--disabled"],
        [*OLD_CREATE, "--x"],
        ["automations", "list", "--json", "--x"],  # an extra token
        ["--json", "automations", "list"],  # reordered
        ["list", "automations", "--json"],
        ["automations", "remove", "--id", "x", "--json"],
        ["automations", "runs", "--json"],
    ],
)
def test_the_control_policy_refuses_a_create_and_extra_or_reordered_tokens(argv):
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
    for argv in (["orchestration", "run-list", "--json", "--limit", "100"], OLD_CREATE):
        with pytest.raises(ArgvRejected):
            check(SEND, argv)


def test_a_send_without_the_sender_name_or_with_another_one_is_refused():
    good = send_args("s", "b")
    at = good.index("--from")
    for argv in (
        [
            *good[:at],
            *good[at + 2 :],
        ],  # no --from: Orca refuses it from a process with no terminal
        [*good[: at + 1], "coord-watch", *good[at + 2 :]],
        [*good[: at + 1], "term_1", *good[at + 2 :]],
    ):
        with pytest.raises(ArgvRejected):
            check(SEND, argv)


def test_the_forbidden_token_is_refused_in_any_position():
    free = Policy((("a", "<x>"),), {"<x>": r".*"})
    with pytest.raises(ArgvRejected):
        check(free, ["a", "--include-remote"])
    check(free, ["a", "fine"])
