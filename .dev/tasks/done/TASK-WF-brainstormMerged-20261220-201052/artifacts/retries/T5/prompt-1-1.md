b882e81c3e7d3654a70349a1be2c03256719125c
Review one task for spec compliance.

Task brief: 
## Task 5: Add `--workspace` to `engine tick` and run the clone acceptance check

Depends on: Task 4

Edit `tick_command` in `src/superclaude/cli/engine/cli.py` (the `--root` option is at lines 39-44 and is `required=True`, the call is at line 57). Make `--root` optional, add `--workspace DIR` (a plain `click.Path()`; a missing path is not a usage error), and require exactly one of them with `click.UsageError` (exit 2) when both or neither are given. The `--module` check stays shared. `--root` keeps its output and exit codes byte for byte. For `--workspace` call `run_workspace` of Task 4 and print one JSON object with `schema_version`, `status` (`no_workspace`, `exclude_unreadable`, `no_project`, `ran` or `nothing_due`), `workspace`, `candidates`, and, when projects exist, `projects` (each with `root`, `status`, `modules`) and `deferred`; the zero-project forms carry at least the keys of the source text `{"status":"no_project","workspace":"<path>","candidates":0}`. Exit 0 in every case except a project `controller_failed` or the status `exclude_unreadable` (M2), which print the same stderr line the `--root` path prints for a controller failure (the text `engine tick`, then the exception class name, `ExcludeUnreadable` for the latter) after the JSON and exit 1. Refresh the module docstring of `cli.py`, which still says the checkout comes only from `--root`.

Acceptance criteria (ids Ti.ACk in source order):
T5.AC1: Start state: none, reads no runtime id at start: src/superclaude/cli/engine/cli.py:46
T5.AC2: New tests in `tests/engine/test_cli.py` (using its `where` and `fake` fixtures) show: both flags and neither flag exit 2 with a message naming both; `--workspace` on an empty folder exits 0 with `no_project`, empty stderr and an unchanged engine state folder (A1); a missing path and a symlinked path print `no_workspace` and exit 0; an unreadable exclude file prints `exclude_unreadable`, starts no scan and exits 1 (M2); two ready clones under the workspace both run through the real worker and the JSON lists both, each under its own state key; `--module` with an unregistered name still exits 2; `tick --help` lists `--workspace` (the check the Coder template makes at boot). Every `--workspace` test sets `ORCA_CLI_COMMAND` to a missing file and `HOME` to a folder under `tmp_path` (M9: the `where` fixture sets neither), so the Orca source reports `missing`, no real Orca is called and the real `~/.aidev/engine-exclude` is never read.
T5.AC3: A5 at command level (M1): in the disposable environment of the clone check, `superclaude engine tick --module sweep --root <a folder with no .git>` prints a `sweep` row with status `degraded` and `reason_code` `scope_unknown`, exits 0, and the output is saved to `./artifacts/t5-a5-empty-root.log`.
T5.AC4: All existing `--root` tests in `tests/engine/test_cli.py`, and `tests/engine/test_runbook.py`, pass unchanged; the runbook test now sees `--workspace` among the options of `tick_command`.
T5.AC5: Clone check (source test A2, evidence owned by this task): in a disposable workspace under a temporary `HOME` and `XDG_STATE_HOME` (M14: with a valid version-1 Run ledger file made or copied outside the disposable environment (N1: with real Orca by `superclaude sweep ledger --ledger <file>`, or by hand, because that command calls Orca) and passed in `SUPERCLAUDE_RUN_LEDGER`, because without a ledger or an Orca identity the real sweep raises `BindingError` before any report; and `ORCA_CLI_COMMAND` pointing at a missing file, the only setting that guarantees no real Orca call, because unset falls back to `orca-ide` or `orca` on `PATH` (M11: with `--module sweep`, `asks` and `coord_watch` do not run)), `git clone` a repository of at least 1000 commits, run `superclaude engine tick --module sweep --workspace <that folder>` once, and save the command, the elapsed seconds, the printed JSON and the report's project-scope lines to `./artifacts/t5-a2-clone.log`. The log shows elapsed time of 160 s or less, the scope root is the clone, and "Project folders" does not read "only". A degraded status caused by missing Orca coverage is acceptable; `scope_unknown` is not, and neither is a `failed` status from `BindingError` (M14).
T5.AC6: A3 holds in `tests/engine/test_workspace.py` or `tests/engine/test_cli.py`: while a candidate's `.git/HEAD` is not yet resolvable, no state folder or lock exists for it, and it is scanned on the first tick after HEAD resolves.
Global constraints: 
## Constraints

