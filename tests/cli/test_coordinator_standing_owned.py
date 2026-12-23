"""Task 10 of issue 1399: the read-only ``owned`` ownership report."""

from __future__ import annotations

import ast
import json
import os
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import relay
from superclaude.cli.coord_standing import commands, decide, owned
from superclaude.cli.engine.allowlist import ArgvRejected, check
from superclaude.cli.main import main
from superclaude.cli.sweep import probes

REPO = "IronClaude"
RUN = "run_0123456789ab"
BASE = "/home/coder/workspaces/worktrees/IronClaude"


def wt(name, repo_id="r1", main_checkout=False, archived=False, path=None):
    path = path or f"{BASE}/{name}"
    return {
        "id": f"{repo_id}::{path}",
        "repoId": repo_id,
        "path": path,
        "displayName": name,
        "branch": f"refs/heads/x/{name}",
        "isMainWorktree": main_checkout,
        "isArchived": archived,
        "isBare": False,
    }


def worker(worktree_id, wid="w"):
    return {"id": wid, "resource": {"worktreeId": worktree_id}}


class FakeOrca:
    """Answers worker-list (two pages) and worktree list; records every argv."""

    def __init__(self, worktrees, workers, fail=None):
        self.worktrees, self.workers, self.fail = worktrees, workers, fail
        self.calls: list[list[str]] = []

    def __call__(self, argv):
        self.calls.append(list(argv))
        if self.fail in argv[:2]:
            return 1, ""
        if argv[:2] == ["worktree", "list"]:
            return 0, json.dumps(
                {
                    "ok": True,
                    "result": {"worktrees": self.worktrees, "truncated": False},
                }
            )
        if argv[:2] == ["orchestration", "worker-list"]:
            assert argv[argv.index("--run") + 1] == RUN
            half = len(self.workers) // 2 or 1
            if "--cursor" in argv:
                rows, page = self.workers[half:], {"hasMore": False}
            else:
                rows = self.workers[:half]
                page = {"hasMore": len(self.workers) > half, "nextCursor": "c1"}
            return 0, json.dumps(
                {"ok": True, "result": {"workers": rows, "page": page}}
            )
        raise AssertionError(argv)


def resolve_one():
    return RUN, "bound to this terminal"


def test_released_workers_do_not_own_their_worktree():
    # A released row keeps its worktree id (issue 1399, Codex finding on PR 1410).
    released_by_state = {**worker("wt-1", "a"), "terminalState": "released"}
    released_by_resource = {
        "id": "b",
        "resource": {"worktreeId": "wt-1", "ownershipState": "released"},
    }
    live = {**worker("wt-2", "c"), "terminalState": "retained"}
    assert owned.worker_worktree_ids(
        [released_by_state, released_by_resource, live]
    ) == {"wt-2": 1}


def tree():
    return [
        wt("IronClaude", main_checkout=True, path="/home/coder/workspaces/IronClaude"),
        wt("Coordinator"),
        wt("issue-1"),
        wt("issue-2"),
        wt("issue-3"),
        wt("old", archived=True),
        wt(
            "other-repo-main",
            repo_id="r2",
            main_checkout=True,
            path="/home/coder/workspaces/Coder",
        ),
        wt(
            "other-1",
            repo_id="r2",
            path="/home/coder/workspaces/worktrees/Coder/other-1",
        ),
    ]


def test_under_run_and_not_under_run_follow_the_workers_of_the_run():
    rows = tree()
    ids = {r["displayName"]: r["id"] for r in rows}
    fake = FakeOrca(
        rows,
        [
            worker(ids["issue-1"], "a"),
            worker(ids["issue-1"], "b"),
            worker(ids["issue-2"], "c"),
        ],
    )
    report = owned.build_report(REPO, resolve_one, fake)
    assert report["run"] == RUN
    assert {e["name"]: e["workers"] for e in report["under_run"]} == {
        "issue-1": 2,
        "issue-2": 1,
    }
    assert {e["name"] for e in report["not_under_run"]} == {
        "IronClaude",
        "Coordinator",
        "issue-3",
    }
    assert all(e["workers"] == 0 for e in report["not_under_run"])
    flags = {e["name"]: (e["main"], e["coordinator"]) for e in report["not_under_run"]}
    assert flags["IronClaude"] == (True, False) and flags["Coordinator"] == (
        False,
        True,
    )
    names = {e["name"] for e in report["under_run"] + report["not_under_run"]}
    assert (
        "old" not in names and "other-1" not in names and "other-repo-main" not in names
    )  # archived, other repo


def test_workers_are_read_across_pages_and_a_worker_on_another_repo_is_ignored():
    rows = tree()
    ids = {r["displayName"]: r["id"] for r in rows}
    fake = FakeOrca(
        rows, [worker(ids["issue-1"]), worker(ids["issue-2"]), worker(ids["other-1"])]
    )
    report = owned.build_report(REPO, resolve_one, fake)
    assert {e["name"] for e in report["under_run"]} == {"issue-1", "issue-2"}
    assert sum("--cursor" in c for c in fake.calls) == 1


