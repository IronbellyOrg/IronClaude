# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-10T19:59:31Z
**Provenance**: confidence-calibrator agent; persisted by the parent on receipt

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | store.py:135-145, :122, :80; relay.py:190, :213-214, :238-243; sweep/asks.py:155-173; probes.py:934-947 vs report.py:902; classify.py:1057, :1090; WORKER-CONTRACT.md:157 all match |
| Runtime check | 0.5 | mixed: runtime part 1.0 (N6, N11); doc_contract part source_static 0.5; closing counterfactual not executed |
| Symptom coverage | 1.0 | both arms explained; M2 downstream of M1 (N11) |
| Reproducibility fit | 1.0 | deterministic, executed same-shell probes |
| Fix directness | 0.5 | borrowed fix; residual fresh live-worker row not addressed |
| Domain coherence | 1.0 | one subsystem |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.83 |
| gate_M1 | 1.30 |
| gate_M2 | 0.80 |
| gated_min | 0.80 |
| verdict_cap | none |
| **calibrated** | **0.80** |
| structural_flags | timestamp_invalid (C5) |

## Confidence

- **Self-reported (in card)**: 0.70
- **Calibrated (this report)**: 0.80

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: forced_by_depth_deep (Rule 2)
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | 0.80; no enum headline |
| C2 | no | — | — | exclusions cite relay.py:210, :216, :236-242 |
| C3 | no | — | — | no control arm; single arm |
| C3b | no | — | — | runs-in declared |
| C4 | no | — | — | both discriminator outcomes mapped; N11 recorded |
| C5 | yes | timestamp_invalid | Timestamp 20:10:00Z dropped (> card_mtime 19:59:00Z + 5 min) | card Timestamp line |
| C6 | skipped | — | — | input absent: tasklist_path |
| C7 | no | — | — | no environment property |
| C8 | skipped | — | — | input absent: behaviour_definitions_path |

## Notes

N11 is a point-in-time reading. "One complete scan closes it" holds only if the combined change also handles the fresh live-worker row (S14 scope).
