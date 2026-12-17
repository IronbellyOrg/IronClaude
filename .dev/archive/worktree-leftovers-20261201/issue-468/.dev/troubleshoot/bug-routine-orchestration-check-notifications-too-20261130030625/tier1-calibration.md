# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-11-30T03:12:09Z
(Persisted by the parent from the confidence-calibrator's returned report.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 0.5 | Every cited `file:line` verified on Read. They show a typed waiter suppresses the pointer and that the gap exists in the contract; they do not show the symptom happening. The card marks as "Inferred, not read" that pointers fire in the coordinator's idle gaps, and did not read `mailbox-pointer-stage` or `reconcileLifecycleMessage`. Older Orca snapshot; running build UNVERIFIED. |
| Runtime check | 0.0 | Card declares `claim_class: mixed` (runtime_behavior + doc_contract), `evidence_class: source_static`. Cross-tab: runtime_behavior x source_static = 0.0, doc_contract x source_static = 0.5; mixed takes the minimum = 0.0. No executed reproducer, no named test run. |
| Symptom coverage | 0.5 | Explains how the line can be produced for heartbeat-only mail; concedes it does not separate pointer prompts from wake results; an all-types wait waking on every heartbeat is a live alternative; frequency unmeasured. |
| Reproducibility fit | 0.0 | No reproducer; run-site is the Orca runtime, unobservable from here; frequency/timing effect that depends on the running build. |
| Fix directness | 0.5 | Doc-only edit to WORKER-CONTRACT.md near lines 102-111 plus retiring `wait-actionable.sh` and extending the contract test: right area; card admits wording may not change coordinator behaviour and the 50 percent target has no baseline; fix item 3 (decision ledger) is the least grounded. |
| Domain coherence | 0.5 | Cross-component contract gap: contract doc, shell script, tests, plus Orca producer behaviour = two related domains (card's self-score of 1.0 overstates). |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.33 | (0.5+0.0+0.5+0.0+0.5+0.5)/6 = 2.0/6 |
| gate_M1: evidence_grounding + 0.30 | 0.80 | |
| gate_M2: runtime_check + 0.30 | 0.30 | |
| gated_min | 0.30 | min(0.33, 0.80, 0.30) |
| verdict_cap | none (0.84, not binding) | class is `mixed`; 0.30 already lower |
| **calibrated** | 0.30 | no structural cap fired |
| spot_check_unverifiable | none | all citations were local files |
| structural_flags | none | C1-C8 and C3b evaluated; none fired |

## Confidence

- Self-reported (in card): 0.50 (not used as input)
- **Calibrated (this report)**: 0.30
- Formula applied: min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30) = min(0.33, 0.80, 0.30) = 0.30. No verdict-direction cap bound; no structural cap fired.
- Delta: -0.20.

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: low_confidence
- **Rubric rule fired**: Escalation decision rule 3, confidence < 0.85. Rules 1 and 2 do not apply (`--no-escalate` false, depth standard). Also holding: not_reproducible (Reproducibility 0.0), multi_domain (Domain coherence 0.5), source_only_dynamic_claim if the runtime half is read as runtime_behavior. First match: low_confidence.
- **Execution restriction**: none (C1 did not fire).

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline names a mechanism, not a definite enum token; no enum candidate set supplied |
| C2 | no | none | none | alternatives are not an enumerated exit set; first alternative dismissed as "unsupported" without a citation (borderline); Runtime check already 0.0 |
| C3 | no | none | none | no control arm cited; execution-locus.md supplied |
| C3b | no | none | none | execution-locus.md declares `runs-in=Orca runtime (producer) / coordinator session (consumer of the pointer)` |
| C4 | no | none | none | diagnosability-tasklist.md M1 has value-if-true/false and a mapping; Task 1 links M1 with verification and rollback |
| C5 | no | none | none | card Timestamp 2026-11-30T03:11:50Z not later than card_mtime 03:12:05Z + 5 min, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold or bracket asserted; bracket not triggered |
| C7 | no | none | none | environment properties flagged UNVERIFIED, not asserted; behaviour-definition rows 1 and 2 cited |
| C8 | no | none | none | behaviour-definitions.md rows 1 and 2 have non-empty Status; both cited by the card |

## Notes

- Citations verified by Read: mailbox-pointer-eligibility.ts:43-60 (also seeds `excludedTypes` from `reservedTypes` and excludes IDs held in an unacked delivery, not mentioned by the card); mailbox-pointer-delivery.ts:42, 92-95, 113-118 (further gates not cited: `isAgentSettledForDelivery` line 71, flight and watermark parking 75-90, `leaf.writable` line 119); send-point-to-point.ts:107-135 (lines 110-116 show `reconcileLifecycleMessage` can return `suppressed` and send no nudge, which could remove some heartbeats from the pointer population); WORKER-CONTRACT.md:104, 106, 107, 108, 111, 113; wait-actionable.sh:8, 14, 17-18 (lines 17-18 conflict with contract lines 104 and 107). No citation mismatches.
- Missing evidence: no executed reproducer, no run-site observation; the producer logs nothing, so frequency cannot be measured today. Tasklist Task 1 (baseline from a coordinator transcript) is the discriminating evidence that would raise confidence. M1 pending.
- Inputs: all supplied; no input_absent entries.
