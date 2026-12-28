"""The sweep module's policy objects (issue 1210, Task 15 of the Stage 1 plan).

The sweep keeps ``probes.ALLOWED_ORCA`` and ``probes.ALLOWED_GIT`` and their matchers; the module
only refers to them. ``RUN_LEDGER_ORCA`` is data for the ``sweep ledger`` command and is not part of
the sweep read policy.
"""

from __future__ import annotations

import pytest

from superclaude.cli.engine.allowlist import ORCA_INBOX_PEEK, ArgvRejected, check
from superclaude.cli.sweep import ledger, probes
from superclaude.cli.sweep import module as sweep_module

RUN = "run_0123456789ab"
CURSOR = "abc.DEF-123"


def test_the_sweep_spec_names_the_probes_objects_themselves():
    # the sweep's own thirteen reads, then the one inbox peek of Task 12 of issue 1347 (stage 2)
    assert sweep_module.SPEC.allowlist.orca == (
        *probes.ALLOWED_ORCA,
        *ORCA_INBOX_PEEK.templates,
    )
    assert sweep_module.SPEC.allowlist.git is probes.ALLOWED_GIT
    assert len(probes.ALLOWED_ORCA) == 13  # plus the terminal list of the scan reuse
    assert len(probes.ALLOWED_GIT) == 4


RUN_LEDGER_ACCEPTED = [
    ("orchestration", "run-list", "--json", "--limit", "100"),
    ("orchestration", "run-list", "--json", "--limit", "100", "--cursor", CURSOR),
    ("worktree", "list", "--json"),
    ("orchestration", "task-list", "--run", RUN, "--json"),
    ("orchestration", "worker-list", "--run", RUN, "--json", "--limit", "50"),
    (
        *("orchestration", "worker-list", "--run", RUN, "--json"),
        *("--limit", "50", "--cursor", CURSOR),
    ),
    (
        "orchestration",
        "worker-show",
        "--dispatch",
        "ctx_0123456789ab",
        "--json",
        "--full",
    ),
]


@pytest.mark.parametrize("argv", RUN_LEDGER_ACCEPTED)
def test_the_run_ledger_policy_accepts_its_calls(argv):
    check(sweep_module.RUN_LEDGER_ORCA, argv)


@pytest.mark.parametrize(
    "argv",
    [
        ("orchestration", "run-list", "--json"),  # the old one-page form
        (
            "orchestration",
            "run-list",
            "--json",
            "--limit",
            "100",
            "--x",
        ),  # an extra token
        ("--json", "orchestration", "run-list"),  # reordered
        (
            "orchestration",
            "task-list",
            "--run",
            "run_XYZ",
            "--json",
        ),  # a malformed Run id
        ("orchestration", "worker-list", "--run", RUN, "--json", "--limit", "0"),
        (
            "orchestration",
            "worker-list",
            "--run",
            RUN,
            "--json",
            "--limit",
            "5",
            "--cursor",
        ),
        ("worktree", "list", "--json", "--include-remote"),
        ("orchestration", "run-current"),  # not a ledger call
        ("orchestration", "send", "--to", f"run:{RUN}"),
    ],
)
def test_the_run_ledger_policy_refuses_the_rest(argv):
    with pytest.raises(ArgvRejected):
        check(sweep_module.RUN_LEDGER_ORCA, argv)


def test_run_list_is_not_in_the_sweep_read_policy():
    # the Run-ledger ``run-list`` is declared apart: the sweep's own check still refuses it
    with pytest.raises(ValueError):
        probes.check_orca_argv(("orchestration", "run-list", "--json"))
    assert ("orchestration", "run-list", "--json") not in probes.ALLOWED_ORCA


def test_the_ledger_accepts_a_cursor_exactly_when_the_policy_does():
    """``ledger._fetch_workers`` and ``RUN_LEDGER_ORCA`` judge the same cursor list alike."""
    import json

    cursors = [
        "-x",
        "",
        "a" * 2049,
        "ab\ncd",
        "café",
        "abc.DEF-123",
        "cur_1==",
        "a" * 2048,
    ]
    for cursor in cursors:
        argv = (
            *("orchestration", "worker-list", "--run", RUN, "--json"),
            *("--limit", str(ledger.WORKER_PAGE_LIMIT), "--cursor", cursor),
        )
        try:
            check(sweep_module.RUN_LEDGER_ORCA, argv)
            policy_ok = True
        except ArgvRejected:
            policy_ok = False

        def runner(args, cursor=cursor):
            page = {"hasMore": "--cursor" not in args, "nextCursor": cursor}
            body = {"ok": True, "result": {"workers": [], "page": page}}
            return 0, json.dumps(body)

        try:
            ledger._fetch_workers(runner, RUN)
            ledger_ok = True
        except ledger.OrcaFailure:
            ledger_ok = False
        assert ledger_ok is policy_ok, cursor


def test_the_page_size_ledger_sends_fits_the_policy():
    argv = (
        *("orchestration", "worker-list", "--run", RUN, "--json"),
        *("--limit", str(ledger.WORKER_PAGE_LIMIT)),
    )
    check(sweep_module.RUN_LEDGER_ORCA, argv)
