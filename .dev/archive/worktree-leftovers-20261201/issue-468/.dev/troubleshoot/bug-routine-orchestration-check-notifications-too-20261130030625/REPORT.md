# Troubleshoot Report

**Target**: Routine orchestration check notifications are too frequent and noisy: heartbeat-only deliveries are not coalesced and no outstanding-decision ledger exists (issue 468; scope src/superclaude/core/WORKER-CONTRACT.md)
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.30 (calibrated, cause cards; the contract-gap and testability card calibrated 0.50)
**Status**: partial
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false (the pointer frequency is not documented behavior; the DONE / NEXT part of the noise is the documented behavior of the pragmatic output style, see Diagnosis)
**Doc context card**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/doc-context.md
**Duration**: 985
**Date**: 2026-11-30T03:22:50Z

---

## Summary

No unique cause of the frequency is established: the Orca source suggests the "You have N orchestration message(s)" prompt is written for message types that no armed wait lists, and the saved coordinator transcripts show many such prompts in a session with no armed wait, but the key comparison (a prompt while an all-nine-type wait is armed) is unobserved and the heartbeat share of the prompts was not counted. What is established from source is a gap in the repo: the worker contract has no rule for a heartbeat-only batch or for keeping the wait armed, a local script contradicts the contract, and the pragmatic output style forces a DONE / NEXT table on every reply with no coordinator exemption. The next discriminating step is to run rows M1 and M2 of the diagnosability tasklist over a coordinator transcript.

## Documentation Context

- **Relevant refs**: CHANGELOG.md (WC-16 entry), docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (currency unknown), .dev/brainstorms/20261107-190223-orchestrator-v2-worker-liveness/adversarial/merged-output.md (stale brainstorm)
- **Documented behavior**: the coordinator waits on all nine types including heartbeat; a delivery is the whole FIFO batch; one run-notes line per message ID is written before `--ack`; unknown types are shown to the person.
- **Restrictions honored**: heartbeat stays in the wake set; persist-before-ack; no silent ack of unknown types.
- **Restrictions overridden**: None by the contract proposal; the pragmatic-style exemption (F2) would reverse a stated design line (pragmatic.md:25) and needs the person's decision.
- **Card path**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/doc-context.md

## Diagnosability Context

**Verdict**: insufficient
**Complexity classification**: trivial (score 0; soft-warn, no hard stop)
**Captured-bytes (failing run)**: n/a

The producer path records nothing about pointer delivery (three silent catch blocks, no counter), so the 50 percent target had no baseline in the producer; a partial baseline was taken from saved coordinator transcripts at Wave 5 (see Evidence item 14). The consequence for confidence: every hypothesis rests on source reading of an older Orca snapshot plus counts from one coordinator session. Rows M1 and M2 of the tasklist are the actionable next step.

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: UNDETERMINED — producer menu unavailable (the code that writes the prompt is in Orca, outside this repo, so no producer rows exist)

**Cause class**: Other (cross-component contract gap: consumer rule missing, producer outside this repo)

**Falsifiers**:
- Core M1: partially observed (139 pointer prompts, 77 of them the held form, in coordinator session 13857fc3 with no armed wait; heartbeat share per prompt not counted); predictions: heartbeat-only batches dominate (true) or worker_done/question/status batches dominate (false); outcomes consistent / refuted / inconclusive (empty transcript = unobserved); missing observation: the heartbeat-only share of the batches behind each prompt.
- Core M2: pending; predictions: no pointer falls inside an armed all-nine wait (claim holds) or at least one does (claim refuted); outcomes no overlap = consistent, any overlap = refuted, no armed wait in the transcript = inconclusive; missing observation: a coordinator transcript with long armed all-nine waits (the only one found, session 2ef80283, holds one wait and 0 prompts).

**Detailed explanation**: Static facts, read from source: the Orca function that handles an arriving message resolves a waiter that lists the message type and writes no prompt, and only when no waiter lists the type does it queue the prompt (Evidence items 5 to 7); a live heartbeat is recorded and left unread, so each one is eligible to be announced (items 9, 10); the contract's wait lists all nine types (item 1) but nothing in the contract says the wait must stay armed or how to handle a heartbeat-only batch (items 2, 3, 4); a local script waits on only three types and acks heartbeat-only deliveries without a run-notes line (item 11); the pragmatic style requires a DONE / NEXT table in every reply and exempts only the `/sc:sweep` summary (item 12). Observed: the saved coordinator session with 139 prompts used only polling commands, with no armed wait (item 14). These are consistent with the pointer text coming from the gap between waits, but no run has shown a prompt appearing or not appearing under an armed all-nine wait, and the Orca source is an older snapshot (commit dc57b3d6e8, 2026-10-27) whose match with the running build is unverified. The per-heartbeat wake under an armed all-nine wait is by design and no wording change reduces it.

## Evidence

