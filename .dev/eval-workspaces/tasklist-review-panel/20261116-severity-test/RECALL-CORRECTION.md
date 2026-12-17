# Blocking-recall correction (issue 890): restatement of the archived figures declined by the owner

## The defect

The blocking-recall numerator counted every covered ID that the panel graded as blocking (`len(gt_covered_blocking)`), not only the IDs that the answer key marks blocking (`blocking_in_implement`). The denominator already counted only answer-key blocking items, so the ratio was too high. Two scripts had it: `20261116-severity-test/analyze_s.py` and `20261116-levers-report/joint_report.py`. Both now intersect the covered IDs with the document's answer-key blocking IDs (a non-blocking, unknown or repeated ID adds nothing).

## Old and corrected values

Taken from 10 runs per arm on the two documents that have blocking defects (HO-2 and HO-3):

| Arm | Blocking fraction, archived (old) | Blocking fraction, corrected |
|---|---|---|
| S (narrowed severity rule) | 0.117 | 0.058 |
| Z0 (interleaved control) | 0.075 | 0.025 |

The corrected values come from running the fixed `analyze_s.py` on the committed data (`results/scoring`, `results/runs`, `../20261114-recipe-ledger/holdout-gt`) into a temporary folder. Found fraction, wrong blockers, matched rows, timing and the bootstrap interval are unchanged.

## Gate outcome is unchanged

G1, G2 and G4 pass and G3 (found fraction) fails, as in the archived `results/metrics.json`. The decision stays `DO NOT ADOPT: failed G3 found fraction`: the severity rule stays not adopted.

## Status of the archived outputs

The archived outputs still show the old values: `results/metrics.json`, `results/report.md`, `RESULTS.md`, and in `../20261116-levers-report/` the files `REPORT.md` and `metrics.json`. The owner declined to restate them (chat, 2026-12-02), so none of them was edited and they keep the old values. Read the corrected values above, not the archived figures, when the blocking-recall column matters.
