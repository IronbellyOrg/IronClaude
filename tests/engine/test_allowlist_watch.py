"""The watcher's three argv (issue 1347): one send and two reads that find the coordinator Run.

``WATCH_READ_GIT`` is written as the arguments after ``git``, as the ask policy is. These tests pin
what it accepts and refuses, and that the module's allowlist is the send plus the one Orca read.
"""

from __future__ import annotations

import pytest

from superclaude.cli.coord_watch import module as watch_module
from superclaude.cli.coord_watch.policy import (
    WATCH_FROM,
    WATCH_ORCA,
    WATCH_READ_GIT,
    WATCH_READ_ORCA,
    WATCH_SEND,
)
from superclaude.cli.engine.allowlist import ArgvRejected, check

RUN = "run_0123456789ab"
SEND = [
    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
    *("--subject", "s", "--body", "b", "--payload", "{}", "--from", WATCH_FROM),
    "--json",
]
LIST = ["orchestration", "run-list", "--json", "--limit", "100"]


def test_the_watch_orca_policy_takes_a_later_page_of_the_run_list():
    check(WATCH_ORCA, [*LIST, "--cursor", "c1"])
    for policy in (WATCH_ORCA, WATCH_READ_ORCA):
        with pytest.raises(ArgvRejected):
            check(policy, ["orchestration", "run-list", "--json"])


def test_the_watch_orca_policy_is_the_send_plus_the_one_read():
    assert WATCH_ORCA.templates == (*WATCH_SEND.templates, *WATCH_READ_ORCA.templates)
    check(WATCH_ORCA, SEND)
    check(WATCH_ORCA, LIST)
    with pytest.raises(ArgvRejected):
        check(WATCH_ORCA, ["orchestration", "run-current"])


def test_the_module_allowlist_names_both_policies_and_their_checkers():
    allowlist = watch_module.SPEC.allowlist
    assert allowlist.orca == WATCH_ORCA.templates
    assert allowlist.git == WATCH_READ_GIT.templates
    allowlist.check_orca(SEND)
    allowlist.check_orca(LIST)
    allowlist.check_git(
        ["-C", "/home/coder/workspaces/IronClaude", "remote", "get-url", "origin"]
    )
    with pytest.raises(ArgvRejected):
        allowlist.check_git(["status"])


@pytest.mark.parametrize(
    "root", ["/", "/home/coder/workspaces/IronClaude", "/srv/my repo/IronClaude"]
)
def test_the_git_read_accepts_an_absolute_root(root):
    check(WATCH_READ_GIT, ["-C", root, "remote", "get-url", "origin"])


@pytest.mark.parametrize(
    "argv",
    [
        ["-C", "relative/path", "remote", "get-url", "origin"],  # a relative root
        ["-C", "", "remote", "get-url", "origin"],
        ["-C", "/x\x00y", "remote", "get-url", "origin"],  # a NUL in the root
        ["-C", "/x", "remote", "get-url", "upstream"],  # another remote
        ["-C", "/x", "remote", "set-url", "origin"],  # another subcommand
        ["-C", "/x", "remote", "get-url", "origin", "--push"],  # an extra token
        ["-c", "core.pager=x", "-C", "/x", "remote", "get-url", "origin"],  # -c options
        ["-C", "/x", "-c", "core.pager=x", "remote", "get-url", "origin"],
        ["remote", "get-url", "origin"],  # no root at all
        ["-C", "/x", "status"],
        [],
    ],
)
def test_the_git_read_refuses_anything_else(argv):
    with pytest.raises(ArgvRejected):
        check(WATCH_READ_GIT, argv)


def test_the_read_orca_policy_has_the_two_page_templates_and_no_send():
    assert WATCH_READ_ORCA.templates == (
        ("orchestration", "run-list", "--json", "--limit", "100"),
        (
            "orchestration",
            "run-list",
            "--json",
            "--limit",
            "100",
            "--cursor",
            "<cursor>",
        ),
    )
    with pytest.raises(ArgvRejected):
        check(WATCH_READ_ORCA, SEND)
