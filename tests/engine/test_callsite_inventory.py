"""The call-site inventory (issue 1210, Task 16 of the Stage 1 plan), with the runtime checks off.

It lists every place the two modules and their shared helpers start a process or hand out the Orca
runner, and ties each to the policy of its caller. It fails on a path that is not in the table (a
call that bypasses a policy) and on a ``send`` outside the send policy. Then it runs each real
caller against a recording runner and checks that every argv it sends fits its policy, and does the
same for every ``orca`` call of ``tests/paid/harness.py``.

Settled here: ``sweep ledger --add`` makes no Orca call (``add_run`` has no runner; the dynamic
test below runs the command with every starter patched to fail).
"""

from __future__ import annotations

import ast
import json
import time
from collections import Counter
from datetime import datetime, timezone
from types import SimpleNamespace

from click.testing import CliRunner

from superclaude.cli.asks import module as ask_module
from superclaude.cli.asks import net, relay
from superclaude.cli.asks import policy as ask_policy
from superclaude.cli.coord_watch import policy as watch_policy
from superclaude.cli.coord_watch import send as watch_send
from superclaude.cli.engine import orca as engine_orca
from superclaude.cli.engine.allowlist import GH_PR_LIST, RUN_LIST, check
from superclaude.cli.engine.contract import ModuleContext
from superclaude.cli.sweep import ledger
from superclaude.cli.sweep import module as sweep_module
from tests.asks.test_sentinel_pins import harness_orca_argvs

from .callsites import CLI, ROOT, Site, shape_ok, sites_in

RUN = "run_0123456789ab"
READ, GIT = ask_module.ASK_READ_ORCA, ask_module.ASK_READ_GIT
CONTROL, SEND = ask_module.ASK_CONTROL, ask_module.ASK_SEND
TYPE = ask_policy.ASK_TYPE
RUN_LEDGER = sweep_module.RUN_LEDGER_ORCA
WATCH = watch_policy.WATCH_SEND
WATCH_READ = watch_policy.WATCH_READ_ORCA
WATCH_GIT = watch_policy.WATCH_READ_GIT
POLICIES = {
    "read": READ,
    "git": GIT,
    "control": CONTROL,
    "send": SEND,
    "type": TYPE,  # ``asks decide type-answer`` (issue 1685)
    "ledger": RUN_LEDGER,
    "watch_send": WATCH,
    "watch_read": WATCH_READ,
    "watch_git": WATCH_GIT,
    "gh": GH_PR_LIST,  # the read-only ``gh pr list`` family (issue 1347, Task 10)
    "run_list": RUN_LIST,  # the paged Run list of ``engine.orca`` (issue 1735)
}

FILES = [*sorted((CLI / "asks").glob("*.py")), CLI / "sweep" / "ledger.py"]
FILES.append(CLI / "engine" / "orca.py")
FILES += sorted((CLI / "coord_watch").glob("*.py"))
FILES += sorted((CLI / "unstick").glob("*.py"))
# The only functions that may send: the ask relay, the change watcher's wake, the one line that
# ``asks decide type-answer`` types into a worker's terminal and the keys of the ``unstick`` job
# (issue 1264), whose runners each check one literal form (``tests/engine/test_allowlist_unstick.py``).
SEND_SITES = {
    ("asks/relay.py", "orca_send"),
    ("coord_watch/send.py", "send_wake"),
    ("asks/decide_commands.py", "_send_line"),
    ("unstick/act.py", "_send"),
}

