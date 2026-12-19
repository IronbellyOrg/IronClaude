# Research report: tasklist review panel experiment inventory (issue 1000, RP-3)

Depth: standard. Internal only (repository read, no web). Read at `origin/integration` tip `57f45782db7bc38852c0313b6ed002a49fb8ec09` (this worktree's HEAD equals it). Cutoff commit `6c0984326cbb8fb06c4a36065de58b171d3f8175` (2026-11-14T04:38:11Z, "untrack 96 raw claude transcripts"): a date marker, not an experiment. Nothing was run; this is a reading of existing result files. Paths below are relative to `.dev/eval-workspaces/tasklist-review-panel/` (written `TRP/`) unless they start with `.dev/`.

## Executive summary

- Ten experiments have committed evidence after the cutoff. **None is proven.** Proposed totals: proven 0, not proven 9, untested 1. This is a reading of each experiment's own stated outcome, not a re-measurement.
- The folder count (13 dated folders plus `handoff-notes`) is not the experiment count: three folders are design-only arms or plans (`20261116-sev-s`, `20261116-sev-z0`, `20261114-severity`), one is a joint re-analysis (`20261116-levers-report`), one is a debate about cutting code (`20261116-cuts-debate`), and one holds five separate designs (`20261113-collab`).
- Two folders are dated before the cutoff in git (`20261111-a1`, last commit 2026-11-13; `.dev/research/346-review-loop-experiments`, last commit 2026-11-11). I propose listing them in a separate "background, not counted" table (3 rows), because the issue says "after `6c0984326`". The owner or the implementer should confirm that reading (open question 1).
- Four evidence items are lost (confirmed by RP-1 section 5, not re-searched).

## Proposed counted rows (after the cutoff)

| # | Experiment | Evidence path (exists) | Class | Basis |
|---|---|---|---|---|
| 1 | Collaboration design 1, Move Radar | `TRP/20261113-collab/RESULTS-20261114.md`, `counted-results.md` | not proven | "No design shows a reliable gain"; replicates: 6 runs gap -0.17 (RESULTS-20261114.md, replicates table) |
| 2 | Collaboration design 2, Idle-Shift Sweeper | same | not proven | -2, 0, -1 found vs baseline; no gain |
| 3 | Collaboration design 3, Axis-Flip Challenge | same | not proven | -2, +1, 0; tokens +62 to +127% |
| 4 | Collaboration design 4, Flag-and-Adjudicate | same | not proven | +1.17 at 6 runs, +0.50 at 12 (27% by luck); rows 7-12 averaged 1.00 vs 1.17 baseline: "the early gap was luck" |
| 5 | Collaboration design 5, Coverage Deflection | same | not proven | 0, 0; sonnet cell not run (owner) |
| 6 | Recipe Ledger (RL) | `TRP/20261116-holdout/RESULTS-HOLDOUT-20261116.md`; earlier exploratory `TRP/20261114-recipe-ledger/results/derivation-3x/SUMMARY-9reps.md` | not proven, **not adopted** | Frozen hold-out failed D1 time, D2 effect, D3 consistency, D6 non-regression (the blocking gate). The exploratory lead (2.00 vs 0.67 per replicate) did not reproduce on fresh plans (+0.036) |
| 7 | Sweep Sheet | `TRP/20261114-sweep-sheet/OPEN-ITEMS.md` (status box, line 3) | **untested**, **not adopted** | Owner stopped it after the freeze gate (extractor recall at least 0.8) failed twice: 7 of 34 gated seeds located (21%). "No live panel run or control was ever done with this design" |
| 8 | Narrowed severity rule (arm S vs Z0) | `TRP/20261116-severity-test/RESULTS.md`; `RECALL-CORRECTION.md` | not proven, not adopted | G1, G2, G4 pass; G3 found fraction fails (0.249 vs 0.325). Caveat: blocking-recall figures corrected (S 0.058, Z0 0.025); archived files keep the old 0.117 and 0.075 |
| 9 | Stronger reviewer panels (6 arms vs ember control) | Surviving text only: `TRP/20261116-levers-report/READING.md`, `REPORT.md`. Original report `TRP/20261116-stronger-panel/EXPERIMENT-REPORT.md` is **lost** | not proven | One arm (wonsol) met the registered lever rule (+0.243, bound +0.025) on weak evidence: one hit among six arms, depends on a 2-defect plan (without it +0.091, below the rule), no multiplicity correction |
| 10 | Wonsol confirming test | `TRP/20261117-confirm/RESULTS.md` | not proven | "Not confirmed": lead +0.099 (M1) and +0.109 (M2) with bounds -0.004 and -0.006 against a frozen bar of +0.10 with a bound above 0 |

Totals: proven 0, not proven 9 (rows 1-6, 8-10), untested 1 (row 7).

## Proposed background rows (before the cutoff; not counted)

| # | Experiment | Evidence path | Class | Basis |
|---|---|---|---|---|
| B1 | Pilot arms A/B/C and 15 reviewer combinations (`20261111-a1`) | `TRP/20261111-a1/PILOT-REPORT.md`, `COMBO-REPORT.md` | not proven | n=3 packages; "no combo beats arm A's efficiency"; no configuration reached 30% blocking recall |
| B2 | #346 review-loop designs ab1-ab4, PN1, PN2 (spec review loop, not the tasklist panel) | `.dev/research/346-review-loop-experiments/FINAL-RESULTS.md`, `p17/LEDGER-RESULTS.md` | not proven | Registered audit scoring: no design differs from baseline beyond noise (all p at least 0.38). Post-hoc defect-ledger rescoring: PN1, ab3, ab4 significant (p 0.003, 0.022, 0.027), none makes the loop converge. The two scorings disagree; the rescoring was not pre-registered |
| B3 | #346 Jev experiments E1-E5 | `.dev/research/346-review-loop-experiments/central/MATRIX.md` | untested | NO-GO-OFFLINE or BLOCKED at offline gates; no live run |

## Not experiments (do not give a row)

- `TRP/20261114-collab-process/PROCESS.md`: shared rules and cooperation between two sessions.
- `TRP/20261114-severity/PLAN.md`: plan for the severity wording; its test is row 8.
- `TRP/20261116-sev-s/`, `TRP/20261116-sev-z0/`: arm implementations used by row 8.
- `TRP/20261116-levers-report/`: joint re-analysis of rows 6, 8, 9; cite as evidence, not a row.
- `TRP/20261116-cuts-debate/`, `TRP/TRIAGE-20261116.md`: proposals to cut code and questions; no measured result.
- `TRP/handoff-notes/` and the `HANDOFF-*`, `OPEN-*`, `PROGRESS-*` files: notes.

## Lost and partial evidence (from RP-1 section 5; not re-searched)

Source: `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`, section 5, which records searches of refs, worktrees and backups. All four are `lost`:

1. `TRP/20261116-stronger-panel/EXPERIMENT-REPORT.md` (confirmed absent from this tree: no `20261116-stronger-panel` folder)
2. `TRP/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json`
3. `TRP/20261114-recipe-ledger/scoring-stronger*`
4. `TRP/20261114-recipe-ledger/runs-stronger*`

Effect: row 9's numbers survive only as text in `READING.md` and `REPORT.md`; `run-joint.sh` names six missing input sets, so the 0.432 vs 0.188 comparison cannot be rebuilt (READING.md, "Rebuilding this report"). Raw run folders for rows 6, 8, 10 are also stated as "not committed" in their result files; the result and score files are.

## Caveats to carry forward

- Issue 890 corrected recall: numerator counted every covered ID graded blocking, not only answer-key blocking IDs. Corrected S 0.058 and Z0 0.025; gate outcome and non-adoption unchanged; the owner declined to restate archived outputs (`RECALL-CORRECTION.md`, 2026-12-02). `READING.md` also says the severity rows of the joint table used the pre-correction numerator.
- Lost inputs (RP-1): see above. Do not describe the joint report as rebuilt.
- Row 8 and row 9 and the RL gap share the same four plans (HO-2, HO-3, HX-1, HX-3, 36 items) and the controls moved between batches (ember control 0.188, 0.223, 0.325): noise level is about 0.14.
- Ground truth for rows 6, 8, 9, 10 is written by a model session; every result is plans-only.

## Open questions for the implementer (no owner answer needed unless noted)

1. Cutoff reading: count only experiments with commits after `6c0984326` (this report) or all. Counting all adds B1-B3: proven 0, not proven 11, untested 2 (13 rows). The issue text says "after", so the proposal stands.
2. Collaboration granularity: five rows (this report) or one row. The issue says one row per experiment and the results file treats the five designs as separate counted rows.
3. Row 9 could be six rows (one per arm). One row is proposed because the original report is lost and the surviving text treats them as one test.

## Confidence and limits

- Classes are taken from each file's own stated verdict. Not re-derived. No file was found that says "proven" for any counted row.
- `20261113-collab/counted-results.md` and the `20261114-recipe-ledger/results/derivation-3x/SUMMARY.md` (3-replicate) were not opened; row 1-5 and 6 numbers come from `RESULTS-20261114.md` and `SUMMARY-9reps.md`.
- Line counts and "committed after cutoff" counts came from `git log 6c0984326..HEAD -- <path>`; for `20261111-a1` and `.dev/research/346-review-loop-experiments` the count is 0.
