# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T13:08:31Z
(Persisted by the parent from the confidence-calibrator's returned report.)

## Citation spot-check

Every cited range matched on a fresh Read: WORKER-CONTRACT.md:104, :108, :111, :113-117; pragmatic.md:22 and :25; IronOrca orchestration-heartbeat.ts:5-12,21-30 (integer 1-60, default 5, out-of-range falls back to 5; line 1 renderer-only); mailbox-notification-coordinator.ts:33-38, :54-70, :72-74; terminal-pane-mail-routing.ts:232-234 and :257-264; tests/skills/test_worker_contract.py:206. Baseline numbers (0 prompts in 360 armed waits = 249 + 110 + 1; 139 prompts in 26 hours) match diagnosability-tasklist.md M1, M2 and Task 1; tier1-observation.md was not opened. The absence claim ("no rule to re-arm after every return") is confirmed for WORKER-CONTRACT.md lines 95-208 only (the closest rule is line 110, `worker-list` after three empty waits); lines 1-94 were not read.

## Interval arithmetic (WORKER-CONTRACT.md:115-117)

- Formula: W = `max(10 min, 2 x the observed median heartbeat interval)`, or the worker's declared `expect_silence_min`, capped at 45 minutes (the card omits the `expect_silence_min` alternative; no effect on the interval arithmetic). L5 mark: "a named state or an L5 report by 15 minutes after the last semantic change" (:117; repeated in S0, S2, S3 rows at :121-124).
- Integer ceiling of 22: correct (2 x 22 = 44 under the cap; 2 x 23 = 46 capped to 45; real boundary 22.5; the setting is an integer). W tracks 2 x interval only for intervals of 5 to 22; below 5 the 10-minute floor applies.
- "At 8 minutes or more, fewer than two heartbeats fit before the 15-minute mark": correct as a worst-case guarantee, overstated if read literally. Two heartbeats are guaranteed inside 15 minutes only when 2 x interval is 15 or less (7 minutes or less); at 8 minutes or more the guarantee is lost, though a favourable phase can still land two. "May send none at 15 minutes or more" is correct.
- Run 1's "about 7 minutes" ceiling coincides numerically with this boundary for integer intervals (W below 15 means interval 7 or less); the card's distinction of quantities is true but the two ceilings are the same number.
- Heartbeats are never a stall proof (:111), so the 15-minute mark does not break.

## Per-dimension scores

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Evidence grounding | 1.0 | All 12 cited ranges verified verbatim. The version gap (Orca checkout dc57b3d6e8; running build UNVERIFIED) is a runtime-fidelity limit scored under Runtime check. Card self-scored 0.5. |
| Runtime check | 0.5 | `mixed` takes the lowest component: runtime_behavior with log_evidence 0.5; config_value with source_static inherits Evidence grounding (1.0); doc_contract with source_static 0.5; minimum 0.5. No executed reproducer, no captured output; the log evidence is a cross-session correlation and M2 notes heartbeat arrival under armed waits is unconfirmed. The Channel 2 per-heartbeat-wake sub-claim is source-only (0.0 alone); it did not set the headline score because the central claim rests on the logs. |
| Symptom coverage | 0.5 | Explains the pointer channel; admits an armed wait still gives per-heartbeat wakes; printed DONE / NEXT and the ledger are assigned to other owners. |
| Reproducibility fit | 0.5 | Regular rate (139 prompts in 26 hours; 0 under armed waits) but no reproducer attempted; dependence on whether a waiter is armed when a heartbeat arrives is unobserved. |
| Fix directness | 0.5 | Repo fix small and local (a rule under "The wait" plus a pin at test_worker_contract.py:206); wake coalescing, the interval, the structured lane and any DONE / NEXT exemption sit outside the repo; the card lists a risk of conflict with WC-16. |
| Domain coherence | 0.5 | The card's own cause class spans the repo contract, the Orca producer and the person's settings; self-score 1.0 does not hold. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0+0.5+0.5+0.5+0.5+0.5)/6 = 0.5833 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding |
| gated_min | 0.58 | the mean binds |
| verdict_cap | 0.84 (not binding) | M3a is written for `claim_class: runtime_behavior`; applying it to `mixed` is ambiguous, and the cap is above 0.58 either way |
| **calibrated** | 0.58 | after structural caps: unchanged |
| spot_check_unverifiable | none | |
| structural_flags | `control_unproven` (C3) | no numeric effect (Symptom coverage already 0.5) |

## Confidence

- Self-reported (in card): 0.50 (not used)
- **Calibrated (this report)**: 0.58
- Formula applied: min(0.58, 1.30, 0.80) = 0.58; the 0.84 AFFIRM cap does not bind; C3 leaves Symptom coverage at 0.5; no other structural cap fired.
- Delta: +0.08 (Evidence grounding up, Domain coherence down; they roughly cancel).

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: low_confidence
- **Rubric rule fired**: rule 3, confidence < 0.85. `multi_domain` also matches (Domain coherence 0.5) but is listed after `low_confidence`; `source_only_dynamic_claim` does not fire (Runtime check 0.5); C1 did not fire.
- **Execution restriction**: none; no `split_pending` context.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline has no enum token; calibrated 0.58 is not below 0.50 |
| C2 | no | none | none | the card excludes no enum token; its alternatives are action options |
| C3 | yes | control_unproven | Symptom coverage <= 0.5 (already 0.5) | the card contrasts the no-armed-wait session (139 prompts) with 360 armed waits with no `CONTROL-PROOF: yes: <file:line>`; it says "Correlation, not a controlled run" and the tasklist M2 limits note different projects and dates; fired conservatively |
| C3b | no | none | none | `runs-in=Orca runtime (producer) / coordinator session` known (card line 11; execution-locus.md:8) |
| C4 | no | none | none | the card has no measurement row of its own; tasklist M1 and M2 carry value-if-true, value-if-false and a mapping; Task 1 links them with verification and rollback |
| C5 | no | none | none | card Timestamp 13:06:30Z earlier than card_mtime 13:06:46Z + 5 min, not T00:00:00Z |
| C6 | no | none | none | headline asserts no numeric threshold; the 22-minute and 8-minute figures are in the evidence arithmetic; bracket not triggered |
| C7 | no | none | none | no 2x2 table supplied; environment mentions (Orca checkout age, running build) are UNVERIFIED caveats; the 5-minute default is a source constant; judgement call |
| C8 | no | none | none | rows 1, 2 and 3 exist with non-empty Status; rows 7 and 8 back the structured-lane evidence but are not cited by row (a citation gap, not a missing row) |

## Notes

- Self-score divergence: Evidence grounding (card 0.5) and Domain coherence (card 1.0) were each rescored by 0.5 in opposite directions; Domain coherence 1.0 contradicts the card's own "across components" cause class.
- Cross-tab judgement: Runtime check taken as the minimum over the components using each component's best evidence class; if the Channel 2 wake sub-claim were treated as source-only, Runtime check would drop to 0.0, calibrated would cap at 0.30 and `source_only_dynamic_claim` would fire; the verdict is ESCALATE either way.
- Version gap: the Orca files read are the older checkout (dc57b3d6e8, 2026-10-27); the logged sessions are from 2026-11-23 to 2026-11-25; the running build is unconfirmed.
- Not verified by the calibrator: the "10 minutes meets at most half for wakes" remark (depends on the issue body); the four design docs with "ledger" hits and `default-global-settings.ts` (unread, as the card says); WORKER-CONTRACT.md lines 1-94.
- Inputs: none defaulted, none absent.