- Changes stay in this repository. The Coder startup template (`aidev-startup`, block `aidev02-engine-tick`) is a separate pull request in another repository and is not edited here; its test (A9 of the source) is out of scope, and Task 6 only writes the handoff text for it.
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- New engine files (`discover.py`, `workspace.py`) must not import `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` enforces this for every file in `src/superclaude/cli/engine/`.
- Projects run one after another. Parallel scans are an unresolved decision of the source and are not built.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.
- The per-project cap of the source (`term_after_s` of at most 100 s) also bounds the `asks` and `coord_watch` modules that run after the sweep in the same project tick (their timeouts are 45 s and 60 s). One worker deadline (at most 105 s) covers all three modules, so a project whose sweep always runs to the cap has those two cut every cycle, not only once (M12); stage one runs `--module sweep` only, so none is cut yet. This follows the source formula and is recorded here so a reviewer does not read it as a defect of the tasks.
- The Orca `repo list --json` reply shape (an `ok` envelope holding a `repos` list whose rows carry `kind` and a folder `path`) is taken from the source and was not observed from a live Orca, because a worker cannot call Orca. Task 3 treats any other shape as an Orca failure.
Start sha: b882e81c3e7d3654a70349a1be2c03256719125c
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/engine/cli.py b/src/superclaude/cli/engine/cli.py
index 297f08276..76a46d0b5 100644
--- a/src/superclaude/cli/engine/cli.py
+++ b/src/superclaude/cli/engine/cli.py
@@ -1,8 +1,9 @@
 """``superclaude engine``: ``tick`` runs the due modules once, ``status`` reads their records.
 
 Nothing starts ``engine tick`` in Stage 1: no crontab line, no coordinator call and no automation
-change. ``tick`` never reads the working folder (the checkout comes from ``--root``) and prints one
-JSON object. The worker runs in ``/``, and a root that holds ``/`` exits 1. ``status`` writes nothing,
+change. ``tick`` never reads the working folder: the checkout comes from ``--root``, or each ready
+checkout of a folder from ``--workspace`` (issue 1561; exactly one of the two). It prints one JSON
+object. The worker runs in ``/``, and a root that holds ``/`` exits 1. ``status`` writes nothing,
 repairs nothing and takes no lock.
 """
 
@@ -35,24 +36,85 @@ def _emit(obj: dict[str, Any]) -> None:
     click.echo(json.dumps(obj, sort_keys=True))
 
 
+def _workspace_tick(workspace: str, only: str | None, specs: list) -> None:
+    """``tick --workspace``: scan each ready checkout of the folder, print one JSON object (issue 1561).
+
+    Exit 1, after the JSON, for a project whose controller failed or an exclude file that cannot be read.
+    """
+    from . import registry, worker
+    from .workspace import run_workspace
+
+    try:
+        result = run_workspace(
+            workspace,
+            only=only,
+            specs=specs,
+            refs=list(registry.MODULES),
+            runner=worker.run_tick,  # looked up now, so a test can replace it
+        )
+    except Exception as exc:  # the controller itself failed: the one case of exit 1
+        click.echo(f"[engine tick] {type(exc).__name__}", err=True)
+        sys.exit(1)
+    status = result.status
+    if result.projects:  # the overall word is "ran" when any project's worker ran
+        status = (
+            "ran" if any(p.status == "ran" for p in result.projects) else "nothing_due"
+        )
+    body: dict[str, Any] = {
+        "schema_version": SCHEMA_VERSION,
+        "status": status,
+        "workspace": result.workspace,
+        "candidates": result.candidates,
+    }
+    if result.candidates:
+        body["projects"] = [
+            {
+                "root": p.root,
+                "status": p.status,
+                "modules": list(p.modules),
+                **({"error": p.error} if p.error else {}),
+            }
+            for p in result.projects
+        ]
+        body["deferred"] = list(result.deferred)
+    _emit(body)
+    if result.failed:
+        names = [p.error for p in result.projects if p.error]
+        for name in names or ["ExcludeUnreadable"]:  # only these two cases set the flag
+            click.echo(f"[engine tick] {name}", err=True)
+        sys.exit(1)
+
+
 @engine_group.command("tick")
 @click.option(
     "--root",
-    required=True,
+    default=None,
     type=click.Path(exists=True, file_okay=False),
-    help="The checkout to scan.",
+    help="The checkout to scan (give this or --workspace).",
+)
+@click.option(
+    "--workspace",
+    default=None,
+    type=click.Path(),
+    help="A folder of checkouts: scan each ready one, least recently scanned first (give this or --root).",
 )
 @click.option("--module", "only", default=None, help="Run only this tick module.")
