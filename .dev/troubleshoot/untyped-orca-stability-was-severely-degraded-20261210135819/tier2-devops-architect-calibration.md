# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/tier2-devops-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-10T14:16:50Z
**Provenance**: confidence-calibrator agent; persisted by the parent on receipt

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | net.py:17-21, :44, :81; WORKER-CONTRACT.md:153/:155/:157/:158; relay.py:70-73, :214; probes.py:114; pyproject.toml:7 all match; log claims match tier1-observation.md |
| Runtime check | 0.5 | mixed / log_evidence; no executed reproducer |
| Symptom coverage | 0.5 | explains timing; not the cause of kills; skips the 21:47-22:05 events and the clean state since 02:03 |
| Reproducibility fit | 0.0 | intermittent, environment-dependent, no reproducer |
| Fix directness | 0.5 | disabling targets the load; its check tests load, not stability; owner decision needed |
| Domain coherence | 0.5 | deployment timeline + VM memory + automation load |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.50 |
| gate_M1 | 1.30 |
| gate_M2 | 0.80 |
| gated_min | 0.50 |
| verdict_cap | none |
| **calibrated** | **0.50** |
| structural_flags | timestamp_invalid (C5) |

## Confidence

- **Self-reported (in card)**: 0.60
- **Calibrated (this report)**: 0.50

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: forced_by_depth_deep (Rule 2)
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | 0.50 not below 0.50; no enum headline |
| C2 | no | — | — | no enum exclusions |
| C3 | no | — | — | no control arm cited |
| C3b | no | — | — | runs-in present |
| C4 | no | — | — | probe and falsifier named; fix has check and rollback |
| C5 | yes | timestamp_invalid | card Timestamp 14:25:00Z dropped from accepted evidence (later than card_mtime + 5 min) | card line 5; card_mtime 14:15:32Z |
| C6 | no | — | — | no threshold asserted; bracket.md absent |
| C7 | no | — | — | environment property cites D1-D3 |
| C8 | no | — | — | no behaviour-definition reliance |

## Notes

E3 attributes the long-transcript finding to O11 (it is in O15/O16). The card does not use O15/O16 (self-feeding gate) and does not address the post-21:43 Dec 9 failures. "Only Dec 8 code that changes Orca's workload" is not established (ccsession-models.json not ruled out).
