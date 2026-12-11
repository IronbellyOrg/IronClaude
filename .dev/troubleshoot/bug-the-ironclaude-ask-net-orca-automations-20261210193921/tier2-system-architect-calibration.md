# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-10T19:59:31Z
**Provenance**: confidence-calibrator agent; persisted by the parent on receipt

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | probes.py:2270-2286, :947, :61-86; classify.py:1057, :1075, :1090; relay.py:28-30, :214, :228, :236-241; asks.py:329; net.py:22-25; store.py:135-145; WORKER-CONTRACT.md:145, :157; report.py:902 match |
| Runtime check | 0.5 | mixed: runtime half reproduced (N4, N6, N9, N10); doc_contract source-static; proposed fix not executed |
| Symptom coverage | 0.5 | residual fresh live worker keeps complete=false; Orca-joined reach of stale filter unverified |
| Reproducibility fit | 1.0 | deterministic; reproduced in same shell |
| Fix directness | 0.5 | right lines, several files and a contract sentence; split untested |
| Domain coherence | 1.0 | one subsystem |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.75 |
| gate_M1 | 1.30 |
| gate_M2 | 0.80 |
| gated_min | 0.75 |
| verdict_cap | 0.84 (not binding) |
| **calibrated** | **0.75** |
| structural_flags | timestamp_invalid (C5) |

## Confidence

- **Self-reported (in card)**: 0.72
- **Calibrated (this report)**: 0.75

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: forced_by_depth_deep (Rule 2)
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | 0.75 |
| C2 | no | — | — | rejections of B, C, D cited |
| C3 | no | — | — | single arm |
| C3b | no | — | — | runs-in known |
| C4 | no | — | — | falsification has prediction and disproof |
| C5 | yes | timestamp_invalid | Timestamp 20:20:00Z dropped | > card_mtime 19:59:14Z + 5 min |
| C6 | skipped | — | — | input absent: tasklist_path |
| C7 | no | — | — | no free-standing environment property |
| C8 | skipped | — | — | input absent: behaviour_definitions_path |

## Notes

verify-1210.md:65 is a soft citation for rejecting B. Card does not require an exact relay-command match (N12 shows the substring risk). Residual cost of fresh live workers unmeasured.