# (file, function, callee, number of sites): the policy that function's argv must fit
CALLS = {
    ("asks/decide_commands.py", "_read_screen", "type_runner", 1): "type",
    ("asks/decide_commands.py", "_send_line", "type_runner", 1): "type",
    ("asks/net.py", "list_automations", "runner", 1): "control",
    ("asks/net.py", "retire_net", "runner", 1): "control",  # the removal by id
    ("asks/relay.py", "orca_send", "send_runner", 1): "send",
    ("asks/relay.py", "origin_repo_name", "subprocess.run", 1): "git",
    ("coord_watch/send.py", "send_wake", "send_runner", 1): "watch_send",
    ("coord_watch/target.py", "_origin_name", "subprocess.run", 1): "watch_git",
    ("engine/orca.py", "read_run_list", "runner", 1): "run_list",
    ("sweep/ledger.py", "_fetch_workers", "_call", 1): "ledger",
    ("sweep/ledger.py", "build_ledger", "_call", 2): "ledger",
    ("sweep/ledger.py", "_newest_dispatch_time", "_call", 1): "ledger",
}
# Starters that run neither an Orca nor a git read: each is named, with the reason it has no policy.
OTHER = {
    # the sender's dispatcher: it is handed one of the checked runners of ``unstick/policy.py``
    ("unstick/act.py", "_result", "runner", 1),
    (
        "asks/relay.py",
        "run_sweep",
        "subprocess.run",
        1,
    ),  # ``superclaude sweep run`` as a child
    (
        "sweep/ledger.py",
        "_call",
        "runner",
        1,
    ),  # the dispatcher: its argv comes from its callers
    (
        "engine/orca.py",
        "orca_runner",
        "subprocess.run",
        1,
    ),  # the shared, unchecked runner
    (
        "asks/decision_store.py",
        "default_git_runner",
        "subprocess.run",
        1,
    ),  # the decision ledger's git reads: its argv is a tuple built from a parameter, and the function
    # checks it against ``ASK_WORKTREE_GIT`` plus ``ASK_ROOT_GIT`` before it starts the process
    # (``test_the_decision_ledger_git_runner_checks_its_argv`` in test_callsite_static.py)
}
# The runner handed to a caller: the two ``net`` commands get the checked control-plane runner, and
# ``sweep ledger`` keeps the unchecked one (its policy is checked by the static test only).
REFS = {
    ("asks/commands.py", "retire_net_command", "ref:control_runner"),
    ("asks/commands.py", "net_status_command", "ref:control_runner"),
    ("sweep/ledger.py", "ledger_command", "ref:orca_runner"),
}
PAID_REFS = {("harness.py", "__init__"), ("harness.py", "remove_net")}


def collect(files, base) -> list[Site]:
    return [s for f in files for s in sites_in(f, str(f.relative_to(base)))]


def problems(sites: list[Site]) -> list[str]:
    """What is wrong with the inventory of ``sites``: an unlisted path, a misfit argv, a stray send."""
    found: list[str] = []
    seen = Counter(
        (s.path, s.func, s.kind) for s in sites if not s.kind.startswith("ref")
    )
    want = Counter({k[:3]: k[3] for k in CALLS}) + Counter({k[:3]: k[3] for k in OTHER})
    for key in sorted(set(seen) | set(want)):
        if seen[key] != want[key]:
            found.append(f"{key}: {seen[key]} sites, the table lists {want[key]}")
    refs = {(s.path, s.func, s.kind) for s in sites if s.kind.startswith("ref")}
    if refs != REFS:
        found.append(f"runner references {sorted(refs)} differ from the table")
    for s in sites:
        policy = next(
            (p for k, p in CALLS.items() if k[:3] == (s.path, s.func, s.kind)), None
        )
        for argv in s.variants:
            if "send" in argv and (s.path, s.func) not in SEND_SITES:
                found.append(f"{s.path}:{s.line} sends outside the send policy")
            elif policy is not None:
                words = argv[1:] if policy in ("git", "watch_git") else argv
                if not shape_ok(POLICIES[policy], words):
                    found.append(
                        f"{s.path}:{s.line} {s.func} {argv} is outside the {policy} policy"
                    )
        if policy is not None and not s.variants:
            found.append(f"{s.path}:{s.line} has an argv the test cannot read")
    return found


def test_the_inventory_matches_the_code_and_every_argv_fits_its_policy():
    assert problems(collect(FILES, CLI)) == []


def test_a_new_path_or_a_send_outside_its_policy_fails_the_inventory(tmp_path):
    base = collect(FILES, CLI)
    rogue = tmp_path / "rogue.py"
    rogue.write_text(
        "def orca_send():\n"
        "    send_runner(['worktree', 'rm', '--force'])\n"  # a literal outside the send policy
        "def discover_project_run():\n"
        "    return orca_runner(['orchestration', 'run-list', '--json'])\n"  # skips the check
        "def elsewhere():\n"
        "    return send_runner(['orchestration', 'send', '--to', 'x'])\n"
    )
    shown = sites_in(rogue, "asks/relay.py")  # as if it were part of relay.py
    out = problems([*base, *shown])
    assert any(
        "orca_send" in line and "outside the send policy" in line for line in out
    )
    assert any("sends outside the send policy" in line for line in out)
    assert any("elsewhere" in line for line in out)  # a path the table does not list
    # a raw ``orca_runner`` call in a checked caller skips its check: the table does not list it
    assert any("'discover_project_run', 'orca_runner'" in line for line in out)