def test_the_report_says_what_it_is_and_what_it_is_not():
    report = owned.build_report(REPO, resolve_one, FakeOrca(tree(), []))
    assert "Measured report only" in report["limit"]
    assert "no existing agent or terminal is attached to a Run" in report["limit"]


@pytest.mark.parametrize("failing", ["worker-list", "worktree"])
def test_a_failed_read_raises_and_the_command_exits_3_with_a_message(
    monkeypatch, failing
):
    fake = FakeOrca(tree(), [], fail=failing)
    with pytest.raises(owned.OwnedFailure):
        owned.build_report(REPO, resolve_one, fake)
    monkeypatch.setattr(owned, "resolve_run", resolve_one)
    monkeypatch.setattr(owned, "orca_runner", fake)
    result = CliRunner().invoke(
        commands.coordinator_standing_group, ["owned", "--repo", REPO]
    )
    assert result.exit_code == 3
    assert "owned report failed" in result.output
    assert result.stdout == ""


def test_a_truncated_worktree_list_is_a_failure():
    def runner(argv):
        if argv[0] == "worktree":
            return 0, json.dumps(
                {"ok": True, "result": {"worktrees": tree(), "truncated": True}}
            )
        return 0, json.dumps({"ok": True, "result": {"workers": [], "page": {}}})

    with pytest.raises(owned.OwnedFailure):
        owned.build_report(REPO, resolve_one, runner)


def test_the_command_prints_the_report_for_a_found_run(monkeypatch):
    monkeypatch.setattr(owned, "resolve_run", resolve_one)
    monkeypatch.setattr(owned, "orca_runner", FakeOrca(tree(), []))
    result = CliRunner().invoke(
        commands.coordinator_standing_group, ["owned", "--repo", REPO]
    )
    assert result.exit_code == 0, result.output
    assert json.loads(result.stdout)["run"] == RUN


# --- the Run -------------------------------------------------------------------------------------


def no_binding(_budget):
    raise probes.BindingError("no Run bound: pass --run <id>")


@pytest.mark.parametrize("kind", ["missing", "ambiguous", "unreadable"])
def test_no_single_project_run_gives_unknown_and_no_guess(monkeypatch, kind):
    monkeypatch.setattr(probes, "bind_run", no_binding)
    monkeypatch.setattr(
        relay,
        "discover_project_run",
        lambda: relay.Discovery(kind, message=f"{kind}: pass --run"),
    )
    fake = FakeOrca(tree(), [])
    report = owned.build_report(REPO, runner=fake)
    assert report["run"] == "unknown" and kind in report["reason"]
    assert report["under_run"] is None and report["not_under_run"] is None
    assert fake.calls == []  # nothing is read for a guessed Run


def test_the_bound_run_wins_and_the_project_lookup_is_not_asked(monkeypatch):
    monkeypatch.setattr(probes, "bind_run", lambda _b: RUN)

    def boom():
        raise AssertionError("project lookup")

    monkeypatch.setattr(relay, "discover_project_run", boom)
    assert owned.resolve_run() == (RUN, "bound to this terminal")


def test_an_unreadable_binding_never_falls_back_to_the_project_run(monkeypatch):
    def unavailable(_b):
        raise probes.BindingError(
            "Orca unavailable (timeout); no Run binding could be established"
        )

    monkeypatch.setattr(probes, "bind_run", unavailable)
    monkeypatch.setattr(
        relay, "discover_project_run", lambda: pytest.fail("project lookup")
    )
    run_id, reason = owned.resolve_run()
    assert run_id is None and "Orca unavailable" in reason


def test_only_no_binding_falls_back_to_the_one_project_run(monkeypatch):
    monkeypatch.setattr(probes, "bind_run", no_binding)
    monkeypatch.setattr(
        relay, "discover_project_run", lambda: relay.Discovery("found", run_id=RUN)
    )
    assert owned.resolve_run() == (RUN, "the one project Run")


# --- the policy ----------------------------------------------------------------------------------


def test_the_runner_admits_only_the_listed_argv():
    seen = []
    runner = owned.checked_runner(
        owned.OWNED_ORCA, lambda: lambda argv: seen.append(argv) or (0, "{}")
    )
    runner(["worktree", "list", "--json"])
    runner(["orchestration", "worker-list", "--run", RUN, "--json", "--limit", "100"])
    runner(
        [
            "orchestration",
            "worker-list",
            "--run",
            RUN,
            "--json",
            "--limit",
            "100",
            "--cursor",
            "abc",
        ]
    )
    assert len(seen) == 3
    for bad in (
        ["terminal", "close", "--terminal", "term_x", "--tab", "--json"],
        ["orchestration", "send", "--to", f"run:{RUN}", "--type", "status"],
        [
            "orchestration",
            "worker-list",
            "--run",
            "not-a-run",
            "--json",
            "--limit",
            "100",
        ],
        ["orchestration", "worker-start", "--worktree", "path:/x"],
        ["worktree", "list", "--json", "--include-remote"],
        ["worktree", "rm", "--worktree", "name:x"],
    ):
        with pytest.raises(ArgvRejected):
            runner(bad)
    assert len(seen) == 3


