## What was tried

Pull request 886 (merged 2026-11-26) put the evidence behind today's default review panel `wonsol` on `integration`, under `.dev/eval-workspaces/tasklist-review-panel/`. The Codex review raised four findings. Two were fixed before the merge (the confirming analysis `20261117-confirm/analyze.py` now works without the uncommitted run folders, and `20261117-confirm/RESULTS.md` now labels its row "Known defects covered by blocking findings"). Two were left open on purpose and were rechecked on `origin/integration` on 2026-11-26:

1. `20261116-severity-test/analyze_s.py` (around lines 59 to 70): the blocking recall counts every ground-truth defect covered by a finding the reviewer marked blocking, including defects the answer key marks non-blocking, then divides by the number of blocking defects. Codex reports this inflates the committed figures: arm S shows 0.117 instead of 0.058 and arm Z0 shows 0.075 instead of 0.025. Example given: S's HO-2 run 1 score includes GT9, which the answer key marks non-blocking. This was reported by Codex and is not verified by the coordinator. Fixing it would change figures in archived results, so it needs the owner's decision.
2. `20261116-levers-report/run-joint.sh` rebuilds `REPORT.md` and `metrics.json` from score files that are not on `integration` or any other branch: the `scoring-stronger*`, `runs-stronger*` and `runs-stronger*-invalid` folders under `20261114-recipe-ledger/`. The joint report, which ranks `wonsol` first in the one fair same-plans test (0.432 against 0.188 for the control), therefore cannot be rebuilt from the repository.

Two more files that the reports cite are also in no branch: `20261116-stronger-panel/EXPERIMENT-REPORT.md` and `20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json`. Their original worktree was deleted, so they may be lost for good.

## Relevant files and links

- Pull request 886 and its review threads; the evidence summary `.dev/status-reports/20261126-wonsol-evidence.md` (local to the coordinator checkout).
- `.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/analyze_s.py`
- `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/run-joint.sh`, `joint_report.py`, `REPORT.md`, `READING.md`
- `.dev/eval-workspaces/tasklist-review-panel/20261117-confirm/RESULTS.md` (the confirming test, not confirmed: lead +0.099 and +0.109, lower bounds -0.004 and -0.006)
- Open decision D-11 in `.dev/research/open-decisions-20261115/OPEN-DECISIONS.md` (the owner kept `wonsol` on 2026-11-26).

## Done when

The blocking recall in `analyze_s.py` counts only ground-truth blocking defects, the severity-test summary says whether the corrected figures change its conclusion (the rule passed G1, G2 and G4 and failed G3, and was not adopted), and the owner has agreed to restate the archived figures. For the missing inputs, either the stronger-panel score and run folders and the two cited files are found and committed, or a plain note in `20261116-levers-report/` says they are lost, `run-joint.sh` says which inputs it needs, and `REPORT.md` is marked as not rebuildable.

## Pick-up note

Low priority; nothing blocks a decision, because the owner already kept `wonsol` as the default. Search the local disk and the old Claude session logs for the missing folders before declaring them lost. Do not rewrite archived figures without the owner's go. Run `uv run pytest` for any test that covers the analysis scripts after a change.
