# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-10T19:54:56Z
**Provenance**: confidence-calibrator agent; persisted by the parent on receipt

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | relay.py:213-214, probes.py:936/947/2271-2285, store.py:135-160, relay.py:235-242, classify.py:1075/1090, net.py:22-25, models.py:242, report.py:412/902, probes.py:114, WORKER-CONTRACT.md:157 all match |
| Runtime check | 0.5 | mixed: runtime part reproduced (N4-N6, 1.0); doc_contract part source_static (0.5); fix only half simulated (N10), probe 2 not run |
| Symptom coverage | 1.0 | both arms of relay.py:214 explained; P1/P3 excluded with file:line |
| Reproducibility fit | 1.0 | executed reproducer, deterministic |
| Fix directness | 0.5 | six sites; M2 untouched; N10 fresh live worker keeps exit 0 in the observed state |
| Domain coherence | 0.5 | sweep coverage + ledger/Run discovery + contract text + tests |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.75 |
| gate_M1 | 1.30 |
| gate_M2 | 0.80 |
| gated_min | 0.75 |
| verdict_cap | 0.84 (not binding) |
| **calibrated** | **0.75** |
| structural_flags | none |

## Confidence

- **Self-reported (in card)**: 0.78
- **Calibrated (this report)**: 0.75

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: forced_by_depth_deep (Rule 2); low_confidence would also fire
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | 0.75 ≥ 0.50 |
| C2 | no | — | — | P1/P3 exclusions cite relay.py:210, :216 |
| C3 | no | — | — | no control arm |
| C3b | no | — | — | runs-in known (execution-locus.md:4) |
| C4 | no | — | — | probes carry expected outcome and disproof |
| C5 | no | — | — | timestamp within mtime + 5 min |
| C6 | skipped | — | — | input absent: tasklist_path |
| C7 | no | — | — | no environment-property claim beyond locus |
| C8 | skipped | — | — | input absent: behaviour_definitions_path |

## Notes

Probe 1's own disproof criterion is already met by N10 (one fresh live worker row); the card treats it as S14 scope. M2 keeps check() at 0 until store.observe closes the row on a complete scan or issue 1263 lands; probe 2 not run. Stale-filter half not simulated.
