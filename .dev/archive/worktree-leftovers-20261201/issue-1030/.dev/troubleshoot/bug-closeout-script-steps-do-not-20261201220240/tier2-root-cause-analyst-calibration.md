# Calibration Report

**Card under calibration**: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/tier2-root-cause-analyst-hypothesis.md
**Rubric**: ~/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-01T22:13:06Z
(Returned by the confidence-calibrator agent; persisted by the parent on receipt.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | All 1271 lines of settle.sh read; every citation matches (`:583` the only merge-state test; `:728`/`:745` only format `.mergedAt`; `:765` tests only `type == "object"`; `:1103`, `:1108`, `:1116`, `:1186`, `:1194`, `:1200-1204`, `:1247`, `:698`, `:672`). The only `mergedAt` uses are `:728`, `:745`, `:763`, `:956`, `:962`, `:1024`, `:1040`; none is a branch test. |
| Runtime check | 0.0 | `mixed` + `source_static`: min rule; runtime half 0.0. No run; the falsification standard is prose with placeholders, not a runnable command. |
| Symptom coverage | 1.0 | Explains why every step prints or writes without a merge test; 11 producers; per-step write path; corrects Tier 1 on `:583`. `VERDICT_AWK` `:448` requires a done verdict to cite a PR but not necessarily the target PR. |
| Reproducibility fit | 0.5 | Deterministic from source; no reproducer attempted. |
| Fix directness | 0.5 | Five call sites; required `entry --pr` breaks callers and tests; new token. Right area, broader than local. |
| Domain coherence | 1.0 | One domain: one script's guard logic. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0+0.0+1.0+0.5+0.5+1.0)/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.30 | binding |
| gated_min | 0.30 | |
| verdict_cap | none | `mixed`, not `runtime_behavior` |
| **calibrated** | 0.30 | final |
| structural_flags | none | C1-C8 evaluated, none fired |

## Confidence

- **Self-reported (in card)**: 0.65 (not used)
- **Calibrated (this report)**: 0.30
- **Formula applied**: min(0.67, 1.30, 0.30) = 0.30
- **Delta**: -0.35 (Runtime check 0.0 vs 0.5; Fix directness 0.5 vs 1.0)
- **Sensitivity**: if Runtime check were read leniently as 0.5, calibrated would be 0.75, still below 0.85; the recommendation does not depend on it.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence` (rule 3: confidence < 0.85)
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline is a missing guard, not an enum token |
| C2 | no | none | none | no enum claim |
| C3 | no | none | none | no control arm cited |
| C3b | no | none | none | `runs-in=not required`, locus SAME-ENV: yes |
| C4 | no | none | none | M1 has predictions; M2-M5 by reference (borderline) |
| C5 | no | none | none | timestamp 22:11:30Z, card_mtime 22:11:29Z |
| C6 | no | none | none | no threshold asserted |
| C7 | no | none | none | no environment property |
| C8 | no | none | none | behaviour-definitions.md row 1 present with non-empty Status |

## Notes

- Off-by-one: the card cites `:827 verdict_load`; line 827 is the `--verdict` presence guard and `verdict_load` is called at `:828`. Code path unchanged.
- Wording slip: the Claim says a real write on P7; P7 writes only a temp directory and file (`:947`, `:1003`), not GitHub.
- SKILL.md, test and design-doc citations were not spot-checked by the calibrator.
