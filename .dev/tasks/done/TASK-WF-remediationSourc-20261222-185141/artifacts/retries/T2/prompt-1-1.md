6aaf86d27d3beba88a9b0d9ac022a53495679e3c
Review one task for spec compliance.

Task brief: T2 (Task 2: Add the adjacency and two-block tests). Package folder: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-185141/ (plan file TASK-WF-remediationSourc-20261222-185141.md, lines 36-45 hold Task 2; `./artifacts/` in the AC means that folder's artifacts/ subfolder).
Task text: In `tests/skills/test_issue_criteria.py`, next to the test from Task 1, add `test_append_removes_only_the_records_directly_after_the_replaced_block` and `test_append_removes_the_record_run_after_each_replaced_block`. The first writes a target holding an old block directly followed by the header line and one record line, then a fenced record line and an unrelated record line further down, appends a source without records, and asserts the old block is replaced, the header and the record directly after it are gone, and the fenced and unrelated lines remain. The second writes a target of the form `before`, block, header, record, `middle`, block, header, record, `after` (blocks and lines taken from `_block` and `ic._HANDED_HEADER`), appends a source without records, and asserts `replaced` is 2, one block remains where the first stood, and both header and record runs are gone while `before`, `middle` and `after` remain. Before Task 3 starts, while the script is still unfixed, run `uv run --extra dev mypy src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` and save the output to `./artifacts/t3-mypy-baseline.log` (R1:M-1).
Acceptance criteria:
T2.AC1: Both tests exist in `tests/skills/test_issue_criteria.py` and build their targets from `_block(tmp_path)`, `ic._HANDED_HEADER` and records of the exact shape `Handed off to <owner/repo>: REQ-899001 (split file /path)`.
T2.AC2: The test for the run directly after a replaced block shows the fenced and the unrelated record lines kept, and the test for two blocks shows both record runs removed with one block left.
T2.AC3: The existing tests `test_append_carries_handed_off_lines_after_the_block_and_replaces_them`, `test_a_target_with_two_blocks_ends_with_one_where_the_first_stood` and `test_a_block_inside_fenced_code_is_left_alone` are not edited.
Evidence available: the mypy baseline log is `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-185141/artifacts/t3-mypy-baseline.log` (1 error at issue_criteria.py:665, present before this change). Task order note: Task 3 (a later task) changes the script; Task 2 must not change it, so the adjacency test is expected to fail on the unfixed script until Task 3.
Global constraints: ## Constraints (plan lines 17-21)
- The only product file changed is `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`; the only test file changed is `tests/skills/test_issue_criteria.py`. The development copy under `.claude/` is refreshed by `make sync-dev` and is never staged or edited by hand.
- `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, the record format and the JSON summary printed by `append` (`status`, `items`, `replaced`, and `handed_off` when a record is carried) stay unchanged.
- The tests run the real script through the `run(...)` helper of `tests/skills/test_issue_criteria.py` and build criteria files with its `_block(tmp_path)` helper, which gives three items with ids `REQ-899001` to `REQ-899003`.
Start sha: 6aaf86d27d3beba88a9b0d9ac022a53495679e3c
Diff against the start snapshot: diff --git a/tests/skills/test_issue_criteria.py b/tests/skills/test_issue_criteria.py
index ef3548a2a..baaa31f64 100644
--- a/tests/skills/test_issue_criteria.py
+++ b/tests/skills/test_issue_criteria.py
@@ -417,6 +417,43 @@ def test_append_keeps_a_fenced_handed_off_example_and_an_unrelated_record(tmp_pa
     assert run("verify", "--document", target).returncode == 0
 
 
+def test_append_removes_only_the_records_directly_after_the_replaced_block(tmp_path):
+    crit = _block(tmp_path)  # a source with no handed-off records
+    block = crit.read_text(encoding="utf-8")
+    header = ic._HANDED_HEADER
+    adjacent = "Handed off to Acme/other-repo: REQ-899001 (split file /w/d/split.md)"
+    fenced = "Handed off to Acme/other-repo: REQ-899002 (split file /w/e/split.md)"
+    unrelated = "Handed off to Acme/x: REQ-899003 (split file /w/y.md)"
+    target = tmp_path / "design.md"
+    target.write_text(
+        f"before\n{block}{header}\n{adjacent}\nnote\n"
+        f"```text\n{header}\n{fenced}\n```\n{unrelated}\n",
+        encoding="utf-8",
+    )
+    result = run("append", "--criteria", crit, "--to", target)
+    summary = json.loads(result.stdout)
+    assert summary["replaced"] == 1 and "handed_off" not in summary
+    assert target.read_text(encoding="utf-8") == (
+        f"before\n{block}note\n```text\n{header}\n{fenced}\n```\n{unrelated}\n"
+    )
+
+
+def test_append_removes_the_record_run_after_each_replaced_block(tmp_path):
+    crit = _block(tmp_path)  # a source with no handed-off records
+    block = crit.read_text(encoding="utf-8")
+    header = ic._HANDED_HEADER
+    first = "Handed off to Acme/other-repo: REQ-899001 (split file /w/d/a.md)"
+    second = "Handed off to Acme/other-repo: REQ-899002 (split file /w/d/b.md)"
+    target = tmp_path / "design.md"
+    target.write_text(
+        f"before\n{block}{header}\n{first}\nmiddle\n{block}{header}\n{second}\nafter\n",
+        encoding="utf-8",
+    )
+    result = run("append", "--criteria", crit, "--to", target)
+    assert json.loads(result.stdout)["replaced"] == 2
+    assert target.read_text(encoding="utf-8") == f"before\n{block}middle\nafter\n"
+
+
 def test_append_refuses_a_criteria_file_with_a_wrong_items_hash(tmp_path):
     crit = _block(tmp_path)
     text = crit.read_text(encoding="utf-8")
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
