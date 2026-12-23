fd29f252075375a9c817605957d8858d861a3f69
Review one task for spec compliance.

Task brief:
## Task 4: Follow a concise worker-list reply to its next page in the Run ledger

Depends on: Task 3

`_fetch_workers` in `src/superclaude/cli/sweep/ledger.py` (line 275) pages `worker-list` by `result.page.hasMore` and `result.page.nextCursor`, so it also reads only the first page of a concise reply. First add the test to `tests/run_ledger/test_build.py`, using its paged-reply helper (line 76) extended with a concise form (`{"workers": [...], "nextCursor": "<cursor>"}` and no `page`): page 1 with a `nextCursor`, page 2 without; assert that all rows of both pages reach the ledger build, and record the failure before the change in `./artifacts/t4-fails-without.md`. Then change `_fetch_workers` to treat a missing `page` object with a non-empty string `result.nextCursor` as "more pages", under the existing cursor pattern, repeated-cursor and page-cap rules; a reply with a `page` object keeps today's rules. `ledger.py` must not import anything new from `probes` (`tests/run_ledger/test_imports.py`).

Acceptance criteria:
- T4.AC1: The concise paging test fails before the change and passes after it; the failure is recorded in `./artifacts/t4-fails-without.md`.
- T4.AC2: The existing `page`-shaped tests of `tests/run_ledger/test_build.py` (including `test_page_cap_fails`), `tests/run_ledger/test_imports.py` and `tests/sweep/test_ledger_input.py` pass unchanged.
- T4.AC3: `uv run pytest tests/run_ledger tests/sweep/test_ledger_input.py -q` passes.

Global constraints:

- The sweep stays read-only and keeps the one binary `orca-ide`; no allowlist template is added (the show template is replaced, so `probes.ALLOWED_ORCA` keeps its 12 entries).
- The worker session cannot call Orca (the launch-level guard refuses it): every Orca fact comes from the captures in `.dev/issues/1599/live/` and the existing fixtures; nothing in a test calls a real Orca.
- Out of scope: `src/superclaude/cli/observe/` (the dashboard reader), `tests/paid/harness.py`, `parse_worker_show`, the progress rules of issue 1599, any retry of the show call without `--full`.
- Nothing under `.claude/` is touched.

Start sha: fd29f252075375a9c817605957d8858d861a3f69
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/ledger.py b/src/superclaude/cli/sweep/ledger.py
index 55ec9382e..09a358b4a 100644
--- a/src/superclaude/cli/sweep/ledger.py
+++ b/src/superclaude/cli/sweep/ledger.py
@@ -273,7 +273,8 @@ _CURSOR_PATTERN = r"[!-,.-~][ -~]{0,2047}"
 
 
 def _fetch_workers(runner: Runner, run_id: str) -> list:
-    """All worker rows of a Run, paging ``worker-list`` by ``result.page``."""
+    """All worker rows of a Run, paging ``worker-list`` by ``result.page`` (or, when a reply has
+    no ``page`` object, by ``result.nextCursor``)."""
     workers: list = []
     seen: set[str] = set()
     cursor: str | None = None
@@ -292,9 +293,16 @@ def _fetch_workers(runner: Runner, run_id: str) -> list:
         result = _call(runner, args)
         workers += _list_field(result, "workers", "worker-list")
         page = result.get("page")
-        if not (isinstance(page, dict) and page.get("hasMore") is True):
+        if page is None:
+            # the concise reply of Orca 1.4.295 has no ``page`` object: a non-empty
+            # ``result.nextCursor`` string means more pages (issue 1599)
+            cursor = result.get("nextCursor")
+            more = isinstance(cursor, str) and bool(cursor)
+        else:
+            more = isinstance(page, dict) and page.get("hasMore") is True
+            cursor = page.get("nextCursor") if more else None
+        if not more:
             return workers
