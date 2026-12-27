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

import pytest

from superclaude.cli.engine.allowlist import (
    GH_PR_LIST,
    INBOX_ROW_LIMIT,
    ORCA_INBOX_PEEK,
    PR_LIST_LIMIT,
)

from .callsites import CLI, STARTERS, _consts, _returned_list, shape_ok, tokens
from .test_callsite_inventory import (
    CONTROL,
    GIT,
    READ,
    RUN_LEDGER,
    SEND,
    TYPE,
    WATCH,
    WATCH_GIT,
    WATCH_READ,
)

VERBS = {"orchestration", "worktree", "terminal", "automations", "git"}
ASK_POLICIES = {"read": READ, "control": CONTROL, "send": SEND, "type": TYPE}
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
    # the send of send.py plus the origin read of target.py (the Run list argv is in
    # ``engine/orca.py``); a third argv literal must be looked at
    assert found == 2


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


PROBES = CLI / "sweep" / "probes.py"
PR_SOURCE = CLI / "sweep" / "pr_source.py"
GH_FUNCTION = "gh_pr_list_argv"


def gh_argv(source: str) -> tuple[str | None, ...]:
    """The resolved argv of the one list literal ``gh_pr_list_argv`` returns (issue 1347, Task 11).

    Reads that function alone (``_returned_list``), never the rest of ``probes.py``, which holds the
    ``_git`` literal that fits no policy of this file. A missing function fails here, so a rename
    cannot make the check audit nothing.
    """
    tree = ast.parse(source)
    literal = _returned_list(tree, GH_FUNCTION)
    assert literal is not None, f"{GH_FUNCTION} not found"
    return tokens(literal, {**_consts(tree), "PR_LIST_LIMIT": PR_LIST_LIMIT})


def test_the_gh_argv_function_is_found_in_the_real_probes_and_fits_the_gh_template():
    argv = gh_argv(PROBES.read_text(encoding="utf-8"))

    assert argv[:3] == ("gh", "pr", "list") and len(argv) == 11
    assert shape_ok(GH_PR_LIST, argv)
    assert argv[-1] == str(PR_LIST_LIMIT)  # the limit is resolved, not a literal here


def test_a_renamed_gh_argv_function_fails_the_check_instead_of_auditing_nothing():
    source = PROBES.read_text(encoding="utf-8")

    with pytest.raises(AssertionError, match="not found"):
        gh_argv(source.replace(f"def {GH_FUNCTION}(", "def renamed_gh_argv("))


def test_the_same_source_with_merge_instead_of_list_does_not_fit_the_gh_template():
    source = PROBES.read_text(encoding="utf-8")
    function = next(
        n
        for n in ast.walk(ast.parse(source))
        if isinstance(n, ast.FunctionDef) and n.name == GH_FUNCTION
    )
    text = ast.get_source_segment(source, function)
    assert text is not None and '"list"' in text
    worse = source.replace(text, text.replace('"list"', '"merge"'))

    assert worse != source
    assert gh_argv(worse)[:3] == ("gh", "pr", "merge")
    assert not shape_ok(GH_PR_LIST, gh_argv(worse))
    assert shape_ok(GH_PR_LIST, gh_argv(source))  # the real file is unchanged


def test_the_gh_process_start_takes_its_argv_from_the_function_and_is_checked_first():
    # The gh read of ``probes.py`` is not a literal at its call: the argv is built by
    # ``gh_pr_list_argv`` and started in ``gh_pr_list``. This pins what the walker cannot see: one
    # process start in that function, its argv the name assigned from the function, and
    # ``check_gh`` of the same name on an earlier line.
    tree = ast.parse(PROBES.read_text(encoding="utf-8"))
    runner = next(
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name == "gh_pr_list"
    )
    calls = [c for c in ast.walk(runner) if isinstance(c, ast.Call)]
    starts = [c for c in calls if ast.unparse(c.func) == "subprocess.run"]
    checks = [c for c in calls if ast.unparse(c.func) == "check_gh"]
    assert len(starts) == 1 and len(checks) == 1 and checks[0].lineno < starts[0].lineno
    built = [
        a
        for a in ast.walk(runner)
        if isinstance(a, ast.Assign) and ast.unparse(a.value) == f"{GH_FUNCTION}(repo)"
    ]
    assert len(built) == 1
    name = ast.unparse(built[0].targets[0])
    assert ast.unparse(starts[0].args[0]) == name
    assert [ast.unparse(a) for a in checks[0].args] == [name]
    # nothing else calls the argv function or starts a gh process: one build in the file (the one
    # above), and the source module neither starts a process nor holds an argv literal of its own
    assert (
        sum(
            1
            for c in ast.walk(tree)
            if isinstance(c, ast.Call) and ast.unparse(c.func) == GH_FUNCTION
        )
        == 1
    )
    assert [
        ast.unparse(c.func)
        for c in ast.walk(ast.parse(PR_SOURCE.read_text(encoding="utf-8")))
        if isinstance(c, ast.Call) and ast.unparse(c.func) in STARTERS
    ] == []
    assert argv_literals(PR_SOURCE.read_text(encoding="utf-8")) == []


INBOX_SOURCE = CLI / "sweep" / "inbox_source.py"
INBOX_FUNCTION = "inbox_peek_argv"


def inbox_argv(source: str) -> tuple[str | None, ...]:
    """The resolved argv of the one list literal ``inbox_peek_argv`` returns (issue 1347, Task 12).

    Reads that function alone, as ``gh_argv`` does; a missing function fails here, so a rename cannot
    make the check audit nothing.
    """
    tree = ast.parse(source)
    literal = _returned_list(tree, INBOX_FUNCTION)
    assert literal is not None, f"{INBOX_FUNCTION} not found"
    return tokens(literal, {**_consts(tree), "INBOX_ROW_LIMIT": INBOX_ROW_LIMIT})


