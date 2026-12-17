# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-10T14:16:50Z
**Provenance**: confidence-calibrator agent; persisted by the parent on receipt

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | probes.py:2270-2286, :947, :114, :975-979; classify.py:1075/:1090; report.py:907-916, :406; relay.py:70-73, :214; scope.py:3-8; probes.py:1987; WORKER-CONTRACT.md:145/:155/:157; commands.py:39 all match |
| Runtime check | 0.5 | mixed / log_evidence; the card ran nothing; fix not run |
| Symptom coverage | 0.5 | explains complete=false every run; its own "if wrong" scenario materialised (O16: 76/76 fresh rows are relay sessions); pre-automation kills not covered |
| Reproducibility fit | 1.0 | deterministic gate; probe executed by parent (O15, O16) |
| Fix directness | 0.5 | right code; a 6 h window would not stop the gate per O16; needs WORKER-CONTRACT.md:157 edit and owner's go |
| Domain coherence | 0.5 | sweep coverage logic + Orca host stability + contract docs |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.67 |
| gate_M1 | 1.30 |
| gate_M2 | 0.80 |
| gated_min | 0.67 |
| verdict_cap | 0.84 (not binding) |
| **calibrated** | **0.67** |
| structural_flags | timestamp_invalid (C5) |

## Confidence

- **Self-reported (in card)**: 0.60
- **Calibrated (this report)**: 0.67

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: forced_by_depth_deep (Rule 2)
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | no enum headline; 0.67 |
| C2 | no | — | — | alternatives are fix options |
| C3 | no | — | — | no control arm |
| C3b | no | — | — | runs-in present |
| C4 | no | — | — | predictions and outcome mappings given |
| C5 | yes | timestamp_invalid | card Timestamp 14:30:00Z dropped | later than card_mtime 14:16:48Z + 5 min |
| C6 | no | — | — | no numeric threshold in headline |
| C7 | no | — | — | no environment property asserted beyond locus |
| C8 | no | — | — | no primitive behaviour relied on |

## Notes

The card's falsifier (a) is met by O16 (one run; persistence follows from O12 lifetime and cadence). The proposed 6 h window fix is insufficient on its own; it needs exclusion of the job's own sessions or a head read. relay.py:98 docstring is outdated.