def test_the_checked_runners_are_built_over_their_policies_and_the_shared_runner_has_none():
    import ast

    def built(path):
        tree = ast.parse((CLI / path).read_text(encoding="utf-8"))
        return {
            node.targets[0].id: node.value.args[0].id
            for node in tree.body
            if isinstance(node, ast.Assign)
            and isinstance(node.value, ast.Call)
            and getattr(node.value.func, "id", "") == "checked_runner"
        }

    assert built("asks/relay.py") == {
        "read_runner": "ASK_READ_ORCA",
        "send_runner": "ASK_SEND",
    }
    assert built("asks/commands.py") == {"control_runner": "ASK_CONTROL"}
    assert built("coord_watch/policy.py") == {
        "send_runner": "WATCH_SEND",
        "read_runner": "WATCH_READ_ORCA",
    }
    # no check sits inside the shared runner or the ledger code that hands it out
    for path in ("engine/orca.py", "sweep/ledger.py"):
        assert "allowlist" not in (CLI / path).read_text(encoding="utf-8"), path


# --- the real callers send what their policy says -------------------------------------------------


def recorder(replies):
    seen: list[list[str]] = []

    def runner(argv):
        seen.append(list(argv))
        return 0, json.dumps(replies(argv))

    return seen, runner


def test_the_project_run_lookup_and_the_origin_read_fit_the_read_policies(monkeypatch):
    seen, runner = recorder(
        lambda argv: {
            "ok": True,
            "result": {"runs": [{"id": RUN, "objective": "COORD-IronClaude"}]},
        }
    )
    git: list[list[str]] = []

    def fake_git(argv, **kw):
        git.append(list(argv))
        return SimpleNamespace(
            returncode=0, stdout="https://github.com/IronbellyOrg/IronClaude.git\n"
        )

    monkeypatch.setattr(relay, "orca_runner", runner)
    monkeypatch.setattr(relay.subprocess, "run", fake_git)

    assert relay.discover_project_run().run_id == RUN

    assert seen == [
        ["orchestration", "run-list", "--json", "--limit", "100"]
    ] and git == [["git", "remote", "get-url", "origin"]]
    check(READ, seen[0])
    check(GIT, git[0][1:])


def test_the_send_fits_the_send_policy(monkeypatch):
    seen, runner = recorder(lambda argv: {"ok": True, "result": {"id": "m1"}})
    monkeypatch.setattr(relay, "orca_runner", runner)
    body = relay.format_body(
        {"ask_id": "ask_1", "question": "Which?\nWhy?", "options": [{"label": "A"}]}
    )

    assert relay.orca_send(RUN, relay.SUBJECT, body) == (True, "m1")

    [argv] = seen
    check(SEND, argv)
    assert argv[argv.index("--to") + 1] == f"run:{RUN}"
    assert argv[argv.index("--body") + 1] == body


def test_the_wake_send_fits_the_watch_policy_and_is_the_only_other_send(
    monkeypatch, tmp_path
):
    seen, runner = recorder(lambda argv: {"ok": True, "result": {"id": "m1"}})
    monkeypatch.setattr(engine_orca, "orca_runner", runner)
    ctx = ModuleContext(
        now=datetime.now(timezone.utc),
        deadline=time.monotonic() + 100,
        root=tmp_path,
        state_dir=tmp_path,
        params={},
    )

    result = watch_send.send_wake(
        ctx, RUN, "Sweep change x", "[SWEEP-CHANGE] x", {"a": 1}
    )

    assert result == "accepted"
    [argv] = seen
    check(WATCH, argv)
    assert argv[argv.index("--to") + 1] == f"run:{RUN}"
    for other in (SEND, READ, CONTROL):  # none of the ask policies admits the wake argv
        assert not shape_ok(other, tuple(argv))


def test_the_watcher_run_lookup_fits_the_two_read_policies(monkeypatch, tmp_path):
    from superclaude.cli.coord_watch import target

    seen, runner = recorder(
        lambda argv: {
            "ok": True,
            "result": {"runs": [{"id": RUN, "objective": "COORD-IronClaude"}]},
        }
    )
    git: list[list[str]] = []

    def fake_git(argv, **kw):
        git.append(list(argv))
        return SimpleNamespace(
            returncode=0, stdout="https://github.com/IronbellyOrg/IronClaude.git\n"
        )

    monkeypatch.setattr(engine_orca, "orca_runner", runner)
    monkeypatch.setattr(target.subprocess, "run", fake_git)
    ctx = ModuleContext(
        now=datetime.now(timezone.utc),
        deadline=time.monotonic() + 100,
        root=tmp_path,
        state_dir=tmp_path,
        params={},
    )

    assert target.find_coordinator_run(ctx).run_id == RUN

    assert seen == [["orchestration", "run-list", "--json", "--limit", "100"]]
    assert git == [["git", "-C", str(tmp_path), "remote", "get-url", "origin"]]
    check(WATCH_READ, seen[0])
    check(WATCH_GIT, git[0][1:])
    for other in (
        WATCH,
        SEND,
        CONTROL,
    ):  # neither read is a send, and no send fits a read
        assert not shape_ok(other, tuple(seen[0]))
    assert not shape_ok(WATCH_READ, tuple(SEND_SHAPE))