def test_the_inbox_argv_function_is_found_in_the_real_source_and_fits_the_peek_template():
    argv = inbox_argv(INBOX_SOURCE.read_text(encoding="utf-8"))

    assert argv[:3] == ("orchestration", "inbox", "--terminal") and len(argv) == 7
    assert argv[3] is None  # the mailbox: the one placeholder
    assert argv[5] == str(INBOX_ROW_LIMIT)  # the limit is resolved, not a literal here
    assert shape_ok(ORCA_INBOX_PEEK, argv)


def test_a_renamed_inbox_argv_function_fails_the_check_instead_of_auditing_nothing():
    source = INBOX_SOURCE.read_text(encoding="utf-8")

    with pytest.raises(AssertionError, match="not found"):
        inbox_argv(source.replace(f"def {INBOX_FUNCTION}(", "def renamed_argv("))


@pytest.mark.parametrize(
    "old, new",
    [
        ('"inbox"', '"check"'),
        ('"--terminal"', '"--run"'),
        ("str(INBOX_ROW_LIMIT),", ""),
    ],
    ids=["check instead of inbox", "--run instead of --terminal", "no limit"],
)
def test_the_same_source_with_a_consuming_or_other_command_does_not_fit_the_template(
    old, new
):
    source = INBOX_SOURCE.read_text(encoding="utf-8")
    function = next(
        n
        for n in ast.walk(ast.parse(source))
        if isinstance(n, ast.FunctionDef) and n.name == INBOX_FUNCTION
    )
    text = ast.get_source_segment(source, function)
    assert text is not None and old in text
    worse = source.replace(text, text.replace(old, new))

    assert worse != source
    assert not shape_ok(ORCA_INBOX_PEEK, inbox_argv(worse))
    assert shape_ok(ORCA_INBOX_PEEK, inbox_argv(source))  # the real file is unchanged


def test_the_inbox_process_start_checks_the_peek_template_before_it_starts():
    # ``probes.inbox_peek`` is the one place the inbox read starts a process: one start, ``check_inbox_peek``
    # of the same argv on an earlier line, and the child's argv is that name after the binary. The
    # source module builds the argv (one literal that fits) and starts nothing itself.
    probes_tree = ast.parse(PROBES.read_text(encoding="utf-8"))
    runner = next(
        n
        for n in ast.walk(probes_tree)
        if isinstance(n, ast.FunctionDef) and n.name == "inbox_peek"
    )
    calls = [c for c in ast.walk(runner) if isinstance(c, ast.Call)]
    starts = [c for c in calls if ast.unparse(c.func) == "subprocess.run"]
    checks = [c for c in calls if ast.unparse(c.func) == "check_inbox_peek"]
    assert len(starts) == 1 and len(checks) == 1 and checks[0].lineno < starts[0].lineno
    assert [ast.unparse(a) for a in checks[0].args] == ["argv"]
    assert ast.unparse(starts[0].args[0]) == "[binary, *argv]"
    # nothing else in probes.py calls the runner, and the source module neither starts a process nor
    # holds a second argv literal: its one call hands over the argv function's result
    assert not [
        c
        for c in ast.walk(probes_tree)
        if isinstance(c, ast.Call) and ast.unparse(c.func) == "inbox_peek"
    ]
    source_text = INBOX_SOURCE.read_text(encoding="utf-8")
    source_tree = ast.parse(source_text)
    assert [
        ast.unparse(c.func)
        for c in ast.walk(source_tree)
        if isinstance(c, ast.Call) and ast.unparse(c.func) in STARTERS
    ] == []
    handed = [
        ast.unparse(c)
        for c in ast.walk(source_tree)
        if isinstance(c, ast.Call) and ast.unparse(c.func) == "probes.inbox_peek"
    ]
    assert handed == ["probes.inbox_peek(inbox_peek_argv(run), timeout)"]
    # ``argv_literals`` resolves only a file's own constants and the limit is imported, so the shape
    # is checked through ``inbox_argv``
    assert len(argv_literals(source_text)) == 1
    assert shape_ok(ORCA_INBOX_PEEK, inbox_argv(source_text))


def test_the_literals_are_found_at_all():
    # a floor, so a changed walker cannot pass with zero literals
    asks = sum(len(argv_literals(p.read_text(encoding="utf-8"))) for p in ASKS)
    assert asks >= 3  # send, git, automations list (create is built in a helper)
    assert len(argv_literals(LEDGER.read_text(encoding="utf-8"))) >= 3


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


def test_the_sender_starts_no_process_and_builds_a_send_only_in_its_send_function():
    # Every terminal call of ``unstick`` (issue 1264) goes through a checked runner of its
    # ``policy.py``; the argv literals are built in two helpers of ``act.py``.
    senders = []
    for path in sorted((CLI / "unstick").glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        calls = [ast.unparse(c.func) for c in ast.walk(tree) if isinstance(c, ast.Call)]
        assert not set(calls) & STARTERS, path.name
        assert "orca.orca_runner" not in calls, path.name
        for function in ast.walk(tree):
            if not isinstance(function, ast.FunctionDef):
                continue
            words = [
                node.elts[:2]
                for node in ast.walk(function)
                if isinstance(node, ast.List) and len(node.elts) > 1
            ]
            if any(
                [getattr(e, "value", None) for e in pair] == ["terminal", "send"]
                for pair in words
            ):
                senders.append((path.name, function.name))
    assert senders == [("act.py", "_send")]
