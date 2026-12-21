156c6be50e0eb0055012169ed4ee24c7d47df58c
Review one task for spec compliance.

Task brief: 
## Task 3: Add the optional Orca source to `discover.py`

Depends on: Task 2

In `src/superclaude/cli/engine/discover.py` add `orca_repos` and make `SOURCES = (orca_repos, folder_checkouts)`, the same one-function-per-source registry shape as `MODULES` in `src/superclaude/cli/engine/registry.py`. `discover` gains `runner=orca_runner` (from `src/superclaude/cli/engine/orca.py`) and `on_orca=None`, a callback that receives one of `"ok"`, `"missing"` or `"failed"` per call so the controller of Task 4 can log a change.

Rules, from the source section "Orca (optional second source)":
- `orca_repos` calls `runner(["repo", "list", "--json"])` (the argv is one module constant) and keeps rows whose `kind` is `git` and whose folder path is an absolute string. A reply counts only as `ok` when the exit code is 0, the text is JSON, `ok` is true and `result.repos` is a list; any other shape is `failed`.
- `FileNotFoundError` from the runner (no Orca binary) is `missing` and silent. A timeout, any other `OSError` or `SubprocessError`, a non-zero exit, bad JSON or a wrong shape is `failed`. In both cases the folder scan alone is returned.
- The readiness test and the exclude list apply to every candidate after the sources are merged; Orca may add a project outside the workspace (and a nested clone), and a path found by both sources appears once.

Acceptance criteria (ids Ti.ACk in source order):
T3.AC1: Tests in `tests/engine/test_discover.py` with a fake runner show: an Orca repo outside the workspace is added; a path found by both sources appears once; rows of another `kind` are dropped; an Orca-listed path that is not ready is dropped; an Orca-only path named in the exclude file is dropped (source test A8 and the exclude half of A7).
T3.AC2: The runner is called with exactly `["repo", "list", "--json"]` and once per `discover` call; the tests cover a runner that raises `FileNotFoundError` (state `missing`), raises `subprocess.TimeoutExpired`, returns exit 1, returns non-JSON and returns JSON of another shape (state `failed`), and each still returns the folder-scan results.
T3.AC3: `on_orca` is called once per `discover` with the state, and the real `orca_runner` is never reached in a test.
T3.AC4: `tests/engine/test_callsite_inventory.py`, `tests/engine/test_callsite_static.py` and `tests/engine/test_import_boundaries.py` pass unchanged (the inventory scans only `engine/orca.py` among engine files).
Global constraints: 
## Constraints

- Changes stay in this repository. The Coder startup template (`aidev-startup`, block `aidev02-engine-tick`) is a separate pull request in another repository and is not edited here; its test (A9 of the source) is out of scope, and Task 6 only writes the handoff text for it.
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- New engine files (`discover.py`, `workspace.py`) must not import `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` enforces this for every file in `src/superclaude/cli/engine/`.
- Projects run one after another. Parallel scans are an unresolved decision of the source and are not built.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.
- The per-project cap of the source (`term_after_s` of at most 100 s) also bounds the `asks` and `coord_watch` modules that run after the sweep in the same project tick (their timeouts are 45 s and 60 s). One worker deadline (at most 105 s) covers all three modules, so a project whose sweep always runs to the cap has those two cut every cycle, not only once (M12); stage one runs `--module sweep` only, so none is cut yet. This follows the source formula and is recorded here so a reviewer does not read it as a defect of the tasks.
- The Orca `repo list --json` reply shape (an `ok` envelope holding a `repos` list whose rows carry `kind` and a folder `path`) is taken from the source and was not observed from a live Orca, because a worker cannot call Orca. Task 3 treats any other shape as an Orca failure.
Start sha: 156c6be50e0eb0055012169ed4ee24c7d47df58c
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/engine/discover.py b/src/superclaude/cli/engine/discover.py
index 266350c00..45bb954bb 100644
--- a/src/superclaude/cli/engine/discover.py
+++ b/src/superclaude/cli/engine/discover.py
@@ -5,18 +5,26 @@ with its own state, lock and reports (``worker.run_tick``). It reads the disk an
 state folder, no lock, no report. Like every engine file it imports nothing from ``superclaude.cli.sweep``
 or ``superclaude.cli.asks`` (``tests/engine/test_import_boundaries.py``).
 