GH_SHAPE = (
    *("gh", "pr", "list", "--repo", None, "--state", "open"),
    *("--json", "number,title,headRefName,isDraft", "--limit", "300"),
)


def test_only_the_gh_policy_admits_the_gh_argv_and_it_admits_nothing_else():
    assert [n for n, p in POLICIES.items() if shape_ok(p, GH_SHAPE)] == ["gh"]
    others = [
        ("orchestration", "run-list", "--json"),
        SEND_SHAPE,
        ("remote", "get-url", "origin"),
        ("gh", "pr", "merge", "1"),
    ]
    for argv in others:
        assert not shape_ok(GH_PR_LIST, argv), argv


SEND_SHAPE = (
    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
    *("--subject", "s", "--body", "b", "--payload", "{}", "--from", "coord-watch"),
    "--json",
)


def test_a_send_in_another_function_of_the_watcher_fails_the_inventory(tmp_path):
    base = collect(FILES, CLI)
    rogue = tmp_path / "rogue.py"
    rogue.write_text(
        "def other():\n"
        "    return send_runner(['orchestration', 'send', '--to', x, '--type', 'status',\n"
        "        '--subject', s, '--body', b, '--payload', p, '--json'])\n"
    )
    out = problems([*base, *sites_in(rogue, "coord_watch/send.py")])

    assert any("sends outside the send policy" in line for line in out)
    assert any("'other', 'send_runner'" in line for line in out)


def test_the_net_calls_fit_the_control_policy():
    rows = [
        {"id": "auto_old", "name": net.NET_NAME, "enabled": True},
        {"id": "auto_dup", "name": net.NET_NAME, "enabled": False},
    ]

    def reply(argv):
        if argv[1] == "remove":
            rows[:] = [r for r in rows if r["id"] != argv[2]]
        return {"ok": True, "result": {"automations": list(rows)}}

    seen, runner = recorder(reply)

    assert net.retire_net(runner)["status"] == "removed"
    net.net_status(runner, None, datetime.now(timezone.utc))

    assert [a[1] for a in seen] == ["list", "remove", "remove", "list", "list"]
    for argv in seen:
        check(CONTROL, argv)
    assert seen[1] == ["automations", "remove", "auto_old"]
    assert seen[2] == ["automations", "remove", "auto_dup"]


def test_the_run_ledger_calls_fit_the_run_ledger_policy():
    def reply(argv):
        verb = argv[1] if argv[0] == "orchestration" else "worktree"
        if verb == "run-list":
            return {"ok": True, "result": {"runs": [{"id": RUN, "objective": "o"}]}}
        if verb == "worktree":
            return {
                "ok": True,
                "result": {"worktrees": [{"path": "/x", "branch": "b"}]},
            }
        if verb == "task-list":
            return {"ok": True, "result": {"tasks": []}}
        paged = "--cursor" not in argv
        page = {"hasMore": True, "nextCursor": "c1"} if paged else {"hasMore": False}
        return {"ok": True, "result": {"workers": [], "page": page}}

    seen, runner = recorder(reply)
    try:
        ledger.build_ledger(runner, None)
    except (ledger.OrcaFailure, ledger.Implausible):
        pass  # a thin fake may be refused after the calls of interest; the argv are what count
    assert ledger._fetch_workers(runner, RUN) == []

    verbs = {(a[0], a[1]) for a in seen}
    assert {
        ("orchestration", "run-list"),
        ("worktree", "list"),
        ("orchestration", "worker-list"),
    } <= verbs
    assert any("--cursor" in a for a in seen)
    for argv in seen:
        check(RUN_LEDGER, argv)


def test_sweep_ledger_add_makes_no_orca_call(tmp_path, monkeypatch):
    def fail(*args, **kw):
        raise AssertionError("an Orca or process call was made")

    monkeypatch.setattr(ledger, "orca_runner", fail)
    monkeypatch.setattr(ledger.subprocess, "run", fail)
    monkeypatch.setattr(ledger.subprocess, "Popen", fail)
    path = tmp_path / "run-ledger.json"

    missing = CliRunner().invoke(
        ledger.ledger_command, ["--ledger", str(path), "--add", RUN]
    )
    bad_id = CliRunner().invoke(
        ledger.ledger_command, ["--ledger", str(path), "--add", "nope"]
    )

    assert missing.exit_code == 1 and "no readable ledger" in missing.stderr
    assert bad_id.exit_code == 2


