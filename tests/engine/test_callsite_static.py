"""The static layer of the call-site checks (issue 1210, Task 16 of the Stage 1 plan).

It reads the source, not the running code: every argv-shaped list literal in ``asks/*.py`` and
``sweep/ledger.py`` (a list that starts with an Orca verb or ``git``) must fit the policy of the
file that holds it. It is the only check that sees the ``git`` call, which goes through
``subprocess.run`` and not through a runner, and it sees an argv that is built in a helper and
handed on. The self-test shows it failing on a literal outside the policy.
"""

from __future__ import annotations

import ast
from pathlib import Path

from .callsites import CLI, STARTERS, _consts, shape_ok, tokens
from .test_callsite_inventory import (
    CONTROL,
    GIT,
    READ,
    RUN_LEDGER,
    SEND,
    WATCH,
    WATCH_GIT,
    WATCH_READ,
)

VERBS = {"orchestration", "worktree", "terminal", "automations", "git"}
ASK_POLICIES = {"read": READ, "control": CONTROL, "send": SEND}
ASKS = sorted((CLI / "asks").glob("*.py"))
LEDGER = CLI / "sweep" / "ledger.py"
WATCHER = sorted((CLI / "coord_watch").glob("*.py"))


def argv_literals(source: str) -> list[tuple[int, tuple[str | None, ...]]]:
    tree = ast.parse(source)
    consts = _consts(tree)
    found = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.List)
            and len(node.elts) >= 2
            and isinstance(node.elts[0], ast.Constant)
            and node.elts[0].value in VERBS
        ):
            found.append((node.lineno, tokens(node, consts)))
    return found


def misfits(source: str, family: str) -> list[str]:
    """The literals of ``source`` that fit no policy of ``family`` (``asks`` or ``ledger``)."""
    out = []
    for line, argv in argv_literals(source):
        if family == "ledger":
            fits = shape_ok(RUN_LEDGER, argv)
        elif family == "watch":
            fits = (
                shape_ok(WATCH_GIT, argv[1:])
                if argv[0] == "git"
                else shape_ok(WATCH, argv) or shape_ok(WATCH_READ, argv)
            )
        elif argv[0] == "git":
            fits = shape_ok(GIT, argv[1:])
        else:
            fits = any(shape_ok(p, argv) for p in ASK_POLICIES.values())
        if not fits:
            out.append(f"line {line}: {argv}")
    return out


def test_every_ask_literal_argv_fits_an_ask_policy():
    for path in ASKS:
        assert misfits(path.read_text(encoding="utf-8"), "asks") == [], path.name


def test_every_run_ledger_literal_argv_fits_the_run_ledger_policy():
    assert misfits(LEDGER.read_text(encoding="utf-8"), "ledger") == []


def test_every_watcher_literal_argv_fits_the_wake_policy():
    found = 0
    for path in WATCHER:
        source = path.read_text(encoding="utf-8")
        assert misfits(source, "watch") == [], path.name
        found += len(argv_literals(source))
    # the send of send.py plus the run-list and the origin read of target.py; a fourth argv
    # literal must be looked at
    assert found == 3


def test_a_watcher_literal_outside_the_wake_policy_is_flagged():
    send = (CLI / "coord_watch" / "send.py").read_text(encoding="utf-8")
    worse = (
        send
        + '\n\ndef added():\n    return ["orchestration", "worker-stop", "--dispatch", "x"]\n'
    )

    assert misfits(send, "watch") == []
    assert len(misfits(worse, "watch")) == 1


def test_the_git_call_is_seen_here_and_is_the_only_one():
    gits = [
        (path.name, line, argv)
        for path in (*ASKS, LEDGER, *WATCHER)
        for line, argv in argv_literals(path.read_text(encoding="utf-8"))
        if argv[0] == "git"
    ]
    assert [(n, a) for n, _, a in gits] == [
        ("relay.py", ("git", "remote", "get-url", "origin")),
        ("target.py", ("git", "-C", None, "remote", "get-url", "origin")),
    ]


def test_the_decision_ledger_git_runner_checks_its_argv():
    # The third git read of the asks package (issue 989, ``decision_store.default_git_runner``) is
    # not a list literal: the runner is handed its argv, so the walker above cannot see it. This
    # pins what it can see: one process start, in that function, after ``check`` of a policy that
    # is built from exactly the worktree template and the root template.
    path = CLI / "asks" / "decision_store.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    runner = next(
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name == "default_git_runner"
    )
    calls = [
        (ast.unparse(c.func), c.lineno)
        for c in ast.walk(runner)
        if isinstance(c, ast.Call)
    ]
    starts = [line for name, line in calls if name == "subprocess.run"]
    checks = [line for name, line in calls if name == "check"]
    assert len(starts) == 1 and len(checks) == 1 and checks[0] < starts[0]
    assert "_GIT_READS" in ast.unparse(
        next(
            c
            for c in ast.walk(runner)
            if isinstance(c, ast.Call) and ast.unparse(c.func) == "check"
        )
    )
    policy = next(
        n
        for n in tree.body
        if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "_GIT_READS"
    )
    assert "ASK_WORKTREE_GIT.templates" in ast.unparse(policy)
    assert "ASK_ROOT_GIT.templates" in ast.unparse(policy)
    # no other process start in the file, and the file has no git argv literal of its own
    assert [
        ast.unparse(c.func)
        for c in ast.walk(tree)
        if isinstance(c, ast.Call) and ast.unparse(c.func) in STARTERS
    ] == ["subprocess.run"]
    assert argv_literals(path.read_text(encoding="utf-8")) == []


def test_the_literals_are_found_at_all():
    # a floor, so a changed walker cannot pass with zero literals
    asks = sum(len(argv_literals(p.read_text(encoding="utf-8"))) for p in ASKS)
    assert (
        asks >= 4
    )  # run-list, send, git, automations list (create is built in a helper)
    assert len(argv_literals(LEDGER.read_text(encoding="utf-8"))) >= 4


def test_a_literal_outside_the_policy_is_flagged(tmp_path: Path):
    relay = (CLI / "asks" / "relay.py").read_text(encoding="utf-8")
    assert misfits(relay, "asks") == []
    # shown once: an added literal outside every ask policy, then it is gone again
    worse = relay + '\n\ndef added():\n    return ["worktree", "rm", "--force"]\n'
    assert len(misfits(worse, "asks")) == 1
    with_git = relay.replace('"get-url", "origin"]', '"get-url", "upstream"]')
    assert len(misfits(with_git, "asks")) == 1  # the git call is checked too
    assert misfits(relay, "asks") == []  # the real file is unchanged

    ledger = LEDGER.read_text(encoding="utf-8")
    worse_ledger = (
        ledger + '\n\ndef added():\n    return ["orchestration", "send", "--to", "x"]\n'
    )
    assert len(misfits(worse_ledger, "ledger")) == 1