-def tick_command(root: str, only: str | None) -> None:
+def tick_command(root: str | None, workspace: str | None, only: str | None) -> None:
     """Run every due module once (exit 0 also when a module's own attempt failed)."""
     from . import registry
     from .worker import UntrustedCwd, run_tick
 
+    if (root is None) == (workspace is None):
+        raise click.UsageError("give exactly one of --root and --workspace")
     specs = list(registry.modules())
     if only is not None and only not in {
         s.name for s in specs if s.trigger == "engine-tick"
     }:
         raise click.UsageError(f"{only!r} is not a registered engine-tick module")
+    if workspace is not None:
+        _workspace_tick(workspace, only, specs)
+        return
+    assert root is not None  # exactly one of the two is set
     try:
         result = run_tick(root, specs=specs, refs=list(registry.MODULES), only=only)
     except Exception as exc:  # the controller itself failed: the one case of exit 1
diff --git a/tests/engine/test_cli.py b/tests/engine/test_cli.py
index 402179ecd..a5d3500ca 100644
--- a/tests/engine/test_cli.py
+++ b/tests/engine/test_cli.py
@@ -244,6 +244,175 @@ def test_engine_tick_with_root_slash_exits_1(where, fake):
     assert not (where.xdg / "superclaude").exists()  # no engine folder, no lock file
 
 