-A candidate is ready when ``.git/HEAD`` resolves, so a clone that is still being written is left for the
-next tick. Roots named in the exclude file (one absolute path per line) are never returned.
+Two sources feed it: the folder scan (required, works with no Orca) and the repos Orca lists (optional,
+adds projects outside the workspace and nested clones). A candidate of either source is ready when
+``.git/HEAD`` resolves, so a clone that is still being written is left for the next tick. Roots named in
+the exclude file (one absolute path per line) are never returned.
 """
 
 from __future__ import annotations
 
+import json
 import os
 import re
 import stat
+import subprocess
+from collections.abc import Callable
 from pathlib import Path
 
+from .orca import orca_runner
+
 HEAD_LIMIT = 4096  # bytes read from ``.git/HEAD``; a real one is a sha or one ref line
+ORCA_REPO_LIST = ["repo", "list", "--json"]  # the one Orca read of discovery
 _SHA = re.compile(r"[0-9a-f]{40}")
 
 
@@ -83,11 +91,19 @@ def is_ready(path: str | os.PathLike) -> bool:
     return (git / name).is_file() or _packed(git, name)
 
 
-def folder_checkouts(workspace: str | os.PathLike) -> list[Path]:
+Report = Callable[[str], None]  # receives the Orca state: ok, missing or failed
+
+
+def folder_checkouts(
+    workspace: str | os.PathLike,
+    runner: Callable[[list[str]], tuple[int, str]] | None = None,
+    report: Report | None = None,
+) -> list[Path]:
     """The direct children of ``workspace`` that hold a real ``.git`` folder (not yet tested for readiness).
 
     Names that start with ``.`` are skipped. A child that is a symlink to a folder counts; the caller
-    resolves it. A child with a ``.git`` file (a linked worktree) or no ``.git`` is left out.
+    resolves it. A child with a ``.git`` file (a linked worktree) or no ``.git`` is left out. The
+    ``runner`` and ``report`` arguments are the common shape of a source and are not used here.
     """
     found: list[Path] = []
     with os.scandir(workspace) as entries:
@@ -99,8 +115,50 @@ def folder_checkouts(workspace: str | os.PathLike) -> list[Path]:
     return found
 
 
+def orca_repos(
+    workspace: str | os.PathLike,
+    runner: Callable[[list[str]], tuple[int, str]] = orca_runner,
+    report: Report | None = None,
+) -> list[Path]:
+    """The folders of the git repos Orca lists (``orca repo list --json``), or none when it fails.
+
+    The reply counts only when the exit code is 0, the text is JSON, ``ok`` is true and ``result.repos``
+    is a list; a row counts when its ``kind`` is ``git`` and its ``path`` is an absolute string. No
+    Orca binary is state ``missing`` (silent); a timeout, another start error, a non-zero exit, bad
+    JSON or another shape is state ``failed``. The state goes to ``report`` once; either way the
+    caller keeps the folder scan.
+    """
+    paths: list[Path] = []
+    state = "ok"
+    try:
+        code, out = runner(list(ORCA_REPO_LIST))
+        data = json.loads(out) if code == 0 else None
+    except FileNotFoundError:
+        state = "missing"
+    except (OSError, subprocess.SubprocessError, ValueError, RecursionError):
+        state = "failed"
+    else:
+        result = data.get("result") if isinstance(data, dict) and data.get("ok") is True else None
+        repos = result.get("repos") if isinstance(result, dict) else None
+        if isinstance(repos, list):
+            for row in repos:
+                path = row.get("path") if isinstance(row, dict) else None
+                if (
+                    isinstance(row, dict)
+                    and row.get("kind") == "git"
+                    and isinstance(path, str)
+                    and os.path.isabs(path)
+                ):
+                    paths.append(Path(path))
+        else:
+            state = "failed"
+    if report is not None:
+        report(state)
+    return paths if state == "ok" else []
+
+
 # One function per source, in the shape of ``registry.MODULES``: a new source is one more entry.
-SOURCES = (folder_checkouts,)
+SOURCES = (orca_repos, folder_checkouts)
 
 
 def load_excludes(file: str | os.PathLike | None = None) -> set[Path]:
@@ -125,13 +183,20 @@ def load_excludes(file: str | os.PathLike | None = None) -> set[Path]:
 
 
 def discover(
-    workspace: str | os.PathLike, *, exclude_file: str | os.PathLike | None = None
+    workspace: str | os.PathLike,
+    *,
+    exclude_file: str | os.PathLike | None = None,
+    runner: Callable[[list[str]], tuple[int, str]] = orca_runner,
+    on_orca: Report | None = None,
 ) -> list[Path]:
     """The resolved, sorted roots of the ready checkouts of ``workspace`` that are not excluded.
 