1. `src/superclaude/core/WORKER-CONTRACT.md:104` — `orca orchestration check --wait --types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000`
2. `src/superclaude/core/WORKER-CONTRACT.md:106` — "`--types` only decides when a waiter wakes. A returned Delivery is the whole FIFO batch, replayed until `--ack`"; `src/superclaude/core/WORKER-CONTRACT.md:107` — one run-notes line per message ID before `--ack`, and "If the notes write fails, the batch is not acked."
3. `src/superclaude/core/WORKER-CONTRACT.md:108` — "An unknown type puts its sender in S11 and is shown to the person, never silently acked."; `src/superclaude/core/WORKER-CONTRACT.md:111` — "`heartbeat` updates the worker's heartbeat record and is never a stall proof".
4. `src/superclaude/core/WORKER-CONTRACT.md:102-111` contains no rule that the wait must stay armed and no rule for a heartbeat-only batch (absence over the read range).
5. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:64` — `if (consumers.length === 0) {` followed at line 69 by `queueMicrotask(() => this.deps.deliverForHandle(mailboxHandle, reservedTypes))`; lines 72-74 resolve the covering waiters instead.
6. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-eligibility.ts:46` — `const excludedTypes = new Set(input.reservedTypes)`; lines 47-51 add every type in each waiter's `typeFilter`; lines 43-45 return nothing when an unfiltered waiter exists.
7. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-delivery.ts:92` — `const waiters = this.deps.getMessageWaiters(mailboxHandle)` followed at line 93 by `if (hasUnfilteredOrchestrationWaiter(waiters)) {` and a `return` at line 94.
8. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/formatter.ts:124` — ``return `\nYou have ${count} orchestration ${noun}. Run \`${cliCommand} orchestration check${runFlag}\`.\n` ``; line 122 is the held form "after delivery ... which you have not acknowledged".
9. `/home/coder/workspaces/IronOrca/src/main/runtime/rpc/methods/orchestration/messaging/send-point-to-point.ts:132` — `return recordReceiptForPostCommitNudge(recordMutationReceipt, receipt, () =>` followed at line 133 by `runtime.notifyMessageArrived(msg.to_handle, msg.type)`.
10. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/lifecycle-reconciliation.ts:145` — `if (!dispatch || dispatch.status !== 'dispatched') {` then line 147 `db.markAsReadAndDelivered([msg.id])`; line 161 `db.recordHeartbeat(dispatchId, msg.created_at)` for a live heartbeat, left unread.
11. `.dev/codegraph-migration/orchestration/wait-actionable.sh:8` — `--types "worker_done,escalation,question"`; line 14 logs `select(.type != "heartbeat")` only; lines 17-18 ack heartbeat-only deliveries with no run-notes line.
12. `src/superclaude/output-styles/pragmatic.md:22` — "EVERY response includes a DONE / NEXT table."; `src/superclaude/output-styles/pragmatic.md:25` — "There is no general exemption for coordinators, for other skills or for file output."
13. `tests/skills/test_worker_contract.py:206` — the pinned nine-type wait string; lines 207-209 pin the FIFO sentence, the run-notes sentence and the three-empty-waits sentence.
14. Captured counts (read-only `jq` counts over saved coordinator transcripts, provenance in `.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/tier1-observation.md`, section "Captured coordinator-session counts"): session 13857fc3, 2026-11-23T22:45Z to 2026-11-25T01:01Z, 139 pointer prompts (77 held form), peak 44 in the hour 2026-11-23T23, no command with `--wait` or `--types`.
15. `/home/coder/workspaces/IronOrca/src/shared/orchestration-heartbeat.ts:10` — `ORCHESTRATION_HEARTBEAT_INTERVAL_MINUTES = 5`; lines 11-12 give the 1 and 60 minute bounds; `/home/coder/workspaces/IronOrca/src/shared/default-global-settings.ts:155` and `:156` hold the defaults.
16. `src/superclaude/core/WORKER-CONTRACT.md:115` — "Deadline W is `max(10 min, 2 x the observed median heartbeat interval)`"; `src/superclaude/core/WORKER-CONTRACT.md:117` — "a named state or an L5 report by 15 minutes after the last semantic change".

## Proposed Fix

No causal fix established. Next discriminating observation: run M1 and M2 (diagnosability tasklist) over a coordinator transcript that includes long armed all-nine waits.

Conditional proposal (a proposal only, valid if M2 comes back consistent; not a causal remediation and not for TFEP): in `src/superclaude/core/WORKER-CONTRACT.md` add (a) a rule that the all-nine wait is re-armed immediately after every ack or timeout and no narrower wait replaces it; (b) a heartbeat-only batch rule (decided from each message's `type`; update the heartbeat record, one run-notes line per message ID, ack, re-arm, no sweep, no printed output; any other type makes the batch ordinary; a heartbeat-only delivery is not an empty wait); then `make sync-dev`; pin the new wording beside the five existing `liveness-wait` strings in `tests/skills/test_worker_contract.py` without editing them; retire or repair `.dev/codegraph-migration/orchestration/wait-actionable.sh`. Out of this proposal and each needing a decision from the person: the coordinator exemption in `src/superclaude/output-styles/pragmatic.md` (conflicts with line 25), a longer Orca heartbeat interval (the architect card's ceiling of about 7 minutes is arithmetic only), any Orca-side coalescing, and the decision ledger (a separate feature).

**Files to change** (conditional): `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`, `.dev/codegraph-migration/orchestration/wait-actionable.sh`.

**Test to verify**: `uv run pytest tests/skills/test_worker_contract.py -v` should pass with the new pins; `make verify-sync`. Batching, FIFO replay, timeout and prompt-delivery behaviour cannot be regression-tested in this repo today because no repo code runs the wait.

**Apply with**: not offered (status partial). Re-run `/sc:troubleshoot ... --fix` after M1 and M2 are observed.

## Alternative Fixes Considered

- **F2 — add a coordinator exemption to the DONE / NEXT rule in pragmatic.md** (from system-architect). Not chosen: it conflicts with `src/superclaude/output-styles/pragmatic.md:25` and affects every session using the style; needs the person's decision.
- **F3 — raise the Orca heartbeat interval or coalesce heartbeats in Orca** (from system-architect, root-cause-analyst). Not chosen: outside this repo; an interval alone gives about a 20 to 40 percent cut and the 7 minute ceiling is arithmetic, not measured.
- **F4 — build the decision ledger here** (from system-architect, root-cause-analyst). Not chosen: a separate feature; no existing store was found by name.

## Risk + Rollback

- **Likelihood of regression**: low in the contract text; medium that the wording does not change coordinator behaviour (the per-heartbeat wake under an all-nine wait is by design).
- **Test coverage of the changed code**: partial. Only the wording can be pinned in this repo.
- **Rollback**: `git revert` of the contract and test edits.

## Follow-up tasks

- Record the baseline pointer rate and heartbeat-only share (M1) before changing anything. Suggested type: observability.
- Open or link the decision-ledger feature (issues 716-718 line of work). Suggested type: docs.
- Decide whether the pragmatic style gets a routine-batch exemption. Suggested type: docs.

## Grounding Gaps

- The Orca source read is commit dc57b3d6e8 (2026-10-27); the running build is unverified.
- `mailbox-pointer-stage`, `deliverPendingMessagesForHandle`, `getUndeliveredUnreadMessages` and `stageMailboxPointerEnter` were not read.
- The heartbeat share of the batches behind each prompt was not counted; only one coordinator session has many prompts, and only one has an armed all-nine wait.
- The 2026-11-24 issue comment, the web-03 finding context and the coordinator's actual output style were not read; a ledger store under another name may exist.
- Whether git tracks `wait-actionable.sh`, and whether a plugin mirror test covers the contract, are unverified.
- The codegraph index was not fresh and was not used.
- Producer-menu citation check skipped (producers.md is empty by construction).
- Validator assertion A5 (`consensus_on_unobserved`, contributes partial): the one fix set is consensus across four cards, but every card rests on source-static evidence with a runtime component, so the shared mechanism was not observed in a controlled run; the Proposed Fix stays conditional on M2.
- Evidence item 10: that a live heartbeat stays unread is read from the absence of a mark-read call in that branch, not from a quoted line.
- Evidence item 14 was checked by the validator against the observation file only; the transcripts were not re-read by it.

## Next Steps

- Run row M1 of the diagnosability tasklist: count the heartbeat-only batches behind each prompt in one coordinator transcript; preregistered outcomes: heartbeat-only batches dominate = consistent, other types dominate = refuted, no usable transcript = inconclusive. Pending reason: the split was not counted.
- Run row M2: check whether any prompt falls inside an armed all-nine wait; no overlap = consistent, any overlap = refuted, no armed wait = inconclusive. Pending reason: one transcript with one armed wait only.
- Linked enabling task (Task 1): record the M1 baseline and window in the coordinator run notes. Verification: count and window written; rollback: delete the note.
- After M1 and M2: re-run `/sc:troubleshoot "<same description>" --fix --scope src/superclaude/core/WORKER-CONTRACT.md` to enter the remediation chain; until then apply nothing.

## Audit

- **Hypothesis cards**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md, tier2-system-architect-hypothesis.md
- **Adversarial artifacts** (Tier 2 only): Not invoked — consensus on the one fix (candidate-fixes.md)
- **Self-review** (Tier 2 only): Not run (no adversarial merge to review)
- **Task file** (Tier 3 only): none
- **Audit log**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/audit.log

## Pipeline Hardening Closure

Pipeline hardening not applicable: HC0 boundary scan, one row per trigger boundary — CLI/subprocess: not an escape, the `orca` CLI is only called by prose instructions; file/stdin/prompt delivery: the pointer is a prompt written by Orca, but no generated artifact is parsed and no defect escaped a gate; generated-artifact parser: none; gate/severity/status enum: none; duplicated evaluator: none; persisted/resume state: the ack and replay rule is read, not changed; review/audit selector: none; sibling pipeline: none; prior-escape unmask: none. The finding is a frequency and wording gap in a prose contract, not a pipeline escape.
