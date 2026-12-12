# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-10T19:59:31Z
**Provenance**: confidence-calibrator agent; persisted by the parent on receipt

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | store.py:135-145, :137; relay.py:190-196, :214; report.py:331-336, :899-919; classify.py:1057, :1090; net.py:22-25; harness.py:490; test_terminal_asks_real.py:285; models.py:141; test_cli_contract.py:1051-1055; tests/asks/test_asks.py:173-187; tests/sweep/test_asks.py:436-455; WORKER-CONTRACT.md:150, :157 match |
| Runtime check | 0.5 | substring part observed (N9, N10, N12); fix-safety claim source-only with runnable Probe A not run (strict cross-tab would give 0.0) |
| Symptom coverage | 0.5 | explains unsafety of Tier 1's fix; does not close the original symptom; keep guard can hold the gate at 0 for an undeliverable excluded ask |
| Reproducibility fit | 0.5 | detection side reproduced; closure-on-excluded-row not reproduced |
| Fix directness | 0.5 | exact sites but new parameter, new JSON field, contract sentence; row_id vs sanitize unchecked |
| Domain coherence | 0.5 | ask logic, sweep reporting, contract doc, tests |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.58 |
| gate_M1 | 1.30 |
| gate_M2 | 0.80 |
| gated_min | 0.58 |
| verdict_cap | 0.84 (not binding) |
| **calibrated** | **0.58** |
| structural_flags | timestamp_invalid (C5) |

## Confidence

- **Self-reported (in card)**: 0.70
- **Calibrated (this report)**: 0.58

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: forced_by_depth_deep (Rule 2)
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | no enum token; 0.58 |
| C2 | no | — | — | no enum exclusion |
| C3 | no | — | — | no control arm |
| C3b | no | — | — | runs-in known |
| C4 | no | — | — | Probes A, B preregistered |
| C5 | yes | timestamp_invalid | Timestamp 20:10:00Z dropped | > card_mtime 19:59:29Z + 5 min |
| C6 | skipped | — | — | input absent: tasklist_path |
| C7 | no | — | — | no environment property |
| C8 | skipped | — | — | input absent: behaviour_definitions_path |

## Notes

Strict cross-tab reading would give 0.30; verdict unchanged. tests/asks/test_asks.py:173-187 already asserts a complete scan closes an unseen pending no-Run ask (Probe A premise likely true by test). Keep guard + never-deliverable excluded ask = original symptom returns; no expiry offered.