-    Raises ``NoWorkspace`` when ``workspace`` is missing, a symlink or not a folder, and
-    ``ExcludeUnreadable`` when the exclude file cannot be read. Duplicates (two names for one folder)
-    collapse by resolved path.
+    The candidates of every source are merged first (duplicates collapse by resolved path); readiness
+    and the exclude list then apply to each of them, whatever its source, so an Orca repo outside the
+    workspace is returned only when ready. ``runner`` is the Orca runner (called once, with
+    ``ORCA_REPO_LIST``) and ``on_orca`` receives its state once. Raises ``NoWorkspace`` when
+    ``workspace`` is missing, a symlink or not a folder, and ``ExcludeUnreadable`` when the exclude
+    file cannot be read.
     """
     root = Path(workspace)
     if os.path.islink(root) or not root.is_dir():
@@ -139,5 +204,5 @@ def discover(
     excluded = load_excludes(exclude_file)
     candidates: set[Path] = set()
     for source in SOURCES:
-        candidates.update(Path(p).resolve() for p in source(root))
+        candidates.update(Path(p).resolve() for p in source(root, runner, on_orca))
     return sorted(p for p in candidates if p not in excluded and is_ready(p))
diff --git a/tests/engine/test_discover.py b/tests/engine/test_discover.py
index 8525c3fb0..be8e489ac 100644
--- a/tests/engine/test_discover.py
+++ b/tests/engine/test_discover.py
@@ -5,7 +5,9 @@ Everything runs on temporary folders. Discovery writes nothing, so the engine st
 
 from __future__ import annotations
 
+import json
 import os
+import subprocess
 
 import pytest
 
@@ -28,6 +30,8 @@ def ws(tmp_path, monkeypatch):
     xdg.mkdir()
     monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
     monkeypatch.setenv("HOME", str(tmp_path / "home"))
+    # no real Orca: a missing file makes the Orca source report ``missing`` (tests of the source pass a fake runner)
+    monkeypatch.setenv("ORCA_CLI_COMMAND", str(tmp_path / "no-orca"))
     root = tmp_path / "workspaces"
     root.mkdir()
     return root
@@ -214,3 +218,115 @@ def test_discovery_writes_nothing(ws, tmp_path):
     discover(ws)
     assert state_tree(tmp_path) == []
     assert sorted(os.listdir(ws)) == before
+
+
+# --- the Orca source (source test A8) --------------------------------------------------------
+
+
+class Runner:
+    """A fake Orca runner: records its argv and answers with ``(exit code, stdout)`` or raises."""
+
+    def __init__(self, reply=None, raises=None):
+        self.reply, self.raises, self.calls = reply, raises, []
+
+    def __call__(self, args):
+        self.calls.append(list(args))
+        if self.raises is not None:
+            raise self.raises
+        return self.reply
+
+
+def repos(*rows):
+    return (0, json.dumps({"ok": True, "result": {"repos": list(rows)}}))
+
+
+def row(path, kind="git"):
+    return {"path": str(path), "kind": kind, "displayName": "x"}
+
+
+def states(ws, runner, **kwargs):
+    seen = []
+    found = discover(ws, runner=runner, on_orca=seen.append, **kwargs)
+    return found, seen
+
+
+def test_an_orca_repo_outside_the_workspace_is_added(ws, tmp_path):
+    outside = make_checkout(tmp_path / "elsewhere", "gamma")
+    alpha = make_checkout(ws, "alpha")
+    runner = Runner(repos(row(outside)))
+
+    found, seen = states(ws, runner)
+
+    assert sorted(found) == sorted([outside.resolve(), alpha.resolve()])
+    assert seen == ["ok"]
+    assert runner.calls == [["repo", "list", "--json"]]  # one call, exactly this argv
+
+
+def test_a_nested_clone_listed_by_orca_is_added(ws):
+    nested = make_checkout(ws / "org", "repo")
+    assert states(ws, Runner(repos(row(nested))))[0] == [nested.resolve()]
+
+
+def test_a_path_found_by_both_sources_appears_once(ws):
+    alpha = make_checkout(ws, "alpha")
+    found, _ = states(ws, Runner(repos(row(alpha))))
+    assert found == [alpha.resolve()]
+
+
+def test_rows_of_another_kind_or_shape_are_dropped(ws, tmp_path):
+    folder = make_checkout(tmp_path / "elsewhere", "folder")
+    runner = Runner(
+        repos(
+            row(folder, kind="folder"),
+            {"kind": "git"},  # no path
+            {"kind": "git", "path": "relative/path"},
+            "not a row",
+        )
+    )
+    assert states(ws, runner)[0] == []
+
+
+def test_an_orca_listed_path_that_is_not_ready_is_dropped(ws, tmp_path):
+    half = make_checkout(tmp_path / "elsewhere", "half", head=None)
+    assert states(ws, Runner(repos(row(half))))[0] == []
+
+
+def test_an_orca_only_path_named_in_the_exclude_file_is_dropped(ws, tmp_path):
+    outside = make_checkout(tmp_path / "elsewhere", "gamma")
+    listing = tmp_path / "exclude"
+    listing.write_text(str(outside) + "\n", encoding="utf-8")
+    assert states(ws, Runner(repos(row(outside))), exclude_file=listing)[0] == []
+
+
+@pytest.mark.parametrize(
+    ("runner", "state"),
+    [
+        (Runner(raises=FileNotFoundError("no binary")), "missing"),
+        (Runner(raises=subprocess.TimeoutExpired("cmd", 30)), "failed"),
+        (Runner(raises=PermissionError("denied")), "failed"),
+        (Runner(reply=(1, "")), "failed"),
+        (Runner(reply=(0, "this is not json")), "failed"),
+        (Runner(reply=(0, json.dumps({"ok": False, "result": {"repos": []}}))), "failed"),
+        (Runner(reply=(0, json.dumps({"ok": True, "result": {"runs": []}}))), "failed"),
+        (Runner(reply=(0, json.dumps([1, 2]))), "failed"),
+    ],
+)
+def test_an_orca_failure_leaves_the_folder_scan(ws, runner, state):
+    alpha = make_checkout(ws, "alpha")
+    found, seen = states(ws, runner)
+    assert found == [alpha.resolve()]
+    assert seen == [state]
+
+
+def test_the_default_runner_is_the_engine_runner():
+    from superclaude.cli.engine.orca import orca_runner
+
+    assert disc.orca_repos.__defaults__[0] is orca_runner
+    assert disc.ORCA_REPO_LIST == ["repo", "list", "--json"]
+    assert disc.SOURCES == (disc.orca_repos, disc.folder_checkouts)
+
+
+def test_a_missing_binary_is_the_missing_state_with_the_default_runner(ws):
+    seen = []
+    discover(ws, on_orca=seen.append)  # the fixture points the command at a file that is not there
+    assert seen == ["missing"]

Codegraph context
index_state: fresh
checked_at: 2026-12-20T20:21:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1561
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1561
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed behaviour not in the diff (Grep floor): src/superclaude/cli/engine/orca.py:30 orca_runner (imported, unchanged); tests/engine/test_callsite_inventory.py scans engine/orca.py and the asks, ledger and coord_watch callers, not discover.py (it passes unchanged); tests/engine/test_import_boundaries.py applies to discover.py (it passes). The diff also edits the fixture of tests/engine/test_discover.py delivered by Task 2 so no test reaches a real Orca.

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