+# --- tick --workspace (issue 1561) ------------------------------------------------------------------
+# Every test sets ``ORCA_CLI_COMMAND`` to a missing file and ``HOME`` to a folder under ``tmp_path``: the
+# Orca source of discovery then reports ``missing``, no real Orca is called and the real
+# ``~/.aidev/engine-exclude`` is never read (the ``where`` fixture sets neither).
+
+SHA = "0123456789abcdef0123456789abcdef01234567"
+
+
+@pytest.fixture
+def wspace(where, tmp_path, monkeypatch):
+    monkeypatch.setenv("ORCA_CLI_COMMAND", str(tmp_path / "no-orca"))
+    monkeypatch.setenv("HOME", str(tmp_path / "home"))
+    folder = tmp_path / "workspaces"
+    folder.mkdir()
+    return folder
+
+
+def clone(parent: Path, name: str, head: str = SHA + "\n") -> Path:
+    folder = parent / name
+    (folder / ".git").mkdir(parents=True)
+    (folder / ".git" / "HEAD").write_text(head, encoding="utf-8")
+    return folder.resolve()
+
+
+def wtick(folder: Path, *extra: str):
+    return run("tick", "--workspace", str(folder), *extra)
+
+
+@pytest.mark.parametrize("args", [[], ["--root", "R", "--workspace", "W"]])
+def test_exactly_one_of_root_and_workspace_is_required(where, wspace, args):
+    args = [
+        str(where.root) if a == "R" else str(wspace) if a == "W" else a for a in args
+    ]
+
+    result = run("tick", *args)
+
+    assert result.exit_code == 2
+    assert "--root" in result.stderr and "--workspace" in result.stderr
+    assert not (where.xdg / "superclaude").exists()
+
+
+def test_a_workspace_with_no_project_prints_no_project_and_touches_nothing(
+    where, fake, wspace
+):
+    result = wtick(wspace)
+
+    assert result.exit_code == 0, result.stderr
+    assert result.stderr == ""
+    assert json.loads(result.stdout) == {
+        "schema_version": 1,
+        "status": "no_project",
+        "workspace": str(wspace),
+        "candidates": 0,
+    }
+    assert not (where.xdg / "superclaude").exists()  # A1: no state folder, no lock
+
+
+def test_a_missing_or_symlinked_workspace_prints_no_workspace_and_exits_0(
+    where, fake, wspace, tmp_path
+):
+    link = tmp_path / "link"
+    link.symlink_to(clone(tmp_path / "elsewhere", "a").parent, target_is_directory=True)
+
+    for path in (tmp_path / "absent", link):
+        result = wtick(path)
+        assert result.exit_code == 0, result.stderr
+        body = json.loads(result.stdout)
+        assert (body["status"], body["candidates"]) == ("no_workspace", 0)
+    assert not (where.xdg / "superclaude").exists()
+
+
+def test_an_unreadable_exclude_file_starts_no_scan_and_exits_1(
+    where, fake, wspace, tmp_path
+):
+    clone(wspace, "a")
+    (tmp_path / "home" / ".aidev" / "engine-exclude").mkdir(
+        parents=True
+    )  # a folder, not a file
+
+    result = wtick(wspace)
+
+    assert result.exit_code == 1
+    assert json.loads(result.stdout)["status"] == "exclude_unreadable"
+    assert result.stderr == "[engine tick] ExcludeUnreadable\n"
+    assert not (where.xdg / "superclaude").exists()
+
+
+def test_two_ready_clones_both_run_through_the_real_worker(where, fake, wspace):
+    a, b = clone(wspace, "a"), clone(wspace, "b")
+
+    result = wtick(wspace)
+
+    assert result.exit_code == 0, result.stderr
+    body = json.loads(result.stdout)
+    assert (body["status"], body["candidates"], body["deferred"]) == ("ran", 2, [])
+    assert [(p["root"], p["status"]) for p in body["projects"]] == [
+        (str(a), "ran"),
+        (str(b), "ran"),
+    ]
+    for project in body["projects"]:
+        assert [m["status"] for m in project["modules"]] == ["success"]
+    keys = {state.root_key(a), state.root_key(b)}
+    assert len(keys) == 2
+    for key in keys:
+        assert state.module_state_path(key, "fake", where.xdg).is_file()
+
+
+def test_a_controller_failure_of_one_project_prints_the_json_then_exits_1(
+    where, fake, wspace, monkeypatch
+):
+    clone(wspace, "a"), clone(wspace, "b")
+
+    def tick_one(root, **kw):
+        if Path(root).name == "a":
+            raise OSError("secret path /x/y")
+        return worker.TickResult("nothing_due")
+
+    monkeypatch.setattr(worker, "run_tick", tick_one)
+
+    result = wtick(wspace)
+
+    assert result.exit_code == 1
+    body = json.loads(result.stdout)
+    assert [(Path(p["root"]).name, p["status"]) for p in body["projects"]] == [
+        ("a", "controller_failed"),
+        ("b", "nothing_due"),
+    ]
+    assert body["projects"][0]["error"] == "OSError"
+    # the controller's quiet log line comes first; the failure line names the class only
+    assert result.stderr.splitlines()[-1] == "[engine tick] OSError"
+    assert "secret" not in result.stderr
+
+
+def test_a_candidate_is_scanned_only_once_its_head_resolves(where, fake, wspace):
+    folder = clone(
+        wspace, "a", head="ref: refs/heads/main\n"
+    )  # the ref is not there yet (A3)
+
+    first = wtick(wspace)
+
+    assert json.loads(first.stdout)["status"] == "no_project"
+    assert not (where.xdg / "superclaude").exists()  # no state folder, no lock
+    ref = folder / ".git" / "refs" / "heads" / "main"
+    ref.parent.mkdir(parents=True)
+    ref.write_text(SHA + "\n", encoding="utf-8")
+
+    second = json.loads(wtick(wspace).stdout)
+
+    assert [(p["root"], p["status"]) for p in second["projects"]] == [
+        (str(folder), "ran")
+    ]
+    assert state.module_state_path(state.root_key(folder), "fake", where.xdg).is_file()
+
+
+def test_an_unregistered_module_with_a_workspace_exits_2(where, wspace):
+    result = wtick(wspace, "--module", "nope")
+
+    assert result.exit_code == 2
+    assert "nope" in result.stderr
+    assert not (where.xdg / "superclaude").exists()
+
+
+def test_tick_help_lists_workspace():
+    result = run("tick", "--help")
+
+    assert result.exit_code == 0
+    assert "--workspace" in result.stdout and "--root" in result.stdout
+
+
 # --- status --------------------------------------------------------------------------------------
 
 

