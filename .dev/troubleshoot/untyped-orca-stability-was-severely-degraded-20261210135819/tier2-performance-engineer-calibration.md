# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/tier2-performance-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-10T14:16:50Z
**Provenance**: confidence-calibrator agent; persisted by the parent on receipt

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 0.5 | file citations verified; "well under one CPU core" uncited; "near exhaustion" on Dec 9 unobserved |
| Runtime check | 0.5 | mixed / log_evidence; post-fix window only ~12 h |
| Symptom coverage | 0.5 | owner-visible symptoms unaddressed; O13 (host responsive during Orca hang) and O5 not reconciled |
| Reproducibility fit | 0.0 | intermittent, environment-dependent |
| Fix directness | 0.5 | defers the change to another card |
| Domain coherence | 0.5 | balloon config + relay waste + Orca client |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.42 |
| gate_M1 | 0.80 |
| gate_M2 | 0.80 |
| gated_min | 0.42 |
| verdict_cap | none |
| **calibrated** | **0.30** (C6 cap) |
| structural_flags | bracket_unproven (C6), timestamp_invalid (C5) |

## Confidence

- **Self-reported (in card)**: 0.60
- **Calibrated (this report)**: 0.30

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: forced_by_depth_deep (Rule 2)
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | no enum token in headline |
| C2 | no | — | — | no enum exclusion |
| C3 | no | — | — | no control arm declared |
| C3b | no | — | — | runs-in present |
| C4 | no | — | — | D1-D3 carry both predictions |
| C5 | yes | timestamp_invalid | Timestamp line dropped | card 14:25:00Z > card_mtime 14:15:19Z + 5 min |
| C6 | yes | bracket_unproven | calibrated capped at 0.30 | headline threshold "within about 1 GB"; bracket.md absent |
| C7 | no | — | — | D1-D3 cited |
| C8 | no | — | — | behaviour-definition row 1 non-empty |

## Notes

Central premise (near memory exhaustion on Dec 9) unobserved. tier1-observation.md said "Behaviour definitions: None fetched" while behaviour-definitions.md has row 1 (parent fixed the observation note).
