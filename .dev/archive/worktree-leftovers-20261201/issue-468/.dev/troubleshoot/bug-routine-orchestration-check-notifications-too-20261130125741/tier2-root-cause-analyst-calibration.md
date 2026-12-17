# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T13:08:31Z
(Persisted by the parent from the confidence-calibrator's returned report.)

Declared on the card: claim_class `mixed` (runtime_behavior + doc_contract), evidence_class `source_static` plus `log_evidence`, verdict_direction AFFIRM (narrowed); no misdeclaration.

## Per-dimension scores

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Evidence grounding | 0.5 | Every Orca and contract citation spot-checked matched. The causal attribution is inferred: heartbeat arrival under armed waits is unobserved; the transcript claims (13857fc3 line 1009, 0 matches in the c70ac6da folder) were not re-read; the runs-table capture refutes the structured-lane confound only for runs stored up to 2026-11-26T18:38 and there is no session-to-run mapping; the c70ac6da window (2026-11-27) lies after the store ends. |
| Runtime check | 0.5 | `mixed` takes the minimum: runtime_behavior with log_evidence 0.5; doc_contract with source_static 0.5. No executed reproducer; the probe was inert text; the parent's DB capture is a lane-fact query, not a reproducer. |
| Symptom coverage | 0.5 | Explains the pointer prompts (139 without an armed wait, 0 in 360 with one); does not address heartbeats (58-62% of stored messages; the card leaves coalescing out); the store holds 2 heartbeats for the reference run against 139 prompts (77 held-form) and the card does not account for this. |
| Reproducibility fit | 0.0 | No reproducer; session- and environment-dependent (different projects and dates, worker counts unknown); the card calls the correlation uncontrolled. |
| Fix directness | 0.5 | One sentence in WORKER-CONTRACT.md after line 111 plus a test pin: right place and small; a policy sentence, and the card's own first risk is that it changes nothing if heartbeats never arrived during the waits. |
| Domain coherence | 0.5 | Card self-scored 1.0; the cause spans the Orca producer (outside this repo) and the consumer contract text; the tasklist lists both as `failing_component`; the fix adds a test. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.42 | 2.5/6 = 0.4167 |
| gate_M1: evidence_grounding + 0.30 | 0.80 | |
| gate_M2: runtime_check + 0.30 | 0.80 | |
| gated_min | 0.42 | the mean is binding |
| verdict_cap | 0.84 | M3a applies (mixed claim with runtime_behavior, runtime_check < 1.0, AFFIRM); not binding |
| **calibrated** | 0.42 | no structural cap fired |
| spot_check_unverifiable | none | |
| structural_flags | C3 `control_unproven` (no score change) | |

## Confidence

- Self-reported (in card): 0.50 (not used as input)
- **Calibrated (this report)**: 0.42
- Formula applied: min(0.42, 0.80, 0.80) = 0.42; the 0.84 AFFIRM cap does not bind; C3 changes no dimension.
- Delta: -0.08 (Domain coherence 0.5 where the card gave 1.0). The new observation narrows the lane question but moves no dimension; the causal link between armed waits and the 0 pointers still rests on an uncontrolled four-session comparison.

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: low_confidence
- **Rubric rule fired**: rule 3, confidence < 0.85. Also matching: multi_domain (Domain coherence 0.5), not_reproducible (Reproducibility 0.0); `source_only_dynamic_claim` does not fire (runtime_check is 0.5). Tier 2 card: the orchestrator decides what ESCALATE means past this tier.
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline carries no definite enum token (Cause class "Other"); calibrated 0.42 is below 0.50 but the recommendation is ESCALATE on rubric rule 3 anyway |
| C2 | no | none | none | exclusions cite file:line for the gate (mailbox-notification-coordinator.ts:56-70; structured-mailbox-pointer-delivery.ts:152-157) |
| C3 | yes | control_unproven | Symptom coverage capped at 0.5 (already 0.5) | the no-armed-wait session 13857fc3 and the reference run serve as the contrast arm; no `CONTROL-PROOF: yes: <file:line>` in the card or execution-locus.md |
| C3b | no | none | none | card line 11 `runs-in=...` matches execution-locus.md:8 |
| C4 | no | none | none | the card's discriminator maps true and false to A and B and states the equal-prediction case; tasklist Task 1 links M1 and M2 with verification and rollback |
| C5 | no | none | none | card Timestamp 13:07:09Z not later than card_mtime 13:07:29Z + 5 min, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold or bracket in the headline ("0-in-360" is an observed count); bracket not triggered |
| C7 | no | none | none | no environment property named as the cause; the running-build mismatch appears only as a risk |
| C8 | no | none | none | rows 1, 3, 7 and 8 exist with a non-empty Status |

## Notes

- Citations verified by Read: mailbox-notification-coordinator.ts:33-38 and :56-70; structured-mailbox-pointer-delivery.ts:152-157 and :335-343; mailbox-pointer-eligibility.ts:43-51; structured-session-mail-target.ts:33-36; terminal-pane-mail-routing.ts:232-234 and :258-272; structured-mail-source.ts:66-71 and :72-77; WORKER-CONTRACT.md:104, :107, :108 (line 111 is the per-type bullet, so inserting after it is a valid location).
- Not re-verified: the transcript claims (13857fc3 line 1009; 0 matches in the IronOrca folder); WORKER-CONTRACT.md:214; the test file pins; all Orca citations are from commit dc57b3d6e8 and the running build is unverified.
- Pre-registered discriminator: the probe result in tier1-observation.md (all 65 runs "not structured-lane"; the reference run reads handle present, session absent) matches the card's "reference reads false". Hypothesis B is refuted for runs up to 2026-11-26T18:38; it stays unobserved for c70ac6da (from 2026-11-27); the parking risk (`retain`) is not excluded.
- Unexplained mismatch: the reference run has 2 stored heartbeats but the session saw 139 prompts, 77 of them held-form; the card does not account for this; it may point to unacked-batch replay rather than the no-armed-wait gap.
- Inputs: none absent; no assertion skipped.
