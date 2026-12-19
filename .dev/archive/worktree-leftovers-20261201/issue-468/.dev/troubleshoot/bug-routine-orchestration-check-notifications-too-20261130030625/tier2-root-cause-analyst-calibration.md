# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T03:15:42Z
(Persisted by the parent from the confidence-calibrator's returned report.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every Orca citation read and matches: mailbox-notification-coordinator.ts:56-74, mailbox-pointer-eligibility.ts:43-58, mailbox-pointer-delivery.ts:42, formatter.ts:111-125, role-mailbox-delivery.ts:48-57 / 59-73, lifecycle-reconciliation.ts:144-149 / 161, send-point-to-point.ts:132-134, WORKER-CONTRACT.md:104-106; also i339_txt.tsv:944 and wait-actionable.sh lines 8, 12-19. The code path exhibits the claimed mechanism. |
| Runtime check | 0.0 | `claim_class: mixed`, `evidence_class: source_static`: min(runtime_behavior/source_static = 0.0, doc_contract/source_static = 0.5) = 0.0. No executed reproducer, no captured output, no named test. |
| Symptom coverage | 0.5 | Explains the pointer text and the held form, not the DONE/NEXT volume (assigned to H-b without evidence). Never shows the issue's coordinator used a narrow wait; the all-nine wait is already the contract's prescribed wait (WORKER-CONTRACT.md:102-104), so the cause depends on an unproven deviation. |
| Reproducibility fit | 0.0 | Timing and environment dependent (pane idle state, which waiter is armed, unverified running Orca build); no reproducer, no coordinator transcript; M1 pending; transcript hits are worker sessions. |
| Fix directness | 0.5 | Right area (contract wording, a pinned test, retiring a script) but a consumer-side mitigation; the card admits it does not halve wakes; coalescing heartbeats needs a producer change outside this repo. |
| Domain coherence | 0.5 | Cause spans the Orca runtime producer and the coordinator-session consumer contract (execution-locus.md: SAME-ENV no); the fix touches doc, script and test. Card self-score 1.0 too generous. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.42 | (1.0+0.0+0.5+0.0+0.5+0.5)/6 = 0.4167; no C-rule adjusted a dimension |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.30 | binds |
| gated_min | 0.30 | min(0.42, 1.30, 0.30) |
| verdict_cap | 0.84 (AFFIRM) | `mixed` treated as including runtime_behavior with runtime_check < 1.0; not binding |
| **calibrated** | 0.30 | final |
| spot_check_unverifiable | none | |
| structural_flags | none | |

## Confidence

- Self-reported (in card): 0.55 (not used as input)
- **Calibrated (this report)**: 0.30
- Formula applied: min(0.42, 1.30, 0.30) = 0.30. No C-rule adjusted a dimension; the 0.84 AFFIRM cap is not binding; no structural cap fired.
- Delta: -0.25. The card's own Runtime check of 0.0 already caps the composite at 0.30; its Domain coherence of 1.0 is too generous.

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: low_confidence
- **Rubric rule fired**: rule 3, confidence < 0.85. Other signals also fire but rank lower: multi_domain, not_reproducible, source_only_dynamic_claim.
- **Execution restriction**: none. This is a tier-2 card; the orchestrator decides what ESCALATE means at the top tier. No `split_pending` context was supplied.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline is a mechanism statement and names no definite enum token (card line 1) |
| C2 | no | none | none | card excludes mechanisms, not enum tokens; `mailbox-pointer-resume` dismissed without a file:line (see Notes) but is not an enum |
| C3 | no | none | none | no control arm cited; reference-context "n/a (first instrumented run)"; execution-locus.md supplied |
| C3b | no | none | none | `runs-in=Orca runtime (producer) / coordinator session (consumer of the pointer)` in card and execution-locus.md:8 |
| C4 | no | none | none | card preregisters covered=true / covered=false outcomes; tasklist M1 and Task 1 have predictions, verification, rollback |
| C5 | no | none | none | card Timestamp 2026-11-30T03:15:02Z not later than card_mtime 03:15:27Z + 5 min, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold or bracket asserted; bracket not triggered |
| C7 | no | none | none | card only hedges the running Orca build as UNVERIFIED; a fired C7 would cap at 0.5, no effect on 0.30 |
| C8 | no | none | none | card cites behaviour-definition rows 1-6; all six exist with non-empty Status |

## Notes

- Every card citation checked matches the real files; no mismatches.
- Transcript attribution: i339_txt.tsv:944 is a held-form pointer user turn dated 2026-11-08; the tasklist says the i339 and bmad extracts are worker sessions, not a coordinator. The card's "the coordinator made a consuming check" is inferred; the line does not show which waiter was armed (the card's own falsifier).
- `mailbox-pointer-resume` dismissed as "not a steady-state emitter" with no file:line. mailbox-pointer-delivery.ts:96-112 shows the resume call sits inside `deliver()` after the unfiltered-waiter return at 92-95, so it is probably gated the same way; the card does not say that.
- Card's Grounding Gaps admit not reading `deliverPendingMessagesForHandle`, `getUndeliveredUnreadMessages`, `stageMailboxPointerEnter`: the "pointer only when no waiter covers the type" claim rests on partial reading of the delivery lanes.
- Fix items are proposals, not yet in the repo. Not read: bracket.md, the running Orca build. Inputs: none absent, no assertion skipped.
