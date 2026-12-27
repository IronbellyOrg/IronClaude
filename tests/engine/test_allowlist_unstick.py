"""The sender's argv (issue 1264): a screen read, Escape, clearing, the one resume line, the report.

Also the optional ``timeout`` of the shared runner the sender's short calls use.
"""

from __future__ import annotations

import subprocess

import pytest

from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import ArgvRejected, check
from superclaude.cli.unstick import module as unstick
from superclaude.cli.unstick import policy

HANDLE = "term_01234567-89ab-cdef-0123-456789abcdef"
RUN = "run_0123456789ab"
SEND = ["terminal", "send", "--terminal", HANDLE, "--text"]
READ = ["terminal", "read", "--terminal", HANDLE, "--screen", "--json"]
ESCAPE = [*SEND, "\x1b", "--json"]
CLEAR = [*SEND, "\x15" * 50, "--json"]
TYPE = [*SEND, policy.RESUME_LINE, "--json"]
SHOW = ["terminal", "show", "--terminal", HANDLE, "--json"]
ENTER = ["terminal", "send", "--terminal", HANDLE, "--enter", "--json"]
REPORT = [
    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
    *("--subject", "s", "--body", "b", "--payload", "{}", "--from", "unstick"),
    "--json",
]
RUNS = ["orchestration", "run-list", "--json", "--limit", "100"]
FORMS = [
    (policy.read_screen_runner, READ),
    (policy.escape_runner, ESCAPE),
    (policy.clear_runner, CLEAR),
    (policy.type_runner, TYPE),
    (policy.show_runner, SHOW),
    (policy.enter_runner, ENTER),
    (policy.report_runner, REPORT),
]
TERMINAL_FORMS = [f for f in FORMS if f[1][0] == "terminal"]
FORMS += [
    (policy.run_list_runner, RUNS),
    (policy.run_list_runner, [*RUNS, "--cursor", "c1"]),
]


@pytest.fixture
def started(monkeypatch):
    calls: list[tuple[list[str], float]] = []

    def fake(args, *, timeout=None):
        calls.append((args, timeout))
        return 0, "{}"

    monkeypatch.setattr(orca, "orca_runner", fake)
    return calls


@pytest.mark.parametrize(("runner", "argv"), FORMS)
def test_each_listed_form_runs_with_the_short_limit(started, runner, argv):
    check(policy.UNSTICK_ORCA, argv)
    runner(argv)
    assert started == [(argv, 4)]


@pytest.mark.parametrize(
    "text",
    [
        "hello",
        policy.RESUME_LINE + " and delete it",
        policy.RESUME_LINE[:-1],
        "[coordinator automatic recovery] do something else",
        "\x1b\x1b",
        "\r",
    ],
)
def test_no_other_text_is_typed(started, text):
    for runner, argv in (
        (policy.type_runner, [*SEND, text, "--enter", "--json"]),
        (policy.escape_runner, [*SEND, text, "--json"]),
    ):
        with pytest.raises(ArgvRejected):
            check(policy.UNSTICK_ORCA, argv)
        with pytest.raises(ArgvRejected):
            runner(argv)
    assert started == []


@pytest.mark.parametrize("handle", ["", "term_1", "all", "--terminal", HANDLE + "x"])
def test_a_handle_that_is_no_terminal_handle_is_rejected(started, handle):
    for runner, argv in TERMINAL_FORMS:
        with pytest.raises(ArgvRejected):
            runner([handle if a == HANDLE else a for a in argv])
    assert started == []


@pytest.mark.parametrize(
    "argv",
    [
        [*SEND, "\x1b", "--enter", "--json"],
        [*SEND, policy.RESUME_LINE, "--enter", "--json"],
        [*SEND, "\x15", "--json"],
        [*SEND, "\x1b", "--interrupt", "--json"],
        ["terminal", "close", "--terminal", HANDLE, "--json"],
        ["terminal", "read", "--terminal", HANDLE, "--json"],
        ["orchestration", "run-current"],
        ["orchestration", "run-list", "--json"],
        ["orchestration", "run-list", "--json", "--limit", "100", "--include-remote"],
        [],
    ],
)
def test_no_other_command_is_accepted(argv):
    with pytest.raises(ArgvRejected):
        check(policy.UNSTICK_ORCA, argv)


def test_each_runner_takes_only_its_own_form(started):
    for runner, _ in FORMS:
        own = [argv for r, argv in FORMS if r is runner]
        for _, other in FORMS:
            if other not in own:
                with pytest.raises(ArgvRejected):
                    runner(other)
    assert started == []


@pytest.mark.parametrize(("given", "used"), [({}, 30), ({"timeout": 4}, 4)])
def test_the_shared_runner_passes_its_time_limit(monkeypatch, given, used):
    seen = {}

    def fake_run(argv, **kwargs):
        seen.update(kwargs)
        return subprocess.CompletedProcess(argv, 0, stdout="")

    monkeypatch.setattr(orca, "orca_binary_path", lambda env=None: "/bin/true")
    monkeypatch.setattr(orca.subprocess, "run", fake_run)
    orca.orca_runner(["x"], **given)
    assert seen["timeout"] == used


def test_the_one_git_read_is_the_origin_url():
    spec = unstick.SPEC.allowlist
    spec.check_git(["-C", "/srv/checkout", "remote", "get-url", "origin"])
    for argv in (
        ["-C", "/srv/checkout", "remote", "get-url", "upstream"],
        ["-C", "/srv/checkout", "remote", "set-url", "origin", "x"],
        ["-C", "relative", "remote", "get-url", "origin"],
    ):
        with pytest.raises(ArgvRejected):
            spec.check_git(argv)
