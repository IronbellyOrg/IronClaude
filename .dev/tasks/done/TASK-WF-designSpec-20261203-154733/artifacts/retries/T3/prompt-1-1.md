1ca9c0c377fd65b926abcd41d8c072c393c0b9c6
Review one task for spec compliance.

Task brief: ## Task 3: Add the recommendation text to the per-row detail of the sweep JSON

Gate: the recorded answers of Q1 and Q6 must be readable in `./artifacts/owner-answers.md`; if the record says anything else, stop and report.

In `src/superclaude/cli/sweep/report.py`, add one string `recommendation` to the per-row `detail` object written by `_row_detail`, equal to `NEXT_INSPECTION.get(rule, _NEXT_DEFAULT)` for the row's classification rule (the table and the default sit near line 105; read them), passed through `sanitize`, with the source tag `derived` added to the row's `source` object. It is additive: `schema_version` stays 1 and no existing key changes. Two existing exact-key tests pin the `detail` shape and are migrated here: the complete-detail test `test_detail_of_a_row_with_a_worktree_is_complete` in `tests/sweep/test_report.py` (near lines 1864 to 1893, which compares the whole `detail` including the six-tag `source` dict; the guard `dimension_guard_violations` near lines 1668 to 1687 checks only the row keys and `dimensions` and needs no change) and the `report.py` module docstring (near lines 23 to 26, which lists the `detail` keys and tags) is updated and the golden `_ROW["detail"]` in `tests/sweep/test_cli_contract.py` (`_misfits` checks an exact key set per object). A row with no worktree still gets its `recommendation` (it does not depend on a worktree). A third existing assertion pins the source tags: `test_a_row_without_a_worktree_has_null_path_branch_origin_and_issue` in `tests/sweep/test_report.py` asserts `set(detail["source"])` equals the six existing tags (near lines 1910 to 1917); it is migrated to the six tags plus `recommendation`, and the search of `tests/` for exact key-set assertions on a sweep row, `detail` or `source` is repeated before the change and its result listed in the task result. The Sessions table of the report leaves out idle-class rows (`_sessions` filters on `_IDLE`), so those rows print no "Next inspection" cell; the report is not changed for this.

Acceptance criteria:
- T3.AC1: A test in `tests/sweep/test_report.py` shows each rule name of `NEXT_INSPECTION` and an unknown rule name (the default) give the matching `detail.recommendation`, and that for every row the Sessions table prints (all classes but idle) the text equals the "Next inspection" cell printed for that row; idle rows are checked against the table only, as the existing rule-coverage test does.
- T3.AC2: The three migrated tests pass with the new key: the golden `_ROW["detail"]` in `tests/sweep/test_cli_contract.py` lists `recommendation` as a string, the guard in `tests/sweep/test_report.py` allows it only inside `detail`, and the no-worktree test's source-tag set holds the six tags plus `recommendation`.
- T3.AC3: A row without a worktree has a `recommendation`, null path, branch, origin and issue link, and its dimensions, summary and the six source tags as before.
- T3.AC4: `schema_version` is still 1, every key written before this task is still present with the same type, and `uv run pytest tests/sweep tests/asks -q` passes.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: 1ca9c0c377fd65b926abcd41d8c072c393c0b9c6
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 98f5f3d25..8119ac194 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -22,8 +22,9 @@ is unknown), so a lapsed monitor shows on the dashboard as well as in the report
 
 JSON v1 key ``rows[].detail`` (issue 706, additive): ``worktree_path``, ``branch``, ``origin_repo``,
 ``links`` (``issue`` read from the branch name, ``pull_request`` always null), ``dimensions``
