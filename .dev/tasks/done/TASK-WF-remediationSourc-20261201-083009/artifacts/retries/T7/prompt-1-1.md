423162323f86e0f8af023e8b6f7c5fa8ecafa3d7
Review one task for spec compliance.

Task brief: ## Task 7: Write the proposed restatement for owner approval

Create `20261116-severity-test/RECALL-CORRECTION.md` stating: the defect (numerator counted every covered ID that the panel graded blocking, not only IDs the answer key marks blocking; `analyze_s.py` and `joint_report.py`); the old and corrected values (S 0.117 to 0.058, Z0 0.075 to 0.025, from 10 runs per arm on the two documents with blocking defects, HO-2 and HO-3); that G1, G2 and G4 pass, G3 fails and the severity rule stays not adopted; that the archived outputs still show the old values and will be restated only after the owner approves; and that approval is not known yet. Do not touch the archived outputs.

Acceptance criteria:
- T7.AC1: The file names all four numbers, the unchanged gate outcome and the pending approval.
- T7.AC2: `git diff` shows no change to `results/metrics.json`, `results/report.md`, `RESULTS.md`, levers `REPORT.md` or levers `metrics.json`.
Global constraints: ## Constraints

- All paths are under `.dev/eval-workspaces/tasklist-review-panel/` unless stated otherwise.
- Do not edit `20261116-severity-test/results/metrics.json`, `20261116-severity-test/results/report.md`, `20261116-severity-test/RESULTS.md`, `20261116-levers-report/REPORT.md` or `20261116-levers-report/metrics.json`: restating archived figures needs the owner's approval, which is not yet given.
- Do not change `src/superclaude/cli/review/data/review-default.json` or `review-panel.wonsol.json`.
- Change only the blocking-recall numerator. Found fraction, matched rows, wrong blockers, timing, bootstrap settings and the exclusion of documents with no blocking defects keep their present behaviour.
- Never write that the joint report was rebuilt, and never write that the missing inputs are permanently lost; the correct wording is that they are absent from the repository and loss is not established.
- Run Python through UV only (`uv run ...`).
Start sha: 423162323f86e0f8af023e8b6f7c5fa8ecafa3d7
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/RECALL-CORRECTION.md b/.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/RECALL-CORRECTION.md
new file mode 100644
index 000000000..580740e66
--- /dev/null
+++ b/.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/RECALL-CORRECTION.md
@@ -0,0 +1,24 @@
+# Blocking-recall correction (issue 890): proposed restatement, waiting for owner approval
+
+## The defect
+
+The blocking-recall numerator counted every covered ID that the panel graded as blocking (`len(gt_covered_blocking)`), not only the IDs that the answer key marks blocking (`blocking_in_implement`). The denominator already counted only answer-key blocking items, so the ratio was too high. Two scripts had it: `20261116-severity-test/analyze_s.py` and `20261116-levers-report/joint_report.py`. Both now intersect the covered IDs with the document's answer-key blocking IDs (a non-blocking, unknown or repeated ID adds nothing).
+
+## Old and corrected values
+
+Taken from 10 runs per arm on the two documents that have blocking defects (HO-2 and HO-3):
+
+| Arm | Blocking fraction, archived (old) | Blocking fraction, corrected |
+|---|---|---|
+| S (narrowed severity rule) | 0.117 | 0.058 |
+| Z0 (interleaved control) | 0.075 | 0.025 |
+
+The corrected values come from running the fixed `analyze_s.py` on the committed data (`results/scoring`, `results/runs`, `../20261114-recipe-ledger/holdout-gt`) into a temporary folder. Found fraction, wrong blockers, matched rows, timing and the bootstrap interval are unchanged.
+
+## Gate outcome is unchanged
+
+G1, G2 and G4 pass and G3 (found fraction) fails, as in the archived `results/metrics.json`. The decision stays `DO NOT ADOPT: failed G3 found fraction`: the severity rule stays not adopted.
+
+## Status of the archived outputs
+
+The archived outputs still show the old values: `results/metrics.json`, `results/report.md`, `RESULTS.md`, and in `../20261116-levers-report/` the files `REPORT.md` and `metrics.json`. They will be restated only after the owner approves. Approval is not known yet, so none of them was edited.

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
