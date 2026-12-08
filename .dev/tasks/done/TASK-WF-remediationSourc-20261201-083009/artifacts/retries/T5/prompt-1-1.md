a8e74684e600ee2e2ad5a60efed79f2c7009750e
Review one task for spec compliance.

Task brief: ## Task 5: List the six required source sets in run-joint.sh

In `20261116-levers-report/run-joint.sh`, add a comment block under the shebang line stating that the script needs, under `../20261114-recipe-ledger/`, these folders that are not in the repository: `scoring-stronger`, `scoring-stronger-sole2`, `scoring-stronger-wonder1`, `scoring-stronger-sonsol`, `scoring-stronger-wonsol`, `scoring-stronger-emsol2`, the matching `runs-stronger*` and `runs-stronger*-invalid` folders (each scoring folder holds `labels.tsv` and `<label>/score.json`; each run folder holds `<run>/run.json` and `timing.json`), plus the narrative `20261116-stronger-panel/EXPERIMENT-REPORT.md` and `20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json` that the reports cite. State that the full report cannot be rebuilt from the repository until those are restored, and that their permanent loss is not established. Do not change any command line in the script.

Acceptance criteria:
- T5.AC1: Every `--source` line of the script is matched by a named folder in the comment (6 stronger sets, each with scoring, runs and invalid-runs).
- T5.AC2: `bash -n 20261116-levers-report/run-joint.sh` reports no syntax error.
- T5.AC3: The executable lines of the script are byte-identical to before.
Global constraints: ## Constraints

- All paths are under `.dev/eval-workspaces/tasklist-review-panel/` unless stated otherwise.
- Do not edit `20261116-severity-test/results/metrics.json`, `20261116-severity-test/results/report.md`, `20261116-severity-test/RESULTS.md`, `20261116-levers-report/REPORT.md` or `20261116-levers-report/metrics.json`: restating archived figures needs the owner's approval, which is not yet given.
- Do not change `src/superclaude/cli/review/data/review-default.json` or `review-panel.wonsol.json`.
- Change only the blocking-recall numerator. Found fraction, matched rows, wrong blockers, timing, bootstrap settings and the exclusion of documents with no blocking defects keep their present behaviour.
- Never write that the joint report was rebuilt, and never write that the missing inputs are permanently lost; the correct wording is that they are absent from the repository and loss is not established.
- Run Python through UV only (`uv run ...`).
Start sha: a8e74684e600ee2e2ad5a60efed79f2c7009750e
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/run-joint.sh b/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/run-joint.sh
index 751b35949..5b907991d 100644
--- a/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/run-joint.sh
+++ b/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/run-joint.sh
@@ -1,4 +1,14 @@
 #!/usr/bin/env bash
+# MISSING INPUTS (issue 890). Under ../20261114-recipe-ledger/ this script needs these folders, which are not in the repository:
+#   scoring-stronger, scoring-stronger-sole2, scoring-stronger-wonder1, scoring-stronger-sonsol, scoring-stronger-wonsol, scoring-stronger-emsol2
+#   runs-stronger, runs-stronger-sole2, runs-stronger-wonder1, runs-stronger-sonsol, runs-stronger-wonsol, runs-stronger-emsol2
+#   runs-stronger-invalid, runs-stronger-sole2-invalid, runs-stronger-wonder1-invalid, runs-stronger-sonsol-invalid,
+#   runs-stronger-wonsol-invalid, runs-stronger-emsol2-invalid
+# Each scoring-stronger* folder holds labels.tsv and <label>/score.json; each runs-stronger* folder holds <run>/run.json and timing.json.
+# The reports also cite two narrative files that are not in the repository either:
+#   ../20261116-stronger-panel/EXPERIMENT-REPORT.md
+#   ../20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json
+# Until those are restored, the full report cannot be rebuilt from the repository. Their permanent loss is not established.
 # Rebuilds REPORT.md and metrics.json from the score files of all tests (no hand-typed number). Run from this folder.
 set -u -o pipefail
 cd "$(dirname "${BASH_SOURCE[0]}")" || exit 2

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