def test_the_command_issues_only_policy_argv(monkeypatch):
    fake = FakeOrca(tree(), [])
    monkeypatch.setattr(owned, "resolve_run", resolve_one)
    monkeypatch.setattr(owned, "orca_runner", fake)
    CliRunner().invoke(commands.coordinator_standing_group, ["owned", "--repo", REPO])
    assert fake.calls
    for argv in fake.calls:
        check(owned.OWNED_ORCA, argv)


# --- decide does not depend on the report -------------------------------------------------------

FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
COORD = f"{BASE}/Coordinator"
WID = f"r1::{COORD}"


def _decide_cases(tmp: Path):
    """Every answer: keep, wait, ambiguous, unknown, create; as argument lists for ``decide``."""
    cases = {}
    for name in ("keep", "wait", "ambiguous", "unknown", "create"):
        root = tmp / name
        tabs, projects, state = (
            root / "tabs",
            root / "projects" / FOLDER,
            root / "state",
        )
        for d in (tabs, projects, state):
            d.mkdir(parents=True)
        rows = []
        if name == "keep":
            rows = [
                {
                    "handle": "t1",
                    "title": "COORD-IronClaude",
                    "connected": True,
                    "agentIdentity": "claude",
                    "worktreeId": WID,
                    "worktreePath": COORD,
                }
            ]
            (tabs / "p").write_text(f"s1\n{COORD}\nt1\n")
        if name == "wait":
            (state / "standing-IronClaude.marker").write_text("x")
        if name == "ambiguous":
            (projects / "old.jsonl").write_text("{}")
            # decide prints this file's time, so it is pinned: two builds must give one answer.
            os.utime(projects / "old.jsonl", (1_700_000_000, 1_700_000_000))
        terminals = root / "terminals.json"
        terminals.write_text(
            "{broken"
            if name == "unknown"
            else json.dumps({"ok": True, "result": {"terminals": rows}})
        )
        cases[name] = [
            "decide",
            "--repo",
            REPO,
            "--worktree-path",
            COORD,
            "--worktree-id",
            WID,
            "--terminals-json",
            str(terminals),
            "--state-dir",
            str(state),
            "--tab-records-dir",
            str(tabs),
            "--projects-dir",
            str(root / "projects"),
        ]
    return cases


def test_no_answer_of_decide_reads_the_worker_list(tmp_path, monkeypatch):
    calls = []

    def reader(*a, **k):
        calls.append(a)
        raise AssertionError("worker-list was read")

    cases = _decide_cases(tmp_path)
    before = {}
    for name, args in cases.items():
        res = CliRunner().invoke(commands.coordinator_standing_group, args)
        assert res.exit_code == 0, res.output
        before[name] = json.loads(res.stdout)
    assert {a["answer"] for a in before.values()} == {
        "keep",
        "wait",
        "ambiguous",
        "unknown",
        "create",
    }

    monkeypatch.setattr(owned, "read_workers", reader)
    monkeypatch.setattr(owned, "_call", reader)
    monkeypatch.setattr(owned, "orca_runner", reader)
    monkeypatch.setattr(owned, "resolve_run", reader)
    for name, args in _decide_cases(tmp_path / "again").items():
        res = CliRunner().invoke(commands.coordinator_standing_group, args)
        assert json.loads(res.stdout) == before[name]
    assert calls == []


def test_the_saved_conversation_of_the_cases_has_a_fixed_time(tmp_path):
    for name in ("one", "two"):
        _decide_cases(tmp_path / name)
        saved = tmp_path / name / "ambiguous" / "projects" / FOLDER / "old.jsonl"
        assert saved.stat().st_mtime_ns == 1_700_000_000 * 10**9


def test_the_answer_modules_do_not_import_the_report():
    pkg = Path(decide.__file__).parent
    for name in ("decide.py", "waiting.py", "store.py", "evidence.py"):
        tree_ = ast.parse((pkg / name).read_text())
        mods = {
            (n.module or "") if isinstance(n, ast.ImportFrom) else a.name
            for n in ast.walk(tree_)
            if isinstance(n, (ast.Import, ast.ImportFrom))
            for a in (n.names if isinstance(n, ast.Import) else [None])
        }
        names = {
            a.name
            for n in ast.walk(tree_)
            if isinstance(n, ast.ImportFrom)
            for a in n.names
        }
        assert not any("owned" in m for m in mods | names), name


# --- registration --------------------------------------------------------------------------------


def test_the_group_help_lists_all_five_commands_and_owned_help_exits_0():
    result = CliRunner().invoke(main, ["coordinator-standing", "--help"])
    assert result.exit_code == 0
    for name in ("decide", "begin-create", "record", "clear", "owned"):
        assert name in result.output
    assert (
        CliRunner().invoke(main, ["coordinator-standing", "owned", "--help"]).exit_code
        == 0
    )
