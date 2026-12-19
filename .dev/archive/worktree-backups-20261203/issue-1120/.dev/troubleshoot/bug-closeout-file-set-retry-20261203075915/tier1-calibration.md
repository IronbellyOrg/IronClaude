# Calibration Report

**Card under calibration**: .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier1-hypothesis.md
**Rubric**: ~/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-03T08:05:17Z
(Returned by confidence-calibrator; persisted by the orchestrator.)

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | branch-landed.sh:150-198 and settle.sh:376-392 read; E1 (line 190), E2 (151, 156-162, 171), E4 (line 387) match; captured spans match E3 |
| Runtime check | 0.5 | defect 1 observed (replica of the git commands, not the script); defect 2 read from source only and is part of the headline claim |
| Symptom coverage | 1.0 | cause 1 explains false same (B, C) and false differs (A); cause 2 explains the missed same-second reopen |
| Reproducibility fit | 1.0 | defect 1 reproduced with captured output; defect 2 is a deterministic comparison with a clear trigger |
| Fix directness | 0.5 | right code, but the first design failed case B and the headline amendment was never run; GitHub headline preservation, `commits` order and 100-truncation unverified; mirror, doc and tests also change |
| Domain coherence | 1.0 | both causes are logic defects in the same closeout scripts |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.83 | (1.0+0.5+1.0+1.0+0.5+1.0)/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | binding |
| gated_min | 0.80 | |
| verdict_cap | 0.84 | applies (runtime_behavior, runtime_check < 1.0, AFFIRM); not binding |
| calibrated | 0.80 | no structural cap fired |
| spot_check_unverifiable | none | |
| structural_flags | none | |

## Confidence

- Self-reported: 0.72 diagnosis, 0.55 fix (not used as input)
- **Calibrated (this report)**: 0.80
- Formula applied: min(0.83, 1.30, 0.80) = 0.80; cap 0.84 not binding

## Escalation recommendation

- **Verdict**: ESCALATE
- Reason: low_confidence (rubric rule 3, confidence < 0.85). `source_only_dynamic_claim` does not fire (runtime_check 0.5, rule needs < 0.5). No restriction (`--no-escalate` false, depth standard).
- Provenance: agent (confidence-calibrator)

## Structural assertions

| id | fired | flag | consequence | evidence |
|---|---|---|---|---|
| C1 | no | none | none | calibrated 0.80 not below 0.50; no enum token in the headline |
| C2 | no | none | none | card excludes no enum |
| C3 | no | none | none | no control arm cited |
| C3b | no | none | none | runs-in stated in the card and execution-locus.md |
| C4 | no | none | none | no measurement rows; no tasklist (input absent: tasklist_path) |
| C5 | no | none | none | card has no Timestamp line; card_mtime supplied |
| C6 | skipped | none | none | input absent: tasklist location |
| C7 | no | none | none | card names no environment property |
| C8 | skipped | none | none | input absent: behaviour_definitions_path |

## Notes

All cited file:line ranges verified. Defect 2 is a candidate for a separate static_defect card; the Runtime check rises only after an equal-timestamp regression is written and run. The repro replicates the git commands, not the script; running branch-landed.sh against scratch repos with a stubbed gh would raise Runtime check to 1.0 for defect 1. Unverified risks that cap Fix directness: GitHub headline preservation on rebase, `commits` order, truncation at 100, empty-commit drop. Absent inputs: tasklist_path, behaviour_definitions_path.
