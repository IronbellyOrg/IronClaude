# RP-3 record: tasklist review panel experiment inventory (issue 1000)

Written 2026-12-02 from a read of `origin/integration` at `57f45782db7bc38852c0313b6ed002a49fb8ec09`. It lists each tasklist review panel experiment committed after `6c0984326cbb8fb06c4a36065de58b171d3f8175` (2026-11-14T04:38:11Z, "untrack 96 raw claude transcripts"; a date marker, not an experiment), with an evidence path and one class. Classes are each experiment's own stated outcome; nothing was re-run or re-measured and no historical evidence file was edited. Nothing was posted to GitHub.

Paths starting `TRP/` mean `.dev/eval-workspaces/tasklist-review-panel/`.

**Classes.** proven: met its own frozen bar. not proven: ran, and did not meet its bar or has no bar. untested: designed but never run live.

## 1. Counted experiments (committed after the cutoff)

| # | Experiment | Evidence path | Class | Result in one line |
|---|---|---|---|---|
| 1 | Collaboration design 1, Move Radar | `TRP/20261113-collab/RESULTS-20261114.md` | not proven | 6-run replicate gap -0.17; no reliable gain |
| 2 | Collaboration design 2, Idle-Shift Sweeper | `TRP/20261113-collab/RESULTS-20261114.md` | not proven | found -2, 0, -1 against baseline on three panels |
| 3 | Collaboration design 3, Axis-Flip Challenge | `TRP/20261113-collab/RESULTS-20261114.md` | not proven | found -2, +1, 0; tokens +62 to +127% |
| 4 | Collaboration design 4, Flag-and-Adjudicate | `TRP/20261113-collab/RESULTS-20261114.md` | not proven | gap +1.17 at 6 runs, +0.50 at 12 (27% by luck); "the early gap was luck" |
| 5 | Collaboration design 5, Coverage Deflection | `TRP/20261113-collab/RESULTS-20261114.md` | not proven | 0, 0; sonnet panel not run (owner) |
| 6 | Recipe Ledger | `TRP/20261116-holdout/RESULTS-HOLDOUT-20261116.md` | not proven, **not adopted** | frozen hold-out failed D1 time, D2 effect, D3 consistency and D6 non-regression (the blocking gate); the exploratory lead (2.00 vs 0.67 defects per replicate, `TRP/20261114-recipe-ledger/results/derivation-3x/SUMMARY-9reps.md`, never frozen) did not reproduce (+0.036 on fresh plans) |
| 7 | Sweep Sheet | `TRP/20261114-sweep-sheet/OPEN-ITEMS.md` | **untested**, **not adopted** | owner stopped it after the freeze gate failed twice (7 of 34 seeds located, 21%, needed 0.8); no live panel or control run was ever done |
| 8 | Narrowed severity rule (arm S against control Z0) | `TRP/20261116-severity-test/RESULTS.md` | not proven, not adopted | G1, G2, G4 pass; G3 found fraction fails (0.249 against 0.325) |
| 9 | Stronger reviewer panels (6 arms against the ember control) | `TRP/20261116-levers-report/READING.md`, `TRP/20261116-levers-report/REPORT.md` (original report lost, section 3) | not proven | one arm (wonsol) met the registered lever rule (+0.243, bound +0.025) on weak evidence: one hit in six arms, no multiplicity correction, and without the 2-defect plan HX-1 the lead is +0.091, below the +0.10 rule |
| 10 | Wonsol confirming test | `TRP/20261117-confirm/RESULTS.md` | not proven | "Not confirmed": lead +0.099 and +0.109 with bounds -0.004 and -0.006 against a frozen bar of +0.10 with a bound above 0 |

**Class counts (counted experiments): proven 0, not proven 9, untested 1; total 10.** Rows 6 (Recipe Ledger), 7 (Sweep Sheet) and 8 (the narrowed severity rule) are recorded as not adopted. The adoption of a default panel does not count as proof: row 10 did not meet its bar.

## 2. Background experiments (committed before the cutoff; not counted)

Git shows no commit after the cutoff for either folder (`git log 6c0984326..HEAD -- <path>` is empty). They are listed so nobody reads their absence as "never run".

