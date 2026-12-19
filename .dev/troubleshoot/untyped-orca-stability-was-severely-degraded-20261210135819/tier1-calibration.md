# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-10T14:12:19Z
**Provenance**: confidence-calibrator agent; persisted by the parent on receipt

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | relay.py:214, relay.py:70-73, relay.py:97-125, report.py:916, tests/asks/test_asks.py:241 all match; part (b) backed by O8, O11 |
| Runtime check | 0.5 | mixed: part (b) executed (O8, O11); part (a) log_evidence only, D1/D2 pending |
| Symptom coverage | 0.5 | explains churn; pre-ask-net kills attributed to memory without proof; no crash after balloon change |
| Reproducibility fit | 0.5 | precheck deterministic; kills/hangs have no reproducer |
| Fix directness | 0.5 | files named; premise (249 rows are foreign) unverified |
| Domain coherence | 0.5 | spans VM memory + Orca runtime and IronClaude relay logic |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.58 |
| gate_M1 | 1.30 |
| gate_M2 | 0.80 |
| gated_min | 0.58 |
| verdict_cap | none |
| **calibrated** | **0.58** |
| structural_flags | none |

## Confidence

- **Self-reported (in card)**: 0.55
- **Calibrated (this report)**: 0.58

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: forced_by_depth_deep (Rule 2); low_confidence and multi_domain would also fire
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | calibrated 0.58 ≥ 0.50; headline not an enum token |
| C2 | no | — | — | no enum exclusion |
| C3 | no | — | — | no labelled control arm cited; D3 pending |
| C3b | no | — | — | runs-in present |
| C4 | no | — | — | D1-D3 carry both predictions |
| C5 | no | — | — | timestamp valid |
| C6 | no | — | — | bracket.md absent; no threshold asserted |
| C7 | no | — | — | environment property cites D1-D3 |
| C8 | no | — | — | behaviour-definition row 1 fetched |

## Revision 2 calibration (inline-fallback, parent, 2026-12-10T14:20Z)

The card was revised after the owner's correction (ballooning on until Dec 10). Inline re-grade with the same rubric and C-rules: Evidence grounding 1.0; Runtime check 0.5 (D1/D2 still pending); Symptom coverage 0.5 (Dec 9 16:00-20:48 hang trigger unidentified); Reproducibility fit 0.5; Fix directness 0.5 (code-fix premise refuted by O15/O16; stopgap stands); Domain coherence 0.5. Mean 0.58; gates 1.30/0.80; no verdict cap; C1-C8 not fired. Retained bound from revision 1: 0.58. **Effective calibrated: 0.58**, ESCALATE (forced_by_depth_deep).

## Notes

Confounds: balloon change, VM reboot (~00:41Z), image rebuild (22:06Z Dec 9) and Orca restart (02:03Z) all fall between the before and after windows. Fix premise unverified. Doc citations WORKER-CONTRACT.md:155/:157 lacked a path in the card (actual path src/superclaude/core/WORKER-CONTRACT.md).
