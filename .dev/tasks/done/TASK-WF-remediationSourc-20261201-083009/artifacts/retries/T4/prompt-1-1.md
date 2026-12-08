7c0f088ad27ed6df5e7d7fb833c8d1f2b19eee82
Review one task for spec compliance.

Task brief: ## Task 4: Add a regression test for analyze_s.py

Depends on: Task 3

Create `20261116-severity-test/tests/test_analyze_s.py`. Following the style of `20261116-levers-report/tests/test_joint_report.py` (a `make()` fixture builder, `subprocess.run([sys.executable, "-I", ...])`, invented data only), build a temporary answer key, `scoring/labels.tsv` with `first` rows, `score.json` files and `runs/` folders for arms `z0` and `s` (run names like `sev1-z0-D1-r1`, `sev1-s-D1-r1`) over one document with blocking defects and one without. Assert that `blocking_fraction` in the written `metrics.json` counts only blocking IDs (mixed, unknown and repeated IDs), that the no-blocking document is excluded from that mean, and that `found_fraction`, `wrong_per_run`, `matched_total` and the gate results do not depend on the change.

Acceptance criteria:
- T4.AC1: `uv run pytest .dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/tests/test_analyze_s.py` passes.
- T4.AC2: The test fails when Task 3's change is reverted.
- T4.AC3: The test writes only under pytest's temporary directory.
Global constraints: ## Constraints

- All paths are under `.dev/eval-workspaces/tasklist-review-panel/` unless stated otherwise.
- Do not edit `20261116-severity-test/results/metrics.json`, `20261116-severity-test/results/report.md`, `20261116-severity-test/RESULTS.md`, `20261116-levers-report/REPORT.md` or `20261116-levers-report/metrics.json`: restating archived figures needs the owner's approval, which is not yet given.
- Do not change `src/superclaude/cli/review/data/review-default.json` or `review-panel.wonsol.json`.
- Change only the blocking-recall numerator. Found fraction, matched rows, wrong blockers, timing, bootstrap settings and the exclusion of documents with no blocking defects keep their present behaviour.
- Never write that the joint report was rebuilt, and never write that the missing inputs are permanently lost; the correct wording is that they are absent from the repository and loss is not established.
- Run Python through UV only (`uv run ...`).
Start sha: 7c0f088ad27ed6df5e7d7fb833c8d1f2b19eee82
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/tests/test_analyze_s.py b/.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/tests/test_analyze_s.py
new file mode 100644
index 000000000..cbbbcb2c5
--- /dev/null
+++ b/.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/tests/test_analyze_s.py
@@ -0,0 +1,66 @@
+"""analyze_s.py on invented data: blocking recall counts only answer-key blocking IDs. No real ground truth is read."""
+import json
+import subprocess
+import sys
+from pathlib import Path
+
+HERE = Path(__file__).resolve().parents[1]
+# D1: GT1-GT3 blocking of 10 items; D2: 10 items, none blocking
+BLOCKING = {"D1": 3, "D2": 0}
+# covered "blocking" IDs per arm and document: D1 mixes a blocking ID, a non-blocking ID, an unknown ID and a repeat
+COVERED = {("z0", "D1"): ["GT1", "GT4", "GT99", "GT1"], ("s", "D1"): ["GT1", "GT2", "GT2", "GT5"],
+           ("z0", "D2"): ["GT1"], ("s", "D2"): ["GT1", "GT2"]}
+FOUND = {"z0": ["GT1", "GT4"], "s": ["GT1", "GT2", "GT4"]}
+WRONG = {"z0": 2, "s": 1}
+MATCHED = {"z0": 0, "s": 1}
+
+
+def make(tmp):
+    gt, sc, runs = tmp / "gt", tmp / "scoring", tmp / "runs"
+    for d, nblk in BLOCKING.items():
+        (gt / d).mkdir(parents=True)
+        items = [{"id": f"GT{i+1}", "blocking_in_implement": i < nblk} for i in range(10)]
+        (gt / d / "ground-truth.json").write_text(json.dumps({"items": items}))
+    sc.mkdir()
+    runs.mkdir()
+    labels, k = [], 0
+    for arm in ("z0", "s"):
+        for d in BLOCKING:
+            for r in (1, 2):
+                k += 1
+                label, run = f"j{k:03d}", f"sev1-{arm}-{d}-r{r}"
+                labels.append(f"{label}\t{run}\t{d}\tfirst")
+                (sc / label).mkdir()
+                (sc / label / "score.json").write_text(json.dumps({
+                    "gt_covered_any": FOUND[arm], "gt_covered_blocking": COVERED[(arm, d)], "ledger_rows_blocking": 1,
+                    "blocking_rows_gt_matched": MATCHED[arm], "wrong_blockers": WRONG[arm], "ledger_rows_total": 3}))
+                (runs / run).mkdir()
+                (runs / run / "timing.json").write_text(json.dumps({"panel_elapsed_s": 100.0}))
+    (sc / "labels.tsv").write_text("\n".join(labels) + "\n")
+    return gt, sc, runs
+
+
+def run(tmp):
+    gt, sc, runs = make(tmp)
+    out = tmp / "out"
+    args = [sys.executable, "-I", str(HERE / "analyze_s.py"), "--scoring", str(sc), "--runs", str(runs), "--gt", str(gt), "--out", str(out)]
+    r = subprocess.run(args, capture_output=True, text=True)
+    assert r.returncode == 0, r.stderr
+    return json.loads((out / "metrics.json").read_text())
+
+
+def test_blocking_fraction_counts_only_answer_key_blocking_ids(tmp_path):
+    arms = run(tmp_path)["arms"]
+    # D1 only (D2 has no blocking defects and stays out of the mean): Z0 covers GT1 -> 1/3, S covers GT1 and GT2 -> 2/3
+    assert arms["Z0"]["blocking_fraction"] == 1 / 3  # the old numerator gave 4/3
+    assert arms["S"]["blocking_fraction"] == 2 / 3
+
+
+def test_other_metrics_and_gates_do_not_depend_on_the_numerator(tmp_path):
+    m = run(tmp_path)
+    z, s = m["arms"]["Z0"], m["arms"]["S"]
+    assert (z["found_fraction"], s["found_fraction"]) == (0.2, 0.3)
+    assert (z["wrong_per_run"], s["wrong_per_run"]) == (2, 1)
+    assert (z["matched_total"], s["matched_total"]) == (0, 4)
+    assert all(g["pass"] for g in m["gates"].values()) and len(m["gates"]) == 4
+    assert m["decision"] == "ADOPT-CANDIDATE: all gates pass"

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
