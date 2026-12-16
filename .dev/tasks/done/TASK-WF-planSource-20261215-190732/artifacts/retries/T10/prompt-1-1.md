539e5d0bc2f146b8e813a939f16fb1b23aa4df02
Review one task for spec compliance.

Task brief: ## Task 10: Add the `owned` ownership report

Depends on: Task 7, Task 9

Add `src/superclaude/cli/coord_standing/owned.py` and an `owned --repo <Repo>` command in `src/superclaude/cli/coord_standing/commands.py`. It resolves the Run the way the ask relay does: the Run bound to this terminal through `bind_run` of `src/superclaude/cli/sweep/probes.py` (:482), else the project Run found by `discover_project_run` of `src/superclaude/cli/asks/relay.py` (:244), reporting `unknown` instead of guessing when neither gives exactly one Run. It then reads `orchestration worker-list --run <id> --json` (worker rows carry `resource.worktreeId`, as `src/superclaude/cli/sweep/ledger.py:75` reads them) and the Orca worktree list for the repo, and prints JSON with the Run id, `under_run` (worktrees of the project that have a worker in the Run) and `not_under_run` (the rest). Every Orca call goes through a checked runner built with `checked_runner` from `src/superclaude/cli/asks/policy.py` (:57) and its own `Policy` listing exactly the argv it uses; do not edit `src/superclaude/cli/sweep/ledger.py` or the ask policies. The report is read-only: it attaches nothing, restarts nothing and never gates `decide`. The printed text names its limit: it is a measured report, the coordinator rules (Task 16) decide which listed worktrees get a new agent, and no existing agent is attached to a Run.

Covers: REQ-1399002, REQ-1399003

Acceptance criteria:
- `tests/cli/test_coordinator_standing_owned.py` passes: with a fake Orca, `owned` lists the worktrees of the project that have a worker under the Run as `under_run` and the others as `not_under_run`; a failed `worker-list` read gives a non-zero exit and an error message, not an empty report.
- A test replaces the `worker-list` reader with one that raises on any call, runs `decide` for every answer case of Tasks 4 to 6, and asserts every answer is unchanged and the reader was never called (the session answer does not depend on the ownership report).
- A project with several or no Runs gives `unknown` for the Run and no guess.
- The command issues only the Orca argv listed in its policy (a test passes an unlisted argv and sees it refused).
- `uv run superclaude coordinator-standing --help` lists all five commands (`decide`, `begin-create`, `record`, `clear`, `owned`) and `uv run superclaude coordinator-standing owned --help` exits 0; `uv run pytest tests/cli/ -v` still passes.

