376dd9b3b178e880c67d0145109fe092e0243ce3
Review one task for spec compliance.

Task brief:
## Task 3: Follow a concise worker-list reply to its next page in the sweep read

Depends on: Task 2

A concise `worker-list` reply has `result.{workers, nextCursor, scope, warnings}` and no `page` object (capture: `Showing 100 of 128 Dispatches, newest first; more are on later pages.`). `_all_worker_pages` in `src/superclaude/cli/sweep/probes.py` (line 1586) follows a next page only while `page.hasMore` is true, so a concise reply is read as one complete page and the source row says `read`. First add the test to `tests/sweep/test_probes_allowlist.py` and run it: the first page is the trimmed concise list of Task 1 with its captured `nextCursor`; the second page, answered for `worker-list --run RUN1 --json --limit 100 --cursor <that cursor>`, holds two further rows (copies of a captured row with new `dispatchId` and `taskId` values) and no `nextCursor`; assert that `collect` returns observations for all five Dispatches, that the source row `orca worker-list <run> page 2` is `read`, that no worker-list source row is `unscanned`, and that the input is not marked truncated. Record its failure in `./artifacts/t3-fails-without.md`. Then change `_all_worker_pages`: when the reply has no `page` object and `result.nextCursor` is a non-empty string, treat it as "more pages" with that cursor, and read each later page the same way, under the existing rules (cursor shape check, repeated cursor, page cap, budget). A reply that has a `page` object keeps today's rules unchanged. Add a test that a concise page 2 that repeats the first cursor ends in the existing `page cursor repeated` gap.

Acceptance criteria:
- T3.AC1: The new paging test fails before the change (only three rows are read) and passes after it; the failure is recorded in `./artifacts/t3-fails-without.md`.
- T3.AC2: The repeated-cursor test passes, and every existing paging test in `tests/sweep/test_probes_allowlist.py` (the `page`-shaped replies at lines 363 and 1589) passes unchanged.
- T3.AC3: `uv run pytest tests/sweep -q` passes.
- T3.AC4: The completion message repeats the open item that the 90 s time budget of the live re-run is not yet measured (R1:M-1).

Global constraints:

- The sweep stays read-only and keeps the one binary `orca-ide`; no allowlist template is added (the show template is replaced, so `probes.ALLOWED_ORCA` keeps its 12 entries).
- The worker session cannot call Orca (the launch-level guard refuses it): every Orca fact comes from the captures in `.dev/issues/1599/live/` and the existing fixtures; nothing in a test calls a real Orca.
- Out of scope: `src/superclaude/cli/observe/` (the dashboard reader), `tests/paid/harness.py`, `parse_worker_show`, the progress rules of issue 1599, any retry of the show call without `--full`.
- Nothing under `.claude/` is touched.

Start sha: 376dd9b3b178e880c67d0145109fe092e0243ce3
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 5001159f6..a347f64d4 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -1585,6 +1585,20 @@ def _distinct_workers(workers: list[dict]) -> int:
     )
 
 
