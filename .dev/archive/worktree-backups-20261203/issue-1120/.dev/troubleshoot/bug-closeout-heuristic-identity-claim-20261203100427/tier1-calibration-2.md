# Calibration Report (second pass, superseded by tier1-calibration.md after the parent ran the collision experiment)

**Card tier**: 1   **Timestamp**: 2026-12-03T10:09:54Z   **claim_class**: doc_contract   **evidence_class as read**: runtime_repro (E8)

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | branch-landed.sh:33-34, 164-178, 205-207 and docs/designs/sc-closeout.md:282 re-read and matching; E5 and E7 greps not re-run (they do not drive the score). |
| Runtime check | 0.5 | E8 (4 tests passed, rc=0, tier1-pytest-run.log:9-15) is accurate but exercises the practical cases that agree with the old wording; it does not execute the card's disputed property (two unrelated commits can pass rebase_pairs). The cross-tab cell 1.0 assumes the run reproduces or asserts the disputed invariant, which E8 does not. |
| Symptom coverage | 1.0 | Both overclaim sites and the exact two-parent half covered. |
| Reproducibility fit | 0.5 | Deterministic, no collision built. |
| Fix directness | 1.0 | Exact files, lines and wording. |
| Domain coherence | 1.0 | One domain. |

Stage-2: mean 0.83; gate_M2 (0.5 + 0.30) = 0.80 binds; **calibrated 0.80**; structural flags none (C6 and C8 skipped for absent inputs). Verdict ESCALATE, reason low_confidence (rule 3). Sensitivity noted by the calibrator: Runtime check 1.0 would give 0.92 but the log did not support it.

Open point named by the calibrator: "the log has no same-second, same-subject collision" (the card's own falsification standard).