-(``lifecycle``, ``health``, ``result``, ``freshness``), ``summary`` and ``source``; each
-``worktrees[]`` entry also gains ``branch`` and ``origin_repo``.
+(``lifecycle``, ``health``, ``result``, ``freshness``), ``summary``, ``recommendation`` (the
+report's own "Next inspection" sentence for the row's rule, tagged ``derived``) and
+``source``; each ``worktrees[]`` entry also gains ``branch`` and ``origin_repo``.
 """
 
 from __future__ import annotations
@@ -836,6 +837,7 @@ _DETAIL_SOURCE = {
     "links": "derived",
     "dimensions": "sweep",
     "summary": "derived",
+    "recommendation": "derived",
 }
 
 
@@ -878,6 +880,10 @@ def _row_detail(
         "summary": sanitize(
             f"{r.classification.class_name}: {r.classification.evidence}"
         ),
+        # the Sessions table's "Next inspection" text; it never depends on a worktree
+        "recommendation": sanitize(
+            NEXT_INSPECTION.get(r.classification.rule, _NEXT_DEFAULT)
+        ),
         "source": dict(_DETAIL_SOURCE),
     }
 
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index fb4edbc9f..a42803bd8 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -977,6 +977,8 @@ _ROW = {
             "freshness": str,
         },
         "summary": (str, type(None)),
+        # Issue 706, stage 2, additive: the report's own "Next inspection" sentence.
+        "recommendation": str,
         "source": {
             "worktree_path": str,
             "branch": str,
@@ -984,6 +986,7 @@ _ROW = {
             "links": str,
             "dimensions": str,
             "summary": str,
+            "recommendation": str,
         },
     },
 }
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index 01fe8edc5..a174f4d0c 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -1416,6 +1416,31 @@ def test_every_sessions_row_has_a_next_inspection_cell_from_the_map(ctx):
     assert all(v.strip() and BANNED_WORD.search(v) is None for v in cells.values())
 
 
+def test_json_recommendation_is_the_next_inspection_text_of_the_rule(ctx):
+    rows = [
+        crow(f"orca:{name}", cls, name, kind=kind)
+        for name, (cls, kind) in RULE_CLASS.items()
+    ]
+    rows.append(crow("orca:ZZ", UNKNOWN, "no_such_rule"))  # a rule with no map entry
+    result = result_of(ctx, rows)
+    cells = {
+        r["ID"]: r["Next inspection"]
+        for r in sessions_table(report.render(result, ctx))
+    }
+    detail = {
+        r["row_id"]: r["detail"] for r in report.to_json(result, ctx, "/r.md")["rows"]
+    }
+    for name in RULE_CLASS:
+        assert detail[f"orca:{name}"]["recommendation"] == report.NEXT_INSPECTION[name]
+        if name != "idle":  # idle rows print no Sessions row; checked against the table
+            assert detail[f"orca:{name}"]["recommendation"] == cells[f"orca:{name}"]
+    # an unknown rule gets the default, and the table prints the same text
+    assert detail["orca:ZZ"]["recommendation"] == report._NEXT_DEFAULT
+    assert cells["orca:ZZ"] == detail["orca:ZZ"]["recommendation"]
+    assert all(d["source"]["recommendation"] == "derived" for d in detail.values())
+    assert report.to_json(result, ctx, "/r.md")["schema_version"] == 1
+
+
 def test_next_inspection_waiting_signal_and_fallback_fit_every_outcome():
     # FIN-F3: one rule name matches rows with different evidence, so the map entry names
     # what the row's own Evidence cell names and never a list that can be empty.
@@ -1882,6 +1907,7 @@ def test_detail_of_a_row_with_a_worktree_is_complete(ctx):
             "freshness": "unknown",
         },
         "summary": "working: liveness_verdict live",
+        "recommendation": report.NEXT_INSPECTION["working"],
         "source": {
             "worktree_path": "orca",
             "branch": "git",
@@ -1889,6 +1915,7 @@ def test_detail_of_a_row_with_a_worktree_is_complete(ctx):
             "links": "derived",
             "dimensions": "sweep",
             "summary": "derived",
+            "recommendation": "derived",
         },
     }
 
@@ -1907,6 +1934,8 @@ def test_a_row_without_a_worktree_has_null_path_branch_origin_and_issue(ctx):
         "freshness": "unknown",
     }
     assert detail["summary"] == "working: liveness_verdict live"
+    # the recommendation does not depend on a worktree
+    assert detail["recommendation"] == report.NEXT_INSPECTION["working"]
     assert set(detail["source"]) == {
         "worktree_path",
         "branch",
@@ -1914,6 +1943,7 @@ def test_a_row_without_a_worktree_has_null_path_branch_origin_and_issue(ctx):
         "links",
         "dimensions",
         "summary",
+        "recommendation",
     }
     assert json_keys(payload).isdisjoint(
         {"phase", "approval", "admission", "evidence_packet", "tests_review"}

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents of `_row_detail` and `_DETAIL_SOURCE`: `to_json` in the same file (unchanged); readers of the sweep JSON `detail` are in the package's artifacts/sweep-json-readers.md of the first package (stage 1) and the observer reader `src/superclaude/cli/observe/sweepfile.py` (Task 4 adds its field; unknown keys are ignored there). The search of tests/ for exact key sets is ./artifacts/task3-key-pin-search.md of the package (not a retry folder).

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
