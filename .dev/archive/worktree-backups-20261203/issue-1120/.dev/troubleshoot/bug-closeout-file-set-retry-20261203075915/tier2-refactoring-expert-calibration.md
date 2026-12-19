# Calibration Report

**Card under calibration**: .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-refactoring-expert-hypothesis.md
**Rubric**: ~/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-03T08:11:11Z
(Returned by confidence-calibrator; persisted by the orchestrator.)

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | every cited range read and matching: branch-landed.sh:150-152, 156-162, 171, 190-198; settle.sh:360, 387; test_closeout_protocol.py:753-780, 817-823; observation excerpts match |
| Runtime check | 0.5 | defect 1 has captured output (tier1-observation.md); the chosen fix (b), net diff plus gate plus headlines, was never run; defect 2 is source-only ("not run against gh") |
| Symptom coverage | 1.0 | covers false differs (A), false same (B, C) and the dropped equal-second reopen |
| Reproducibility fit | 1.0 | defect 1 has a reproducer matching the cited cause; defect 2 is a deterministic boundary with a clear trigger |
| Fix directness | 0.5 | edits are on the exact lines, but the fix is not shown to work: variant (b) unrun, depends on unverified GitHub headline and `commits` order (behaviour row 1 partial); also needs plugin copies, design doc and fixture rewrite |
| Domain coherence | 1.0 | one domain: comparison logic in two bash scripts |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.83 | 0.833 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | binding |
| gated_min | 0.80 | |
| verdict_cap | 0.84 | M3a applies (runtime_behavior, runtime_check < 1.0, AFFIRM); not binding |
| calibrated | 0.80 | final |
| spot_check_unverifiable | none | |
| structural_flags | none | C1 to C8 evaluated; none fired |

## Confidence

- Self-reported: 0.74 (not used as input)
- **Calibrated (this report)**: 0.80
- Formula applied: min(0.83, 1.30, 0.80) = 0.80; no C-rule adjustment; cap 0.84 not binding

## Escalation recommendation

- **Verdict**: ESCALATE
- Reason: low_confidence (rubric rule 3, confidence < 0.85). `source_only_dynamic_claim` does not fire (runtime_check 0.5). Card is already Tier 2, so no higher tier exists; treat as "not clean enough to stop without the missing observation". Cheapest raise: run variant (b) and the equal-timestamp reopen as tests; observe headline preservation on a real rebase-merged PR.
- Restriction: none. Provenance: agent (confidence-calibrator)

## Structural assertions

| id | fired | flag | consequence | evidence |
|---|---|---|---|---|
| C1 | no | none | none | calibrated 0.80 not below 0.50 |
| C2 | no | none | none | card excludes no enum; match values unchanged |
| C3 | no | none | none | no control arm cited |
| C3b | no | none | none | runs-in known (card line 10; execution-locus.md RUN-SITE) |
| C4 | no | none | none | no measurement rows; tasklist_path null |
| C5 | no | none | none | card has no Timestamp line; card_mtime supplied |
| C6 | skipped | none | none | input absent: tasklist_path |
| C7 | no | none | none | environment properties cite behaviour-definitions rows 1, 2, 3 |
| C8 | no | none | none | rows 1, 2, 3 exist with non-empty Status |

## Notes

The card's Fix directness self-score of 1.0 is the main disagreement. E4 in the card matches tier1-observation-fixcheck.md, which tested per-commit pairwise sets plus headlines (shape a), not the net diff the card chooses; tier2-observation-variant.md tested a third design (author time plus subject, no gate). Headline preservation is only partially supported (row 1 "implied, not stated"); a failure there makes every real rebase read differs (safe) and would fail the existing rebase test. Not read by the calibrator: fake `commits` at test line 690, test lines 862-878, design doc lines (grep only).