Codegraph context
index_state: fresh
access: mcp
checked_at: 2026-12-20T20:21:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1561
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1561
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed behaviour not in the diff (Grep floor): tick_command is registered through engine_group (src/superclaude/cli/main.py); its only changed signature part is --root becoming optional, and every existing --root test in tests/engine/test_cli.py runs unchanged. tests/engine/test_runbook.py reads the options of tick_command and passes. The new helper _workspace_tick calls workspace.run_workspace (Task 4, reviewed) and looks up worker.run_tick at call time. Evidence logs of the task are in .dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-201052/artifacts/: t5-a2-clone.log (clone check, 2966 commits, exit 0, elapsed seconds and Project folders line) and t5-a5-empty-root.log (scope_unknown, degraded, exit 0).
commits in the source repository: 2966
commits in the clone: 2966
command: env HOME=<tmp>/home XDG_STATE_HOME=<tmp>/xdg SUPERCLAUDE_RUN_LEDGER=/tmp/briefparts-1561/a2-ledger.json ORCA_CLI_COMMAND=<missing file> superclaude engine tick --module sweep --workspace <tmp>/ws
exit code: 0
elapsed seconds: 1.5
stdout JSON:
{"candidates": 1, "deferred": [], "projects": [{"modules": [{"duration_s": 0.0, "name": "sweep", "reason_code": null, "status": "success"}], "root": "/tmp/sc1561-a2.MNHUsrQY/ws/clone", "status": "ran"}], "schema_version": 1, "status": "ran", "workspace": "/tmp/sc1561-a2.MNHUsrQY/ws"}
stderr:
[engine workspace] projects=1 orca=none reason=set_changed
[engine workspace] ran project=/tmp/sc1561-a2.MNHUsrQY/ws/clone
report folder:
20261220-204313-sweep.json
20261220-204313-sweep.md
latest.json
report project-scope lines (grep of the newest report):
report: ws/clone/.dev/sweeps/20261220-204313-sweep.md
1:READ ONLY . observed 2026-12-20T20:43:13Z . collected 2026-12-20T20:43:13Z to 2026-12-20T20:43:13Z (not an atomic runtime snapshot)
2:Scope: Runs none . worktrees 1 . sessions 0/0 (lower bound: remote hosts not scanned) . window 6h
4:Project folders: /tmp/sc1561-a2.MNHUsrQY/ws/clone . /tmp/sc1561-a2.MNHUsrQY/ws/worktrees/clone
86:Inspection only.
clone folder: /tmp/sc1561-a2.MNHUsrQY/ws/clone (disposable, removed after this log)
command: env HOME=<tmp>/home XDG_STATE_HOME=<tmp>/xdg SUPERCLAUDE_RUN_LEDGER=/tmp/briefparts-1561/a2-ledger.json ORCA_CLI_COMMAND=<missing file> superclaude engine tick --module sweep --root <tmp>/nogit (a folder with no .git)
exit code: 0
stdout JSON:
{"modules": [{"duration_s": 0.0, "name": "sweep", "reason_code": "scope_unknown", "status": "degraded"}], "root": "/tmp/sc1561-a2.MNHUsrQY/nogit", "schema_version": 1, "status": "ran"}
stderr:

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
