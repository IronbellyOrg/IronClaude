# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-11-30T13:02:59Z
(Persisted by the parent from the confidence-calibrator's returned report.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every cited Orca line range read and matches: mailbox-pointer-eligibility.ts:43-45, 46-51, 54-58, 63-83; mailbox-notification-coordinator.ts:56-70; send-point-to-point.ts:107-135; formatter.ts:121-124; role-mailbox-delivery.ts:48-73; lifecycle-reconciliation.ts:144-149,161; WORKER-CONTRACT.md:104,107,108; test pins at tests/skills/test_worker_contract.py:206 and :208. Reservations (carried by other dimensions): the attribution of the 139 prompts to the coverage gap is inferred; the running Orca build is unverified. |
| Runtime check | 0.5 | `claim_class: mixed`, `evidence_class: log_evidence` plus `source_static`. Cross-tab: runtime_behavior x log_evidence = 0.5; doc_contract x log_evidence = 1.0 (x source_static = 0.5); mixed takes the minimum = 0.5. No reproducer run; the 0-in-360 versus 139 comparison is transcript counting with no controlled run. |
| Symptom coverage | 0.5 | Explains pointer prompts under the coverage gap; wakes and printed output unexplained or unmeasured (the card says so); per-prompt heartbeat-only share (M1) unobserved. |
| Reproducibility fit | 0.5 | Source mechanism is deterministic (pointer or none depends on whether a covering waiter is armed); no reproducer attempted; run-site unobservable; not described as intermittent. The card self-scores 0.0, which its own text does not support. |
| Fix directness | 0.5 | Right place (WORKER-CONTRACT.md near lines 102-117 plus the test pin); Clause B needs the person's decision because pragmatic.md gives coordinators no exemption; the card admits the fix may be cosmetic if the real noise is the per-heartbeat wake. |
| Domain coherence | 0.5 | Consumer contract (doc and test) in this repo; producer pointer path in Orca outside it; two related domains. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0+0.5+0.5+0.5+0.5+0.5)/6 = 0.583 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding against the mean |
| gated_min | 0.58 | the mean binds |
| verdict_cap | 0.84 | M3a applies (runtime_behavior component, runtime_check < 1.0, AFFIRM); not binding at 0.58 |
| **calibrated** | 0.50 | C7 cap 0.5 applied after the formula (0.58 to 0.50) |
| spot_check_unverifiable | none | |
| structural_flags | C3 `control_unproven`, C7 `uncited` | C3: Symptom coverage <= 0.5, no change. C7: calibrated <= 0.5, binding. |

## Confidence

- Self-reported (in card): 0.50 (not used as input)
- **Calibrated (this report)**: 0.50
- Formula applied: min(0.58, 1.30, 0.80) = 0.58; verdict cap not binding; C7 cap 0.5 gives 0.50. C1 does not fire (0.50 is not below 0.50; no enum token).
- Delta: 0.00 against the self-report (before the C7 cap +0.08).

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: low_confidence
- **Rubric rule fired**: confidence < 0.85; multi_domain (Domain coherence 0.5) also meets its signal; `low_confidence` first.
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline has no enum token; 0.50 is not below 0.50 |
| C2 | no | none | none | the only exclusion ("Pointer production is unconditional") is a hypothesis, not an enum exit |
| C3 | yes | control_unproven | Symptom coverage <= 0.5 (already 0.5) | the 360 armed-wait sessions serve as a comparison arm; no `CONTROL-PROOF: yes: <file:line>` in the card or execution-locus.md |
| C3b | no | none | none | card line 11 `runs-in=...` matches execution-locus.md:8 |
| C4 | no | none | none | M1 and M2 carry value-if-true, value-if-false and a mapping; Task 1 links them with verification and rollback |
| C5 | no | none | none | Timestamp 13:02:41Z not later than card_mtime 13:02:56Z + 5 min, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold or bracket in the headline; bracket not triggered |
| C7 | yes | uncited | calibrated <= 0.5 (binding: 0.58 to 0.50) | card names an environment property ("a longer heartbeat interval (an Orca setting, 1-60 min)") with no 2x2 row and no source; judgement call: if C7 is read as limited to other property kinds the score is 0.58 and the verdict does not change |
| C8 | no | none | none | rows 1-6 cited and present with non-empty Status |

## Notes

- Provenance of the counts is recorded in tier1-observation.md (session id, UTC window, arm, armed-wait count, prompt count, source directory; store counts with source, tool, date range and row count). Gaps: the literal `jq` command text is not recorded, so the counts cannot be re-run from the file alone; retention of the store is unchecked.
- "About 49 hours" did not reconcile with the recorded window. Parent correction: the first prompt is 2026-11-23T22:45:57Z and the last 2026-11-25T01:01:37Z (about 26 hours); the session's whole window is about 66 hours. The corrected baseline is "139 prompts in about 26 hours between the first and last prompt".
- Slight overstatement: send-point-to-point.ts:107-135 "notifies on every heartbeat" holds for live and rejected heartbeats only; lines 110-116 return without notifying for a `suppressed` heartbeat (inactive dispatch).
- `pragmatic.md:22-25` citation not read by the calibrator (path not supplied).
- Mechanism check: an all-nine typed waiter is not an "unfiltered waiter"; suppression comes from the `consumers.length === 0` branch at mailbox-notification-coordinator.ts:64-71 and the release check at mailbox-pointer-eligibility.ts:74-76.
- Inputs: none absent; no assertion skipped. A-rules not evaluated here.