# --- working-folder sites (issue 1330) ------------------------------------------------------------
# A change detector, not the proof (the real-worker tests are): the one place that picks a working
# folder for a child is the worker's ``Popen``; a module never passes ``cwd=root``.
# Issue 1561 adds one more path, for discovery's Orca call, and it is the same folder: ``run`` in
# ``workspace.py`` hands ``worker_cwd(workspace)`` (``WORKER_CWD``, never a checkout) to
# ``orca_runner``, whose ``subprocess.run`` is the second site. Neither passes a root.
# shortcut: it sees a literal ``cwd=`` keyword and an ``os.chdir`` call only (not ``**kwargs``).

CWD_SITE = [
    ("engine/orca.py", "orca_runner", "cwd="),
    ("engine/worker.py", "run_tick", "cwd="),
    ("engine/workspace.py", "run", "cwd="),
]
CWD_FLOOR = 20  # the three folders hold 28 modules; a drop below this means the walk lost its input


class _CwdSites(ast.NodeVisitor):
    def __init__(self, path: str) -> None:
        self.path, self.stack, self.found = path, [], []

    def _function(self, node) -> None:
        self.stack.append(node.name)
        self.generic_visit(node)
        self.stack.pop()

    visit_FunctionDef = visit_AsyncFunctionDef = _function  # noqa: N815

    def visit_Call(self, node: ast.Call) -> None:
        func = self.stack[-1] if self.stack else "<module>"
        if ast.unparse(node.func) in ("os.chdir", "chdir"):
            self.found.append((self.path, func, "os.chdir"))
        self.found += [
            (self.path, func, "cwd=") for k in node.keywords if k.arg == "cwd"
        ]
        self.generic_visit(node)


def cwd_sites(files, base) -> list[tuple[str, str, str]]:
    """``(path, function, what)`` of every ``cwd=`` keyword and ``os.chdir`` call in ``files``."""
    found = []
    for f in files:
        walker = _CwdSites(str(f.relative_to(base)))
        walker.visit(ast.parse(f.read_text(encoding="utf-8")))
        found += walker.found
    return found


def test_only_the_workers_spawn_picks_a_working_folder():
    files = [
        p
        for d in ("engine", "sweep", "asks", "coord_watch", "unstick")
        for p in sorted((CLI / d).glob("*.py"))
    ]

    assert len(files) >= CWD_FLOOR
    assert cwd_sites(files, CLI) == CWD_SITE


def test_the_working_folder_walk_flags_a_planted_site(tmp_path):
    rogue = tmp_path / "rogue.py"
    rogue.write_text(
        "import os, subprocess\n"
        "def scan(root):\n"
        "    subprocess.run(['git', 'status'], cwd=root)\n"
        "    os.chdir(root)\n"
        "    subprocess.run(['git', 'status'], check=False)\n"
    )

    assert cwd_sites([rogue], tmp_path) == [
        ("rogue.py", "scan", "cwd="),
        ("rogue.py", "scan", "os.chdir"),
    ]


# --- the paid harness -----------------------------------------------------------------------------


def test_the_paid_harness_hands_out_the_unchecked_runner_only_where_the_table_says():
    paid = sorted((ROOT / "tests" / "paid").glob("*.py"))
    refs = {
        (s.path, s.func)
        for s in collect(paid, ROOT / "tests" / "paid")
        if s.kind.startswith("ref")
    }
    assert refs == PAID_REFS


def test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy():
    argvs = harness_orca_argvs()
    heads = {a[:2] for a in argvs}
    for expected in (
        ("worktree", "create"),
        ("terminal", "send"),
        ("automations", "remove"),
        ("automations", "runs"),
        ("worktree", "rm"),
    ):
        assert expected in heads, expected
    assert any(a[:2] == ("worktree", "rm") and "--force" in a for a in argvs)
    # a check inside the shared runner would break the harness: no ask policy admits these argv
    # (except the one read the harness shares with ``net``), which is why none is placed there
    for argv in sorted(argvs):
        admitted = [n for n, p in POLICIES.items() if shape_ok(p, argv)]
        assert admitted in ([], ["control"]), (argv, admitted)
        if admitted:
            assert argv == ("automations", "list", "--json")