AC ids (source order): T10.AC1, T10.AC2, T10.AC3, T10.AC4, T10.AC5
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 539e5d0bc2f146b8e813a939f16fb1b23aa4df02
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_standing/owned.py b/src/superclaude/cli/coord_standing/owned.py
new file mode 100644
index 000000000..bb3956c67
--- /dev/null
+++ b/src/superclaude/cli/coord_standing/owned.py
@@ -0,0 +1,225 @@
+"""``coordinator-standing owned``: which worktrees of the project have a worker under the Run (issue 1399).
+
+A measured, read-only report. It attaches nothing, restarts nothing and never gates ``decide``. The coordinator
+rules decide which listed worktrees get a new agent; no existing agent or terminal is attached to a Run.
+
+The Run is found the way the ask relay finds it: the Run bound to this terminal (``probes.bind_run``), and only
+when none is bound the one project Run (``relay.discover_project_run``). With neither giving exactly one Run the
+report says ``unknown`` and guesses nothing. The report then reads ``orchestration worker-list`` for that Run and
+``worktree list`` through a checked runner that admits only the argv of ``OWNED_ORCA``. ``bind_run`` and
+``discover_project_run`` keep the policies of their own callers (the sweep's and the ask net's read policies).
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+from pathlib import PurePosixPath
+
+from superclaude.cli.asks import relay
+from superclaude.cli.asks.policy import checked_runner
+from superclaude.cli.engine.allowlist import Policy
+from superclaude.cli.engine.orca import orca_runner
+from superclaude.cli.sweep import probes
+
+SCHEMA = "coordinator-standing-owned/1"
+NO_BINDING_PREFIX = "no Run bound"
+PAGE_LIMIT = 100
+MAX_PAGES = 50
+LIMIT_NOTE = (
+    "Measured report only: the coordinator rules decide which listed worktrees get a new agent, "
+    "and no existing agent or terminal is attached to a Run."
+)
+
+# The Orca argv this report runs, and no other.
+OWNED_ORCA = Policy(
+    (
+        ("worktree", "list", "--json"),
+        (
+            "orchestration",
+            "worker-list",
+            "--run",
+            "<run>",
+            "--json",
+            "--limit",
+            "<limit>",
+        ),
+        (
+            *("orchestration", "worker-list", "--run", "<run>", "--json"),
+            *("--limit", "<limit>", "--cursor", "<cursor>"),
+        ),
+    ),
+    {
+        "<run>": probes.RUN_ID_RE,
+        "<limit>": probes.LIMIT_RE,
+        "<cursor>": probes.CURSOR_RE,
+    },
+)
+owned_runner = checked_runner(OWNED_ORCA, lambda: orca_runner)
+
+
+class OwnedFailure(Exception):
+    """An Orca read of the report failed; the message says which and why."""
+
+
+def resolve_run() -> tuple[str | None, str]:
+    """``(run id, how)``; ``(None, reason)`` when the Run cannot be named without guessing."""
+    try:
+        return probes.bind_run(probes.Budget()), "bound to this terminal"
+    except probes.BindingError as exc:
+        if not str(exc).startswith(NO_BINDING_PREFIX):
+            return None, str(exc)
+    found = relay.discover_project_run()
+    if found.kind == "found" and found.run_id:
+        return found.run_id, "the one project Run"
+    return None, found.message or f"project Run lookup: {found.kind}"
+
+
+def _call(runner, args: list[str]) -> dict:
+    shown = "orca " + " ".join(args[:3])
+    try:
+        code, out = runner(args)
+    except FileNotFoundError:
+        raise OwnedFailure("the Orca CLI was not found") from None
+    except subprocess.TimeoutExpired:
+        raise OwnedFailure(f"`{shown}` timed out") from None
+    except OSError as exc:
+        raise OwnedFailure(f"`{shown}` did not run ({type(exc).__name__})") from None
+    if code != 0:
+        raise OwnedFailure(f"`{shown}` exited {code}")
+    try:
+        data = json.loads(out)
+    except ValueError:
+        raise OwnedFailure(f"`{shown}` did not return JSON") from None
+    result = data.get("result") if isinstance(data, dict) else None
+    if (
+        not isinstance(data, dict)
+        or data.get("ok") is not True
+        or not isinstance(result, dict)
+    ):
+        raise OwnedFailure(f"`{shown}` did not return an ok reply")
+    return result
+
+
+def read_workers(runner, run_id: str) -> list[dict]:
+    """Every worker row of the Run, paging ``worker-list`` by ``result.page``."""
+    workers: list[dict] = []
+    seen: set[str] = set()
+    cursor: str | None = None
+    for _ in range(MAX_PAGES):
+        args = [
+            "orchestration",
+            "worker-list",
+            "--run",
+            run_id,
+            "--json",
+            "--limit",
+            str(PAGE_LIMIT),
+        ]
+        if cursor is not None:
+            args += ["--cursor", cursor]
+        result = _call(runner, args)
+        rows = result.get("workers")
+        if not isinstance(rows, list):
+            raise OwnedFailure(
+                "`orca orchestration worker-list` returned no workers list"
+            )
+        workers += [r for r in rows if isinstance(r, dict)]
+        page = result.get("page")
+        if not (isinstance(page, dict) and page.get("hasMore") is True):
+            return workers
+        cursor = page.get("nextCursor")
+        if not isinstance(cursor, str) or cursor in seen:
+            raise OwnedFailure(
+                "`orca orchestration worker-list` repeated or lost its cursor"
+            )
+        seen.add(cursor)
+    raise OwnedFailure("`orca orchestration worker-list` needed too many pages")
+
+
+def read_worktrees(runner) -> list[dict]:
+    result = _call(runner, ["worktree", "list", "--json"])
+    rows = result.get("worktrees")
+    if not isinstance(rows, list):
+        raise OwnedFailure("`orca worktree list` returned no worktrees list")
+    if result.get("truncated") is True:
+        raise OwnedFailure(
+            "`orca worktree list` was cut short, so the report would be incomplete"
+        )
+    return [r for r in rows if isinstance(r, dict)]
+
+
+def project_worktrees(rows: list[dict], repo: str) -> list[dict]:
+    """The worktrees of the project ``repo``: rows of the repo id that its main checkout, or its folder, names."""
+    ids: set[str] = set()
+    for row in rows:
+        path = row.get("path")
+        if not isinstance(path, str) or not isinstance(row.get("repoId"), str):
+            continue
+        p = PurePosixPath(path)
+        if (
+            row.get("isMainWorktree") is True and p.name == repo
+        ) or p.parent.name == repo:
+            ids.add(row["repoId"])
+    return [
+        r
+        for r in rows
+        if r.get("repoId") in ids
+        and isinstance(r.get("id"), str)
+        and isinstance(r.get("path"), str)
+        and r.get("isArchived") is not True
+        and r.get("isBare") is not True
+    ]
+
+
+def worker_worktree_ids(workers: list[dict]) -> dict[str, int]:
+    """``resource.worktreeId`` of each worker row, with the number of workers on it."""
+    counts: dict[str, int] = {}
+    for worker in workers:
+        resource = worker.get("resource")
+        wid = resource.get("worktreeId") if isinstance(resource, dict) else None
+        if isinstance(wid, str):
+            counts[wid] = counts.get(wid, 0) + 1
+    return counts
+
+
+def _entry(row: dict, workers: int) -> dict:
+    return {
+        "id": row["id"],
+        "path": row["path"],
+        "name": row.get("displayName"),
+        "branch": row.get("branch"),
+        "main": row.get("isMainWorktree") is True,
+        "coordinator": row["path"].endswith("/Coordinator"),
+        "workers": workers,
+    }
+
+
+def build_report(repo: str, resolve=None, runner=None) -> dict:
+    """The report object. Raises ``OwnedFailure`` when an Orca read fails; never an empty report for that.
+
+    ``resolve`` and ``runner`` default to this module's ``resolve_run`` and ``owned_runner``, looked up at call
+    time so a test that patches them lands.
+    """
+    runner = runner or owned_runner
+    run_id, how = (resolve or resolve_run)()
+    report: dict = {"schema": SCHEMA, "repo": repo, "limit": LIMIT_NOTE}
+    if run_id is None:
+        return {
+            **report,
+            "run": "unknown",
+            "reason": how,
+            "under_run": None,
+            "not_under_run": None,
+        }
+    counts = worker_worktree_ids(read_workers(runner, run_id))
+    rows = project_worktrees(read_worktrees(runner), repo)
+    under = [_entry(r, counts[r["id"]]) for r in rows if r["id"] in counts]
+    others = [_entry(r, 0) for r in rows if r["id"] not in counts]
+    return {
+        **report,
+        "run": run_id,
+        "found": how,
+        "under_run": under,
+        "not_under_run": others,
+    }

--- a/src/superclaude/cli/coord_standing/commands.py
+++ b/src/superclaude/cli/coord_standing/commands.py
@@ -23,6 +23,7 @@
 from superclaude.cli.engine.state import LockTimeout, locked
 
 from . import decide as decide_mod
+from . import owned as owned_mod
 from . import store, waiting
 from .evidence import read_conversations
 
@@ -302,3 +303,22 @@
         json.dumps({"schema": decide_mod.SCHEMA, "repo": repo, "removed": removed})
     )
     sys.exit(0)
+
+
+@coordinator_standing_group.command("owned")
+@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
+def owned_command(repo: str) -> None:
+    """Report which worktrees of the project have a worker under the Run (read-only).
+
+    Prints JSON with the Run id (or "unknown" when no single Run can be named), `under_run` (worktrees with a
+    worker in the Run) and `not_under_run` (the rest). It is a measured report: the coordinator rules decide
+    which listed worktrees get a new agent, and no existing agent or terminal is attached to a Run. It never
+    gates `decide`. A failed Orca read exits 3 with a message, never an empty report.
+    """
+    _checked_repo(repo, None)
+    try:
+        report = owned_mod.build_report(repo)
+    except owned_mod.OwnedFailure as exc:
+        _fail(EXIT_INTERNAL, f"owned report failed: {exc}")
+    click.echo(json.dumps(report))
+    sys.exit(0)

diff --git a/tests/cli/test_coordinator_standing_owned.py b/tests/cli/test_coordinator_standing_owned.py
new file mode 100644
index 000000000..abf5ef2db
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_owned.py
@@ -0,0 +1,421 @@
+"""Task 10 of issue 1399: the read-only ``owned`` ownership report."""
+
+from __future__ import annotations
+
+import ast
+import json
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.asks import relay
+from superclaude.cli.coord_standing import commands, decide, owned
+from superclaude.cli.engine.allowlist import ArgvRejected, check
+from superclaude.cli.main import main
+from superclaude.cli.sweep import probes
+
+REPO = "IronClaude"
+RUN = "run_0123456789ab"
+BASE = "/home/coder/workspaces/worktrees/IronClaude"
+
+
+def wt(name, repo_id="r1", main_checkout=False, archived=False, path=None):
+    path = path or f"{BASE}/{name}"
+    return {
+        "id": f"{repo_id}::{path}",
+        "repoId": repo_id,
+        "path": path,
+        "displayName": name,
+        "branch": f"refs/heads/x/{name}",
+        "isMainWorktree": main_checkout,
+        "isArchived": archived,
+        "isBare": False,
+    }
+
+
+def worker(worktree_id, wid="w"):
+    return {"id": wid, "resource": {"worktreeId": worktree_id}}
+
+
+class FakeOrca:
+    """Answers worker-list (two pages) and worktree list; records every argv."""
+
+    def __init__(self, worktrees, workers, fail=None):
+        self.worktrees, self.workers, self.fail = worktrees, workers, fail
+        self.calls: list[list[str]] = []
+
+    def __call__(self, argv):
+        self.calls.append(list(argv))
+        if self.fail in argv[:2]:
+            return 1, ""
+        if argv[:2] == ["worktree", "list"]:
+            return 0, json.dumps(
+                {
+                    "ok": True,
+                    "result": {"worktrees": self.worktrees, "truncated": False},
+                }
+            )
+        if argv[:2] == ["orchestration", "worker-list"]:
+            assert argv[argv.index("--run") + 1] == RUN
+            half = len(self.workers) // 2 or 1
+            if "--cursor" in argv:
+                rows, page = self.workers[half:], {"hasMore": False}
+            else:
+                rows = self.workers[:half]
+                page = {"hasMore": len(self.workers) > half, "nextCursor": "c1"}
+            return 0, json.dumps(
+                {"ok": True, "result": {"workers": rows, "page": page}}
+            )
+        raise AssertionError(argv)
+
+
+def resolve_one():
+    return RUN, "bound to this terminal"
+
+
+def tree():
+    return [
+        wt("IronClaude", main_checkout=True, path="/home/coder/workspaces/IronClaude"),
+        wt("Coordinator"),
+        wt("issue-1"),
+        wt("issue-2"),
+        wt("issue-3"),
+        wt("old", archived=True),
+        wt(
+            "other-repo-main",
+            repo_id="r2",
+            main_checkout=True,
+            path="/home/coder/workspaces/Coder",
+        ),
+        wt(
+            "other-1",
+            repo_id="r2",
+            path="/home/coder/workspaces/worktrees/Coder/other-1",
+        ),
+    ]
+
+
+def test_under_run_and_not_under_run_follow_the_workers_of_the_run():
+    rows = tree()
+    ids = {r["displayName"]: r["id"] for r in rows}
+    fake = FakeOrca(
+        rows,
+        [
+            worker(ids["issue-1"], "a"),
+            worker(ids["issue-1"], "b"),
+            worker(ids["issue-2"], "c"),
+        ],
+    )
+    report = owned.build_report(REPO, resolve_one, fake)
+    assert report["run"] == RUN
+    assert {e["name"]: e["workers"] for e in report["under_run"]} == {
+        "issue-1": 2,
+        "issue-2": 1,
+    }
+    assert {e["name"] for e in report["not_under_run"]} == {
+        "IronClaude",
+        "Coordinator",
+        "issue-3",
+    }
+    assert all(e["workers"] == 0 for e in report["not_under_run"])
+    flags = {e["name"]: (e["main"], e["coordinator"]) for e in report["not_under_run"]}
+    assert flags["IronClaude"] == (True, False) and flags["Coordinator"] == (
+        False,
+        True,
+    )
+    names = {e["name"] for e in report["under_run"] + report["not_under_run"]}
+    assert (
+        "old" not in names and "other-1" not in names and "other-repo-main" not in names
+    )  # archived, other repo
+
+
+def test_workers_are_read_across_pages_and_a_worker_on_another_repo_is_ignored():
+    rows = tree()
+    ids = {r["displayName"]: r["id"] for r in rows}
+    fake = FakeOrca(
+        rows, [worker(ids["issue-1"]), worker(ids["issue-2"]), worker(ids["other-1"])]
+    )
+    report = owned.build_report(REPO, resolve_one, fake)
+    assert {e["name"] for e in report["under_run"]} == {"issue-1", "issue-2"}
+    assert sum("--cursor" in c for c in fake.calls) == 1
+
+
+def test_the_report_says_what_it_is_and_what_it_is_not():
+    report = owned.build_report(REPO, resolve_one, FakeOrca(tree(), []))
+    assert "Measured report only" in report["limit"]
+    assert "no existing agent or terminal is attached to a Run" in report["limit"]
+
+
+@pytest.mark.parametrize("failing", ["worker-list", "worktree"])
+def test_a_failed_read_raises_and_the_command_exits_3_with_a_message(
+    monkeypatch, failing
+):
+    fake = FakeOrca(tree(), [], fail=failing)
+    with pytest.raises(owned.OwnedFailure):
+        owned.build_report(REPO, resolve_one, fake)
+    monkeypatch.setattr(owned, "resolve_run", resolve_one)
+    monkeypatch.setattr(owned, "orca_runner", fake)
+    result = CliRunner().invoke(
+        commands.coordinator_standing_group, ["owned", "--repo", REPO]
+    )
+    assert result.exit_code == 3
+    assert "owned report failed" in result.output
+    assert result.stdout == ""
+
+
+def test_a_truncated_worktree_list_is_a_failure():
+    def runner(argv):
+        if argv[0] == "worktree":
+            return 0, json.dumps(
+                {"ok": True, "result": {"worktrees": tree(), "truncated": True}}
+            )
+        return 0, json.dumps({"ok": True, "result": {"workers": [], "page": {}}})
+
+    with pytest.raises(owned.OwnedFailure):
+        owned.build_report(REPO, resolve_one, runner)
+
+
+def test_the_command_prints_the_report_for_a_found_run(monkeypatch):
+    monkeypatch.setattr(owned, "resolve_run", resolve_one)
+    monkeypatch.setattr(owned, "orca_runner", FakeOrca(tree(), []))
+    result = CliRunner().invoke(
+        commands.coordinator_standing_group, ["owned", "--repo", REPO]
+    )
+    assert result.exit_code == 0, result.output
+    assert json.loads(result.stdout)["run"] == RUN
+
+
+# --- the Run -------------------------------------------------------------------------------------
+
+
+def no_binding(_budget):
+    raise probes.BindingError("no Run bound: pass --run <id>")
+
+
+@pytest.mark.parametrize("kind", ["missing", "ambiguous", "unreadable"])
+def test_no_single_project_run_gives_unknown_and_no_guess(monkeypatch, kind):
+    monkeypatch.setattr(probes, "bind_run", no_binding)
+    monkeypatch.setattr(
+        relay,
+        "discover_project_run",
+        lambda: relay.Discovery(kind, message=f"{kind}: pass --run"),
+    )
+    fake = FakeOrca(tree(), [])
+    report = owned.build_report(REPO, runner=fake)
+    assert report["run"] == "unknown" and kind in report["reason"]
+    assert report["under_run"] is None and report["not_under_run"] is None
+    assert fake.calls == []  # nothing is read for a guessed Run
+
+
+def test_the_bound_run_wins_and_the_project_lookup_is_not_asked(monkeypatch):
+    monkeypatch.setattr(probes, "bind_run", lambda _b: RUN)
+
+    def boom():
+        raise AssertionError("project lookup")
+
+    monkeypatch.setattr(relay, "discover_project_run", boom)
+    assert owned.resolve_run() == (RUN, "bound to this terminal")
+
+
+def test_an_unreadable_binding_never_falls_back_to_the_project_run(monkeypatch):
+    def unavailable(_b):
+        raise probes.BindingError(
+            "Orca unavailable (timeout); no Run binding could be established"
+        )
+
+    monkeypatch.setattr(probes, "bind_run", unavailable)
+    monkeypatch.setattr(
+        relay, "discover_project_run", lambda: pytest.fail("project lookup")
+    )
+    run_id, reason = owned.resolve_run()
+    assert run_id is None and "Orca unavailable" in reason
+
+
+def test_only_no_binding_falls_back_to_the_one_project_run(monkeypatch):
+    monkeypatch.setattr(probes, "bind_run", no_binding)
+    monkeypatch.setattr(
+        relay, "discover_project_run", lambda: relay.Discovery("found", run_id=RUN)
+    )
+    assert owned.resolve_run() == (RUN, "the one project Run")
+
+
+# --- the policy ----------------------------------------------------------------------------------
+
+
+def test_the_runner_admits_only_the_listed_argv():
+    seen = []
+    runner = owned.checked_runner(
+        owned.OWNED_ORCA, lambda: lambda argv: seen.append(argv) or (0, "{}")
+    )
+    runner(["worktree", "list", "--json"])
+    runner(["orchestration", "worker-list", "--run", RUN, "--json", "--limit", "100"])
+    runner(
+        [
+            "orchestration",
+            "worker-list",
+            "--run",
+            RUN,
+            "--json",
+            "--limit",
+            "100",
+            "--cursor",
+            "abc",
+        ]
+    )
+    assert len(seen) == 3
+    for bad in (
+        ["terminal", "close", "--terminal", "term_x", "--tab", "--json"],
+        ["orchestration", "send", "--to", f"run:{RUN}", "--type", "status"],
+        [
+            "orchestration",
+            "worker-list",
+            "--run",
+            "not-a-run",
+            "--json",
+            "--limit",
+            "100",
+        ],
+        ["orchestration", "worker-start", "--worktree", "path:/x"],
+        ["worktree", "list", "--json", "--include-remote"],
+        ["worktree", "rm", "--worktree", "name:x"],
+    ):
+        with pytest.raises(ArgvRejected):
+            runner(bad)
+    assert len(seen) == 3
+
+
+def test_the_command_issues_only_policy_argv(monkeypatch):
+    fake = FakeOrca(tree(), [])
+    monkeypatch.setattr(owned, "resolve_run", resolve_one)
+    monkeypatch.setattr(owned, "orca_runner", fake)
+    CliRunner().invoke(commands.coordinator_standing_group, ["owned", "--repo", REPO])
+    assert fake.calls
+    for argv in fake.calls:
+        check(owned.OWNED_ORCA, argv)
+
+
+# --- decide does not depend on the report -------------------------------------------------------
+
+FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
+COORD = f"{BASE}/Coordinator"
+WID = f"r1::{COORD}"
+
+
+def _decide_cases(tmp: Path):
+    """Every answer: keep, wait, ambiguous, unknown, create; as argument lists for ``decide``."""
+    cases = {}
+    for name in ("keep", "wait", "ambiguous", "unknown", "create"):
+        root = tmp / name
+        tabs, projects, state = (
+            root / "tabs",
+            root / "projects" / FOLDER,
+            root / "state",
+        )
+        for d in (tabs, projects, state):
+            d.mkdir(parents=True)
+        rows = []
+        if name == "keep":
+            rows = [
+                {
+                    "handle": "t1",
+                    "title": "COORD-IronClaude",
+                    "connected": True,
+                    "agentIdentity": "claude",
+                    "worktreeId": WID,
+                    "worktreePath": COORD,
+                }
+            ]
+            (tabs / "p").write_text(f"s1\n{COORD}\nt1\n")
+        if name == "wait":
+            (state / "standing-IronClaude.marker").write_text("x")
+        if name == "ambiguous":
+            (projects / "old.jsonl").write_text("{}")
+        terminals = root / "terminals.json"
+        terminals.write_text(
+            "{broken"
+            if name == "unknown"
+            else json.dumps({"ok": True, "result": {"terminals": rows}})
+        )
+        cases[name] = [
+            "decide",
+            "--repo",
+            REPO,
+            "--worktree-path",
+            COORD,
+            "--worktree-id",
+            WID,
+            "--terminals-json",
+            str(terminals),
+            "--state-dir",
+            str(state),
+            "--tab-records-dir",
+            str(tabs),
+            "--projects-dir",
+            str(root / "projects"),
+        ]
+    return cases
+
+
+def test_no_answer_of_decide_reads_the_worker_list(tmp_path, monkeypatch):
+    calls = []
+
+    def reader(*a, **k):
+        calls.append(a)
+        raise AssertionError("worker-list was read")
+
+    cases = _decide_cases(tmp_path)
+    before = {}
+    for name, args in cases.items():
+        res = CliRunner().invoke(commands.coordinator_standing_group, args)
+        assert res.exit_code == 0, res.output
+        before[name] = json.loads(res.stdout)
+    assert {a["answer"] for a in before.values()} == {
+        "keep",
+        "wait",
+        "ambiguous",
+        "unknown",
+        "create",
+    }
+
+    monkeypatch.setattr(owned, "read_workers", reader)
+    monkeypatch.setattr(owned, "_call", reader)
+    monkeypatch.setattr(owned, "orca_runner", reader)
+    monkeypatch.setattr(owned, "resolve_run", reader)
+    for name, args in _decide_cases(tmp_path / "again").items():
+        res = CliRunner().invoke(commands.coordinator_standing_group, args)
+        assert json.loads(res.stdout) == before[name]
+    assert calls == []
+
+
+def test_the_answer_modules_do_not_import_the_report():
+    pkg = Path(decide.__file__).parent
+    for name in ("decide.py", "waiting.py", "store.py", "evidence.py"):
+        tree_ = ast.parse((pkg / name).read_text())
+        mods = {
+            (n.module or "") if isinstance(n, ast.ImportFrom) else a.name
+            for n in ast.walk(tree_)
+            if isinstance(n, (ast.Import, ast.ImportFrom))
+            for a in (n.names if isinstance(n, ast.Import) else [None])
+        }
+        names = {
+            a.name
+            for n in ast.walk(tree_)
+            if isinstance(n, ast.ImportFrom)
+            for a in n.names
+        }
+        assert not any("owned" in m for m in mods | names), name
+
+
+# --- registration --------------------------------------------------------------------------------
+
+
+def test_the_group_help_lists_all_five_commands_and_owned_help_exits_0():
+    result = CliRunner().invoke(main, ["coordinator-standing", "--help"])
+    assert result.exit_code == 0
+    for name in ("decide", "begin-create", "record", "clear", "owned"):
+        assert name in result.output
+    assert (
+        CliRunner().invoke(main, ["coordinator-standing", "owned", "--help"]).exit_code
+        == 0
+    )

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
