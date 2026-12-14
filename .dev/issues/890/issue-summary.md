# Summary: #890 [BUG] wonsol evidence (PR 886): severity-test blocking recall is overstated and the joint report cannot be rebuilt

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/890
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 8 hours
- spec-route: design — The issue states clear acceptance criteria for correcting recall, recording the unchanged conclusion, getting approval to restate figures, and recovering or documenting missing inputs.

## What the issue asks for

Correct the severity-test blocking recall so it counts only defects the answer key marks blocking; independently checked corrected values are S 0.058 and Z0 0.025, rather than 0.117 and 0.075. Obtain the owner's approval before restating archived figures, then say explicitly that this numerator-only correction does not change the severity rule's non-adoption: G1, G2 and G4 pass while G3 fails. Search for the missing stronger-panel scores, run metadata, narrative report and lens file; either preserve recovered inputs or, after the recovery search, document their loss and mark the joint report not rebuildable. The two defects remain current on the fetched integration tip and in the checkout, but the issue's description of D-11 as open is stale: it is closed, keeping provisional wonsol; that decision does not authorize rewriting archived figures.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/analyze_s.py` | Uses the full `gt_covered_blocking` length as a numerator against the answer key's blocking count. Retain per-document blocking-ID sets and count their intersection with covered IDs. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/results/scoring/`, `20261114-recipe-ledger/holdout-gt/` | Committed score and ground-truth inputs used to independently verify the corrected recall figures. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/results/metrics.json`, `results/report.md`, `RESULTS.md` | Archived figures and explanation affected by an owner-approved restatement. The correction alone leaves the gate outcome unchanged. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/joint_report.py` | Repeats the same recall error; also consumes the absent stronger-panel inputs. Include the equivalent numerator fix rather than fixing only the standalone severity script. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/run-joint.sh` | Requires six stronger-panel scoring/run/invalid-run source sets: baseline, sole2, wonder1, sonsol, wonsol and emsol2. Document those needs; do not claim the full archive can currently be rebuilt. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/REPORT.md`, `metrics.json`, `READING.md` | Retain the published 0.432 versus 0.188 comparison. The original scores are missing, so those figures were verified as archived text, not reproduced. Add the requested rebuild limitation if recovery fails. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py` | Existing synthetic lever/as-run tests to preserve and extend with mixed blocking/non-blocking coverage. No severity regression test was found in its workspace. |
| `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scoring-stronger*`, `runs-stronger*` | Absent from checkout, HEAD, `origin/integration` and history reachable from fetched refs. Small score and run metadata are needed, not necessarily full raw transcripts. Permanent loss is not established. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md` | Missing narrative cited by the joint and confirming reports; include in the bounded disk/session-log recovery search. |
| `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json` | Missing cited evaluation lens; do not reconstruct it by guessing or confuse it with production model configuration. |
| `.dev/eval-workspaces/tasklist-review-panel/20261117-confirm/analyze.py`, `RESULTS.md` | Confirming-analysis portability and descriptive-label fixes from PR #886 are already present. The result remains “Not confirmed,” with the recorded +0.099/+0.109 leads and -0.004/-0.006 lower bounds. |
| `.dev/research/open-decisions-20261115/OPEN-DECISIONS.md` | D-11 says CLOSED, KEEP WONSOL. Approval to restate archived figures: Not known yet. |
| `src/superclaude/cli/review/data/review-default.json`, `review-panel.wonsol.json` | Current default is still provisional wonsol. Production selection and model routing are outside this evidence-maintenance issue. |
| `.dev/status-reports/20261126-wonsol-evidence.md` | Local untracked historical summary; its “Open, not merged” PR status is stale. GitHub confirms PR #886 merged. |
| PR #886; release PR #911 | #886 supplies the baseline and leaves these two findings open. #911 carries the evidence into master, not a fix on integration. No later integration evidence-tree change was found. |

## Analysis

- [Standard codebase analysis: tasklist-review-panel](analysis/analyze-tasklist-review-panel.md) — current calculations, independently verified figures, missing-input inventory, smallest complete fix and regression plan.
- [Accuracy check](accuracy-check.md) — claim-by-claim evidence and merged-PR relevance, checked against `origin/integration` at `6cc2e8291258e25d6fce531a72137ee8a7b0002e` and the checkout.

The 8-hour estimate covers two small metric fixes and synthetic regressions (2 hours), comparisons/narrative updates (2), a bounded recovery search and recovery-or-documentation outcome (3), and validation (1). This is one evaluation-evidence subsystem, so it fits the Medium rubric; waiting for owner approval is excluded. Broader disk/session-log recovery, an archived-output rewrite and pytest execution were not performed in this check. Codegraph MCP and Augment/Auggie were unavailable; the analysis used Glob, Grep and Read, supported by a guarded CLI status check, fetched Git history and a read-only UV recalculation. No source, archived figures, GitHub or ClickUp state was changed.