| # | Experiment | Evidence path | Class | Result in one line |
|---|---|---|---|---|
| B1 | Pilot arms A/B/C and 15 reviewer combinations | `TRP/20261111-a1/PILOT-REPORT.md`, `TRP/20261111-a1/COMBO-REPORT.md` | not proven | 3 packages; no combination beat arm A's efficiency; none reached 30% blocking recall |
| B2 | #346 review-loop designs ab1 to ab4, PN1, PN2 (document review loop, not the tasklist panel) | `.dev/research/346-review-loop-experiments/FINAL-RESULTS.md`, `.dev/research/346-review-loop-experiments/p17/LEDGER-RESULTS.md` | not proven | registered audit scoring: no design differs from baseline beyond noise (all p at least 0.38); later defect-ledger rescoring found PN1, ab3, ab4 significant (p 0.003, 0.022, 0.027) but was not pre-registered and no design converges |
| B3 | #346 Jev experiments E1 to E5 | `.dev/research/346-review-loop-experiments/central/MATRIX.md` | untested | NO-GO-OFFLINE or BLOCKED at the offline gates; no live run |

Counting these too would give proven 0, not proven 11, untested 2 (13 rows).

## 3. Lost and missing evidence

RP-1 (`.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`, section 5) marks four items lost after searching refs, worktrees and backups. This record relies on that search and did not repeat it. A `test -e` and `ls` check at write time found all four absent in this tree.

| Lost item | Effect |
|---|---|
| `TRP/20261116-stronger-panel/EXPERIMENT-REPORT.md` | row 9 survives only as text in `TRP/20261116-levers-report/READING.md` and `REPORT.md` |
| `TRP/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json` | wonsol reviewer lens set not recoverable |
| `TRP/20261114-recipe-ledger/scoring-stronger*` | stronger-panel score files |
| `TRP/20261114-recipe-ledger/runs-stronger*` | stronger-panel run folders |

Not committed by design (their result files say so): raw run folders and judge transcripts for rows 1 to 6, 8 and 10. The result and score files that exist are what this record cites.

## 4. Caveats carried forward

- **Corrected blocking recall (issue 890, PR 1052).** The numerator counted every covered ID graded blocking, not only answer-key blocking IDs. Corrected: arm S 0.058 (archived 0.117), control Z0 0.025 (archived 0.075). The gate outcome and non-adoption are unchanged. The owner declined to restate the archived outputs (2026-12-02), so `TRP/20261116-severity-test/results/metrics.json`, `results/report.md`, `RESULTS.md`, and `TRP/20261116-levers-report/REPORT.md` and `metrics.json` still show the old values. Read `TRP/20261116-severity-test/RECALL-CORRECTION.md` where the blocking-recall column matters.
- **Lost inputs (RP-1).** The six stronger-panel input sets named in `TRP/20261116-levers-report/run-joint.sh` are not in the repository, so the 0.432 against 0.188 comparison and its bootstrap bounds are archived text, not reproduced. Do not describe the joint report as rebuilt.
- **Noise level.** The ember control scored 0.188, 0.223 and 0.325 on the same four plans in three batches; any lever must beat about 0.14.
- **Shared design.** Rows 6, 8 and 9 use the same four plans (HO-2, HO-3, HX-1, HX-3; 36 known defects, 10 blocking); ground truth is written by a model session; all results are for plans only.
- **No proven member.** No file read says "proven" for any counted row; the class "proven" is empty.

## 5. Path and total checks

- `test -e` on all 19 paths cited in sections 1 to 4 (including the RP-1 record): all exist. The four lost items in section 3: all absent.
- Totals: section 1 has 10 rows (1 to 10) = 0 proven + 9 not proven + 1 untested. Section 2 adds 2 not proven + 1 untested.
- Cutoff: `git log 6c0984326..HEAD` over `20261111-a1` and `.dev/research/346-review-loop-experiments` prints 0 commits.

## 6. G-A gate, run 2026-12-02 on integration `57f45782d` (HEAD of this worktree)

| Step | Result |
|---|---|
| `make sync-dev` | exit 0 |
| `make verify-sync` | exit 0, "All components in sync." |
| `make lint` | exit 0, "All checks passed!" |
| `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q` | exit 0, `1326 passed, 1 skipped, 5 warnings in 54.13s` |
| `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` | 38 (minimum 38) |

Against the RP-1 baseline (`0a1a8f8de`: 1325 passed, 1 skipped, 38): no new failures. The one extra pass is not traced to a commit here. Full output: `/tmp/ga-1000.log` (not kept in the repository).
