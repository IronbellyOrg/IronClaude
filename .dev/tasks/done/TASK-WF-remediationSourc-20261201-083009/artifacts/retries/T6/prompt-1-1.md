563b33726ac93b14b822783c6745203def112796
Review one task for spec compliance.

Task brief: ## Task 6: Add the not-rebuildable note to READING.md

In `20261116-levers-report/READING.md`, add a short section titled "Rebuilding this report" saying in plain words: the published tables were produced by `joint_report.py` from score and run files; six stronger-panel input sets are not in the repository (named in `run-joint.sh`), so the 0.432 versus 0.188 comparison and the bootstrap results can be read as archived text but cannot be reproduced here; do not describe the report as rebuilt; the blocking-recall column of the severity rows was computed with the pre-correction numerator (see `20261116-severity-test/RECALL-CORRECTION.md`). Do not change any figure elsewhere in the file.

Acceptance criteria:
- T6.AC1: The new section exists once and contains no claim that the inputs are permanently lost or that the report was rebuilt.
- T6.AC2: No existing number in `READING.md` is altered.
Global constraints: ## Constraints

- All paths are under `.dev/eval-workspaces/tasklist-review-panel/` unless stated otherwise.
- Do not edit `20261116-severity-test/results/metrics.json`, `20261116-severity-test/results/report.md`, `20261116-severity-test/RESULTS.md`, `20261116-levers-report/REPORT.md` or `20261116-levers-report/metrics.json`: restating archived figures needs the owner's approval, which is not yet given.
- Do not change `src/superclaude/cli/review/data/review-default.json` or `review-panel.wonsol.json`.
- Change only the blocking-recall numerator. Found fraction, matched rows, wrong blockers, timing, bootstrap settings and the exclusion of documents with no blocking defects keep their present behaviour.
- Never write that the joint report was rebuilt, and never write that the missing inputs are permanently lost; the correct wording is that they are absent from the repository and loss is not established.
- Run Python through UV only (`uv run ...`).
Start sha: 563b33726ac93b14b822783c6745203def112796
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/READING.md b/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/READING.md
index 3b7cf759c..65cfaaa59 100644
--- a/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/READING.md
+++ b/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/READING.md
@@ -36,6 +36,10 @@ Reading: the winner depends on the weighting. The two arms with Sonnet in seat S
 - **The conditional combined arm (Sonnet panel + narrowed rule)** that the two sessions pre-agreed does not run: the Sonnet panel is not a lever and the rule failed G3. A different combination (wonsol with the narrowed rule) is a new idea that needs its own pre-registration and the owner's order.
 - **Decision-grade next step (my recommendation, for the owner):** run wonsol against a same-day ember control on at least two NEW plans (not the four used so far, which now carry three tests' worth of knowledge), with the same registered rule and the time cost stated, before any change to the panel's default models.
 
+## Rebuilding this report
+
+The published tables were produced by `joint_report.py` from score and run files. Six stronger-panel input sets are not in the repository (they are named in `run-joint.sh`), so the 0.432 versus 0.188 comparison and the bootstrap results can be read here as archived text but cannot be reproduced from the repository. Do not describe this report as rebuilt. Whether those inputs still exist elsewhere is not established. The blocking-recall column of the severity rows was computed with the pre-correction numerator (see `../20261116-severity-test/RECALL-CORRECTION.md`).
+
 ## Limits
 
 One ember-based family of panels, plans only, 36 known defects, two plans with no blocking defect, ground truth written by a model session, 5 runs per arm per plan, the four plans reused across tests, several arms run under different machine load, the Claude Code program updated twice during the day (a few runs lost to a missing binary and rerun once), originals of rerun runs never judged (so "as run" and "rerun substituted" scores coincide; the moved-aside runs are counted in the table).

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
