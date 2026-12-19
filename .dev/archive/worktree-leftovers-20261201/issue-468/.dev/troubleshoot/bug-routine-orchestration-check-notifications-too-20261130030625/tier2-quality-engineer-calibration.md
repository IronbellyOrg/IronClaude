# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T03:15:42Z
(Persisted by the parent from the confidence-calibrator's returned report.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Cited ranges read and match: WORKER-CONTRACT.md 104-111, 113-116, 215; tests/skills/test_worker_contract.py `liveness-wait` pin 202-211 (the five strings) and neighbouring pins 170-174, 193-201, 212-222; wait-actionable.sh line 8, 14, 17-18. |
| Runtime check | 0.5 | `doc_contract` x `source_static` = 0.5 (the card scored itself 0.0, understating its cross-tab cell). No executed reproducer; names runnable commands (`uv run pytest tests/skills/test_worker_contract.py -v`, `make verify-sync`) but captured no output; dynamic claims left untested. |
| Symptom coverage | 0.5 | Explains printed-output noise, not pointer frequency; the card says so. |
| Reproducibility fit | 0.0 | No baseline, no reproducer; producer logs nothing; M1 pending. |
| Fix directness | 0.5 | Right file and small edit, but also needs the decision-ledger paragraph, test extension, script repair, possible Orca change. |
| Domain coherence | 0.5 | Contract prose, pytest pins and a bash script (two related domains), plus a possible Orca producer (card self-scored 1.0). |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.50 | (1.0+0.5+0.5+0.0+0.5+0.5)/6 = 3.0/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | |
| gate_M2: runtime_check + 0.30 | 0.80 | |
| gated_min | 0.50 | |
| verdict_cap | none | M3a not binding: `claim_class` is `doc_contract` |
| **calibrated** | 0.50 | no structural cap fired |
| spot_check_unverifiable | none | |
| structural_flags | none | |

## Confidence

- Self-reported (in card): 0.55 (not used as input)
- **Calibrated (this report)**: 0.50
- Formula applied: min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30) = min(0.50, 1.30, 0.80) = 0.50. Adjustments: Runtime check 0.0 to 0.5; Domain coherence 1.0 to 0.5.
- Delta: -0.05.

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: low_confidence
- **Rubric rule fired**: Wave 2 rule 3, confidence < 0.85. Also holding: multi_domain (Domain coherence 0.5), not_reproducible (Reproducibility 0.0). `low_confidence` first.
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline has no enum token; calibrated 0.50 is not below 0.50 |
| C2 | no | none | none | card excludes no enum |
| C3 | no | none | none | no control arm cited; execution-locus.md supplied |
| C3b | no | none | none | card line 11 `runs-in=Orca runtime (producer) / coordinator session` matches execution-locus.md:8 |
| C4 | no | none | none | card adds no measurement row; tasklist M1 and Task 1 have predictions, verification, rollback |
| C5 | no | none | none | card Timestamp 2026-11-30T03:14:22Z not later than card_mtime 03:14:38Z + 5 min, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold in the headline; bracket not triggered |
| C7 | no | none | none | "no shell" and "no executable wait" are repo facts verified by Read |
| C8 | no | none | none | card cites no behaviour-definition row; all rows have non-empty Status |

## Notes

- Every `file:line` citation checked verified; unverified caveats (git tracking of `wait-actionable.sh`, plugin mirror or byte-for-byte copy test) not checked.
- Possible problems in the fix: heartbeat-only batches "still update each heartbeat record" while `reconcileHeartbeatMessage` (behaviour row 5) leaves a live heartbeat unread; whether an ack behaves as the bullet assumes is not established. The "three empty waits" ambiguity (WORKER-CONTRACT.md:110) is real; the card resolves it as "not an empty wait" without evidence.
- Inputs: all supplied; no input_absent entries.
