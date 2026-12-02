923b17425017840e0e4ef82b6e01df79988d2012
Review one task for spec compliance.

Task brief: ## Task 2: Add a mixed blocking and non-blocking test for joint_report.py

Depends on: Task 1

In `20261116-levers-report/tests/test_joint_report.py`, add a test that builds a small answer key where some IDs are blocking and some are not (the existing `make()` marks GT1 to GT3 blocking, GT4 to GT10 not), writes score files whose `gt_covered_blocking` mixes blocking IDs, a non-blocking ID, an unknown ID and a repeated ID, runs `joint_report.py` through the existing `run()` helper, and asserts `blocking_found_fraction` in `m["views"]["as_run"]` equals the hand-computed intersection value. Include a second document with no blocking defects and assert it does not change the value. Keep the three existing tests as they are.

Acceptance criteria:
- T2.AC1: `uv run pytest .dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py` passes with four tests.
- T2.AC2: The new test fails when Task 1's change is reverted (the old numerator gives a larger value).
Global constraints: ## Constraints

- All paths are under `.dev/eval-workspaces/tasklist-review-panel/` unless stated otherwise.
- Do not edit `20261116-severity-test/results/metrics.json`, `20261116-severity-test/results/report.md`, `20261116-severity-test/RESULTS.md`, `20261116-levers-report/REPORT.md` or `20261116-levers-report/metrics.json`: restating archived figures needs the owner's approval, which is not yet given.
- Do not change `src/superclaude/cli/review/data/review-default.json` or `review-panel.wonsol.json`.
- Change only the blocking-recall numerator. Found fraction, matched rows, wrong blockers, timing, bootstrap settings and the exclusion of documents with no blocking defects keep their present behaviour.
- Never write that the joint report was rebuilt, and never write that the missing inputs are permanently lost; the correct wording is that they are absent from the repository and loss is not established.
- Run Python through UV only (`uv run ...`).
Start sha: 923b17425017840e0e4ef82b6e01df79988d2012
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py b/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py
index f0364424d..c1b769bc8 100644
--- a/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py
+++ b/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py
@@ -76,3 +76,34 @@ def test_as_run_drops_a_cell_whose_moved_aside_original_was_never_judged(tmp_pat
     m, _ = run(tmp_path, gt, sc, runs, inv)
     a_run, a_sub = m["views"]["as_run"]["stronger/A"], m["views"]["rerun_substituted"]["stronger/A"]
     assert a_sub["runs"] == 10 and a_run["runs"] == 9  # the rerun is not reused as an as-run score
+
+
+def test_blocking_recall_counts_only_answer_key_blocking_ids(tmp_path):
+    gt, sc, runs = tmp_path / "gt", tmp_path / "sc", tmp_path / "runs"
+    # D1 has blocking GT1-GT3 of 10 items; D2 has 10 items and none blocking
+    for d, nblk in (("D1", 3), ("D2", 0)):
+        (gt / d).mkdir(parents=True)
+        items = [{"id": f"GT{i+1}", "blocking_in_implement": i < nblk} for i in range(10)]
+        (gt / d / "ground-truth.json").write_text(json.dumps({"items": items}))
+    sc.mkdir()
+    runs.mkdir()
+    # D1 covers GT1 (blocking), GT4 (not blocking), GT99 (unknown) and GT1 again: only GT1 counts, so 1/3.
+    # D2 lists covered "blocking" IDs, but the answer key has no blocking defects there, so it stays out of the mean.
+    covered = {"D1": ["GT1", "GT4", "GT99", "GT1"], "D2": ["GT1", "GT2"]}
+    labels, k = [], 0
+    for d in ("D1", "D2"):
+        for r in (1, 2):
+            k += 1
+            label, run_name = f"j{k:03d}", f"stagesp-z0-{d}-r{r}"
+            labels.append(f"{label}\t{run_name}\t{d}\tfirst")
+            (sc / label).mkdir()
+            (sc / label / "score.json").write_text(json.dumps({"gt_covered_any": ["GT1", "GT4"], "gt_covered_blocking": covered[d],
+                                                               "ledger_rows_blocking": 1, "blocking_rows_gt_matched": 0, "wrong_blockers": 1, "ledger_rows_total": 3}))
+            (runs / run_name).mkdir()
+            (runs / run_name / "run.json").write_text(json.dumps({"reviewers": {"r": {"killed": False, "status": "ok"}}}))
+            (runs / run_name / "timing.json").write_text(json.dumps({"panel_elapsed_s": 100.0}))
+    (sc / "labels.tsv").write_text("\n".join(labels) + "\n")
+    m, _ = run(tmp_path, gt, sc, runs)
+    v = m["views"]["as_run"]["stronger/B"]
+    assert v["blocking_found_fraction"] == 1 / 3  # the old numerator gave 4/3
+    assert v["found_fraction"] == (2 / 10)  # unchanged: GT1 and GT4 of 10 on both documents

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