-        cursor = page.get("nextCursor")
         if not isinstance(cursor, str) or cursor in seen:
             raise OrcaFailure(
                 f"orca-failure: worker-list for {run_id} repeated or lost its cursor"
diff --git a/tests/run_ledger/test_build.py b/tests/run_ledger/test_build.py
index 4a156497c..9a82a501d 100644
--- a/tests/run_ledger/test_build.py
+++ b/tests/run_ledger/test_build.py
@@ -102,6 +102,60 @@ def test_worker_list_pagination():
     assert data["runs"][0]["reasons"] == ["live_worktree"]
 
 
+class ConciseFakeOrca(FakeOrca):
+    """Orca 1.4.295 answers ``worker-list`` with ``{workers, nextCursor}`` and no ``page`` (issue 1599)."""
+
+    def __call__(self, args):
+        code, text = super().__call__(args)
+        if len(args) < 2 or args[1] != "worker-list":
+            return code, text
+        result = json.loads(text)["result"]
+        concise = {"workers": result["workers"]}
+        if "nextCursor" in result["page"]:
+            concise["nextCursor"] = result["page"]["nextCursor"]
+        return ok(concise)
+
+
+def test_worker_list_pagination_of_a_concise_reply():
+    # one listed worktree per page, so each page's row shows up in the build
+    trees = [dict(WT, id=f"repoA::/home/u/page{n}") for n in (1, 2, 3)]
+    ids = [tree["id"] for tree in trees]
+    fake = ConciseFakeOrca(
+        [run(1)], worktrees=trees, workers={rid(1): [[worker(i)] for i in ids]}
+    )
+    data = build_ledger(fake, None, fixed_now)
+    pages = [c for c in fake.calls if c[1] == "worker-list"]
+    assert len(pages) == 3
+    assert "--cursor" not in pages[0]
+    assert pages[1][-2:] == ["--cursor", "c1"]
+    assert pages[2][-2:] == ["--cursor", "c2"]
+    assert data["runs"][0]["live_worktree_ids"] == ids
+
+
+class LoopingConciseCursor(FakeOrca):
+    def __init__(self, runs, cursors):
+        super().__init__(runs)
+        self.cursors = iter(cursors)
+
+    def __call__(self, args):
+        if len(args) > 1 and args[1] == "worker-list":
+            self.calls.append(list(args))
+            return ok({"workers": [], "nextCursor": next(self.cursors)})
+        return super().__call__(args)
+
+
+def test_repeated_cursor_of_a_concise_reply_fails():
+    fake = LoopingConciseCursor([run(1)], ["same", "same"])
+    with pytest.raises(OrcaFailure, match="^orca-failure:.*repeated or lost"):
+        build_ledger(fake, None, fixed_now)
+
+
+def test_page_cap_of_a_concise_reply_fails():
+    fake = LoopingConciseCursor([run(1)], (f"c{i}" for i in range(1000)))
+    with pytest.raises(OrcaFailure, match="^orca-failure:.*more than 50 pages"):
+        build_ledger(fake, None, fixed_now)
+
+
 class LoopingCursor(FakeOrca):
     def __init__(self, runs, cursors):
         super().__init__(runs)
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md
new file mode 100644
index 000000000..e5d7e83ef
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md
@@ -0,0 +1,13 @@
+# Task 4: the concise paging tests before the change to `_fetch_workers`
+
+Run with `src/superclaude/cli/sweep/ledger.py::_fetch_workers` unchanged (it follows a next page only while `result.page.hasMore` is true).
+
+Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger/test_build.py -k concise -p no:cacheprovider -q`
+
+Result: `3 failed, 19 deselected`. The run was repeated with the final test text against `ledger.py` as it was at this task's start, with the same three failures.
+
+- `tests/run_ledger/test_build.py::test_worker_list_pagination_of_a_concise_reply` FAILS (`assert 1 == 3`): the fake answers `{workers, nextCursor}` with no `page` object and the ledger builder makes one `worker-list` call, so the rows of pages 2 and 3 never reach the build.
+- `tests/run_ledger/test_build.py::test_repeated_cursor_of_a_concise_reply_fails` FAILS (`DID NOT RAISE OrcaFailure`): the repeated cursor is never read.
+- `tests/run_ledger/test_build.py::test_page_cap_of_a_concise_reply_fails` FAILS (`DID NOT RAISE OrcaFailure`): the 50-page cap is never reached.
+
+The last two pin that the existing cursor, repeated-cursor and page-cap rules also apply to the concise form; they are not asked for by name in the plan acceptance criteria.
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-checks.log b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-checks.log
new file mode 100644
index 000000000..9ae45f0c1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-checks.log
@@ -0,0 +1,4 @@
+$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger/test_build.py -k concise -q
+================= 3 passed, 19 deselected, 1 warning in 0.70s ==================
+$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger tests/sweep/test_ledger_input.py -q
+======================== 125 passed, 1 warning in 2.57s ========================
Codegraph context: index_state: fresh; checked_at: 2026-12-23T03:12:36Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599.
Call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: `_fetch_workers` has one production caller, `build_ledger` (src/superclaude/cli/sweep/ledger.py, same file). Tests that call it directly: tests/sweep/test_ledger_input.py, tests/engine/test_allowlist_sweep.py, tests/engine/test_callsite_inventory.py (run by the parent: 36 passed for the two engine files and tests/run_ledger/test_imports.py).
Evidence logs: ./artifacts/t4-fails-without.md (the failing run before the change) and ./artifacts/t4-checks.log (the passing runs after it).
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-checks.log b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-checks.log
deleted file mode 100644
index 9ae45f0c1..000000000
--- a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-checks.log
+++ /dev/null
@@ -1,4 +0,0 @@
-$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger/test_build.py -k concise -q
-================= 3 passed, 19 deselected, 1 warning in 0.70s ==================
-$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger tests/sweep/test_ledger_input.py -q
-======================== 125 passed, 1 warning in 2.57s ========================
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md
deleted file mode 100644
index af4a1f48b..000000000
--- a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md
+++ /dev/null
@@ -1,13 +0,0 @@
-# Task 4: the concise paging tests before the change to `_fetch_workers`
-
-Run with `src/superclaude/cli/sweep/ledger.py::_fetch_workers` unchanged (it follows a next page only while `result.page.hasMore` is true).
-
-Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger/test_build.py -k concise -p no:cacheprovider -q`
-
-Result: `3 failed, 19 deselected`.
-
-- `tests/run_ledger/test_build.py::test_worker_list_pagination_of_a_concise_reply` FAILS (`assert 1 == 3`): the fake answers `{workers, nextCursor}` with no `page` object and the ledger builder makes one `worker-list` call, so the rows of pages 2 and 3 never reach the build and the `live_worktree` reason is not set.
-- `tests/run_ledger/test_build.py::test_repeated_cursor_of_a_concise_reply_fails` FAILS (`DID NOT RAISE OrcaFailure`): the repeated cursor is never read.
-- `tests/run_ledger/test_build.py::test_page_cap_of_a_concise_reply_fails` FAILS (`DID NOT RAISE OrcaFailure`): the 50-page cap is never reached.
-
-The last two pin that the existing cursor, repeated-cursor and page-cap rules also apply to the concise form; they are not asked for by name in the plan acceptance criteria.
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=tests/run_ledger/test_build.py:122 anchor="assert that all rows of both pages reach the ledger build" chk=n,n,n,y family=test-earlier-page-rows-not-asserted fix=in test_worker_list_pagination_of_a_concise_reply, list further live worktrees, give each earlier page a worker row on one, and assert that live_worktree_ids holds all of them covers="assert that all rows of both pages reach the ledger build" first=A1 origin=new: The new paging test only proves that the last page's row arrives; the rows on the earlier pages match no listed worktree, so nothing checks that they reached the build.
F2.1 sev=blocking trigger=B2 ac=T4.AC1 at=.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md:9 anchor=tests/run_ledger/test_build.py:124 chk=n,y,n,n family=stale-failure-record fix=re-run the concise tests against the unchanged `_fetch_workers` with the current test and rewrite line 9 from that run, dropping "and the `live_worktree` reason is not set" covers="the failure is recorded in `./artifacts/t4-fails-without.md`" first=A1 origin=late: The failure record still describes the paging test as it was before the repair; the current test puts page 1's worker on a listed worktree, so the old code would set the live_worktree reason.
Saved-probe re-check hit locations (may be empty):
.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md:9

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
