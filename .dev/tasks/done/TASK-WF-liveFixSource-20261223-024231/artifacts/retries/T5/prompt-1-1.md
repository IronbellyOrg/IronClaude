a2c0041c1d1384a834cb1ce15e32ef64b810a9dd
Review one task for spec compliance.

Task brief:
## Task 5: Read the worktree of a concise worker row in the Run ledger

Depends on: Task 4

`_live_ids` in `src/superclaude/cli/sweep/ledger.py` (line 75, called only by `decide` at line 133) reads a worker's worktree only from `resource.worktreeId`; a concise row carries it only in the top-level `workspace` string (`<id>::<absolute path>`, the same form as a worktree `id` in `worktree list`), so a Run whose worktrees are live never gets the `live_worktree` reason. First add the test to `tests/run_ledger/test_rules.py` next to `test_live_worktree_run_in` (line 50): a worker row `{"dispatchId": ..., "workspace": "<id>::<path>"}` without `resource`, with `<id>::<path>` equal to the `id` of a listed worktree, gives the reasons `["live_worktree"]` and `live_worktree_ids` holding that id; record its failure before the change in `./artifacts/t5-fails-without.md`. Then make `_live_ids` read `resource.worktreeId` first and the `workspace` string when there is no `resource` worktree id, with the rest of the rule unchanged.

Acceptance criteria:
- T5.AC1: The new test fails before the change and passes after it; the failure is recorded in `./artifacts/t5-fails-without.md`.
- T5.AC2: `tests/run_ledger/test_rules.py` (including `test_live_worktree_run_in` and the last-active test at line 195) and `tests/run_ledger/test_store.py` pass unchanged.
- T5.AC3: `uv run pytest tests/run_ledger tests/sweep -q`, `uv run ruff check src tests` and `uv run ruff format --check src tests` pass.
Global constraints:

- The sweep stays read-only and keeps the one binary `orca-ide`; no allowlist template is added (the show template is replaced, so `probes.ALLOWED_ORCA` keeps its 12 entries).
- The worker session cannot call Orca (the launch-level guard refuses it): every Orca fact comes from the captures in `.dev/issues/1599/live/` and the existing fixtures; nothing in a test calls a real Orca.
- Out of scope: `src/superclaude/cli/observe/` (the dashboard reader), `tests/paid/harness.py`, `parse_worker_show`, the progress rules of issue 1599, any retry of the show call without `--full`.
- Nothing under `.claude/` is touched.

Start sha: a2c0041c1d1384a834cb1ce15e32ef64b810a9dd
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/ledger.py b/src/superclaude/cli/sweep/ledger.py
index 09a358b4a..ca81097cc 100644
--- a/src/superclaude/cli/sweep/ledger.py
+++ b/src/superclaude/cli/sweep/ledger.py
@@ -73,11 +73,19 @@ def _is_legacy(run: dict) -> bool:
 
 
 def _live_ids(workers: list, live_ids: set[str]) -> list[str]:
-    """Worker ``resource.worktreeId`` values that equal a listed worktree id, in first-seen order."""
+    """Worker worktree ids that equal a listed worktree id, in first-seen order.
+
+    The id is ``resource.worktreeId``; a concise row (Orca 1.4.295) has no ``resource`` and
+    carries the same ``<id>::<path>`` string in ``workspace`` (issue 1599).
+    """
     seen: list[str] = []
     for worker in workers:
-        resource = worker.get("resource") if isinstance(worker, dict) else None
+        if not isinstance(worker, dict):
+            continue
+        resource = worker.get("resource")
         wid = resource.get("worktreeId") if isinstance(resource, dict) else None
+        if wid is None:
+            wid = worker.get("workspace")
         if isinstance(wid, str) and wid in live_ids and wid not in seen:
             seen.append(wid)
     return seen
diff --git a/tests/run_ledger/test_rules.py b/tests/run_ledger/test_rules.py
index 9559a304c..3153eb70a 100644
--- a/tests/run_ledger/test_rules.py
+++ b/tests/run_ledger/test_rules.py
@@ -54,6 +54,15 @@ def test_live_worktree_run_in():
     assert counts["live_worktree"] == 1
 
 
+def test_live_worktree_of_a_concise_worker_row():
+    # Orca 1.4.295: a concise row has no ``resource``; its worktree is in ``workspace``.
+    row = {"dispatchId": "ctx_000000000001", "workspace": WT_FEATURE["id"]}
+    entry, counts = decide_one(run(), workers=[row])
+    assert entry["reasons"] == ["live_worktree"]
+    assert entry["live_worktree_ids"] == [WT_FEATURE["id"]]
+    assert counts["live_worktree"] == 1
+
+
 def test_deleted_worktrees_only_run_out():
     entry, _ = decide_one(
         run(),
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t5-fails-without.md b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t5-fails-without.md
new file mode 100644
index 000000000..57ddeb3d5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t5-fails-without.md
@@ -0,0 +1,9 @@
+# Task 5: the concise worker-row test before the change to `_live_ids`
+
+Run with `src/superclaude/cli/sweep/ledger.py::_live_ids` unchanged (it reads only `resource.worktreeId`).
+
+Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger/test_rules.py -k concise_worker_row -p no:cacheprovider -q`
+
+Result: `1 failed, 23 deselected`.
+
+- `tests/run_ledger/test_rules.py::test_live_worktree_of_a_concise_worker_row` FAILS at `assert entry["reasons"] == ["live_worktree"]` with `TypeError: 'NoneType' object is not subscriptable`: `decide` returns no entry for the Run at all, because the row `{"dispatchId": ..., "workspace": "<id>::<path>"}` has no `resource`, so the Run gets no `live_worktree` reason.
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t5-checks.log b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t5-checks.log
new file mode 100644
index 000000000..28773a284
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t5-checks.log
@@ -0,0 +1,6 @@
+$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger tests/sweep -q
+======================= 1748 passed, 1 warning in 22.71s =======================
+$ uv run ruff check src tests
+All checks passed!
+$ uv run ruff format --check src tests
+2249 files already formatted
Codegraph context: index_state: fresh; checked_at: 2026-12-23T03:12:36Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599.
Call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: `_live_ids` is called only by `decide` (src/superclaude/cli/sweep/ledger.py, same file), which `build_ledger` calls.
Evidence logs: ./artifacts/t5-fails-without.md (the failing run before the change) and ./artifacts/t5-checks.log (the passing runs after it).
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