+def _more_pages(data: object) -> tuple[bool, object | None]:
+    """(more pages follow, the cursor to follow) for one ``worker-list`` reply.
+
+    A reply with a ``page`` object says so in ``page.hasMore`` and ``page.nextCursor``. The
+    concise reply of Orca 1.4.295 has no ``page`` object: a non-empty ``result.nextCursor``
+    string then means more pages (issue 1599; it answered 100 of 128 Dispatches this way).
+    """
+    page = _get(data, "page")
+    if page is not None:
+        return _get(page, "hasMore") is True, _get(page, "nextCursor")
+    cursor = _get(data, "nextCursor")
+    return isinstance(cursor, str) and bool(cursor), cursor
+
+
 def _all_worker_pages(
     run: str,
     first: object,
@@ -1594,7 +1608,8 @@ def _all_worker_pages(
 ) -> list[dict]:
     """Every worker row of a Run: the first page plus each page its cursor leads to.
 
-    Pages are followed only while ``page.hasMore`` is true, at most ``WORKER_LIST_MAX_PAGES``
+    Pages are followed only while the reply says more follow (``page.hasMore``, or a
+    ``result.nextCursor`` when there is no ``page`` object), at most ``WORKER_LIST_MAX_PAGES``
     in all, each through the budgeted, allowlisted call. Anything that leaves a worker
     unread (a missing, repeated or refused cursor, a failed or budget-cut call, a page cap,
     an entry that is not an object, or a ``page.total`` above the rows read) adds one
@@ -1609,10 +1624,10 @@ def _all_worker_pages(
     seen: set[str] = set()
     number = 1
     gap: tuple[str, str] | None = None
-    while gap is None and _get(page, "hasMore") is True:
+    more, cursor = _more_pages(first)
+    while gap is None and more:
         number += 1
         name = f"orca worker-list {run} page {number}"
-        cursor = _get(page, "nextCursor")
         if number > WORKER_LIST_MAX_PAGES:
             gap = (name, f"more than {WORKER_LIST_MAX_PAGES} pages")
         elif not isinstance(cursor, str) or not cursor:
@@ -1647,6 +1662,7 @@ def _all_worker_pages(
             entries_read += entries
             sources.append(SourceCoverage(name, "read", None, None))
             page = _get(result.data, "page")
+            more, cursor = _more_pages(result.data)
     if gap is None:
         total = _get(page, "total")
         dropped = entries_read - len(workers)
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index e05d195bf..1e267ab6c 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -1807,6 +1807,79 @@ def test_an_unusable_page_size_falls_back_to_100(
     assert len(inp.orca_rows) == 2 and inp.truncated is False
 
 
+# --- Issue 1599: a concise worker-list reply has no ``page`` object -----------------------
+
+
+def _live_list_page() -> dict:
+    """The concise worker-list capture (3 rows, ``nextCursor``, no ``page``), every worktree moved
+    under this test's worker folder so each row stays in the project scope."""
+    result = _live("live-worker-list-concise.json")["result"]
+    for row in result["workers"]:
+        ident, path = row["workspace"].split("::", 1)
+        row["workspace"] = f"{ident}::{_FIXTURE_W[0] / Path(path).name}"
+    return result
+
+
+def _stock_concise_pages(orca, second_cursor: str | None) -> list[str]:
+    """Page 1 is the capture; page 2 holds two more rows and answers ``second_cursor``."""
+    first = _live_list_page()
+    cursor = first["nextCursor"]
+    extra = [
+        dict(first["workers"][-1], dispatchId=did(n), taskId=f"task_{n}")
+        for n in (1, 2)
+    ]
+    second = {"workers": extra, "scope": first["scope"], "warnings": []}
+    if second_cursor is not None:
+        second["nextCursor"] = second_cursor
+    ids = [w["dispatchId"] for w in (*first["workers"], *extra)]
+    orca.respond(wl(RUN1), first)
+    orca.respond(wl_page(RUN1, cursor), second)
+    orca.respond(tl_ready(RUN1), {"tasks": []})
+    orca.respond(tl_all(RUN1), {"tasks": []})
+    for dispatch in ids:
+        orca.respond(ws(dispatch), _show_result(dispatch, RUN1))
+    _stock_ps(orca)
+    return ids
+
+
+def test_a_concise_worker_list_reply_is_followed_to_its_next_page(
+    sweep_root, patch_orca, patch_git, clock
+):
+    # Orca 1.4.295 answered 100 of 128 Dispatches with ``result.nextCursor`` and no ``page``; the
+    # sweep read that as one complete page and lost the other 28 without a trace.
+    ids = _stock_concise_pages(patch_orca, None)
+    cursor = _live_list_page()["nextCursor"]
+
+    inp = _collect(sweep_root, clock)
+
+    assert {o.dispatch for o in inp.orca_rows} == set(ids)
+    assert _list_calls(patch_orca) == [wl(RUN1), wl_page(RUN1, cursor)]
+    page_two = next(
+        s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 2"
+    )
+    assert page_two.coverage == "read"
+    assert not [
+        s
+        for s in inp.sources
+        if s.name.startswith(f"orca worker-list {RUN1}") and s.unscanned
+    ]
+    assert inp.truncated is False
+
+
+def test_a_concise_worker_list_page_that_repeats_the_cursor_ends_in_a_gap(
+    sweep_root, patch_orca, patch_git, clock
+):
+    cursor = _live_list_page()["nextCursor"]
+    _stock_concise_pages(patch_orca, cursor)
+
+    inp = _collect(sweep_root, clock)
+
+    assert inp.truncated is True
+    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 3")
+    assert (gap.coverage, gap.unscanned) == ("unscanned", "page cursor repeated")
+    assert len(inp.orca_rows) == 5  # both pages read stay
+
+
 @pytest.mark.parametrize(
     "second, reason",
     [
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t3-fails-without.md b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t3-fails-without.md
new file mode 100644
index 000000000..c8366236b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t3-fails-without.md
@@ -0,0 +1,10 @@
+# Task 3: the concise paging tests before the change to `_all_worker_pages`
+
+Run with `src/superclaude/cli/sweep/probes.py::_all_worker_pages` unchanged (it follows a next page only while `page.hasMore` is true).
+
+Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep/test_probes_allowlist.py -k concise_worker_list -p no:cacheprovider -q`
+
+Result: `2 failed, 521 deselected`.
+
+- `tests/sweep/test_probes_allowlist.py::test_a_concise_worker_list_reply_is_followed_to_its_next_page` FAILS at the first assertion (`assert {o.dispatch for o in inp.orca_rows} == set(ids)`): only the three rows of the first page (`ctx_3709c9676cf2`, `ctx_a30f28c51a52`, `ctx_ba5b603a7377`) are read; `ctx_000000000001` and `ctx_000000000002` of page 2 are missing. The first page has `result.nextCursor` and no `page` object, so no second page is requested and no gap is recorded.
+- `tests/sweep/test_probes_allowlist.py::test_a_concise_worker_list_page_that_repeats_the_cursor_ends_in_a_gap` also FAILS before the change (`assert inp.truncated is True` gets False): nothing follows the cursor, so the repeated cursor is never seen. The plan asks only that this test passes after the change; it fails first as well.
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t3-checks.log b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t3-checks.log
new file mode 100644
index 000000000..4c33845c0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t3-checks.log
@@ -0,0 +1,4 @@
+$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep/test_probes_allowlist.py -k concise_worker_list -q
+================= 2 passed, 521 deselected, 1 warning in 1.97s =================
+$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep -q
+======================= 1642 passed, 1 warning in 19.32s =======================
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t3-open-items.md b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t3-open-items.md
new file mode 100644
index 000000000..cde59a642
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t3-open-items.md
@@ -0,0 +1,7 @@
+# Open items the completion message repeats (T3.AC4, R1:M-1)
+
+The completion message of this run (the final chat message, the `worker_done` message and the coordinator's closing report) repeats these open items. The message is written after the last task, so this file holds the wording it will carry, and `return-contract.yaml` of this package lists the same items under `unresolved`.
+
+1. The 90 s time budget of the live re-run is not yet measured. The sweep reads every page of a concise worker list now, so it makes more `worker-show` calls than the 103 of the failing live run, and a `--full` show was not timed. The coordinator's live re-run after the merge shows whether any source row says `time budget reached`.
+2. What an Orca without `--full` answers was not observed. A refused flag leaves the Orca rows "could not determine" with a reason on each `orca worker-show <id>` source row (Test B).
+3. Whether `worker-list --json --full` exists and returns nested rows with a `page` object was not observed. The plan does not depend on it.
Codegraph context: index_state: fresh; checked_at: 2026-12-23T03:12:36Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599.
Call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: `_all_worker_pages` has one caller, `_orca_reads` (src/superclaude/cli/sweep/probes.py, same file; it passes the first reply and reads the pages' source rows); `_more_pages` is new and called only from `_all_worker_pages`. The Run ledger's own paging (`_fetch_workers` in src/superclaude/cli/sweep/ledger.py) is a separate reader that Task 4 changes; it is not part of this task.
T3.AC4 names the completion message of the whole run, which is written after the last task; its wording and the open items it repeats are recorded in ./artifacts/t3-open-items.md and in the `unresolved` list of the package return-contract.yaml (.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/return-contract.yaml), and the final message will carry them.
Evidence logs: ./artifacts/t3-fails-without.md (the failing run before the change) and ./artifacts/t3-checks.log (the passing runs after it).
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
