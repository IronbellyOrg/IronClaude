# Troubleshoot Report

**Target**: Routine orchestration check notifications are too frequent and noisy: heartbeat-only deliveries are not coalesced and no outstanding-decision ledger exists (issue 468; scope src/superclaude/core/WORKER-CONTRACT.md; run 2, with the M1/M2 measurements as context)
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.58 (best calibrated card, the system-architect card); the other three cards calibrated 0.50, 0.42 and 0.30
**Status**: partial
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false (the pointer frequency is not documented behavior; the DONE / NEXT part of the noise is the documented behavior of the pragmatic output style, see Diagnosis)
**Doc context card**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/doc-context.md
**Duration**: 1061
**Date**: 2026-11-30T13:15:22Z

---

## Summary

The evidence now supports, but does not establish, this cause: Orca writes the "You have N orchestration message(s)" prompt only while no armed wait lists the arriving message type, and the repo's worker contract never requires the all-types wait to stay armed. 360 armed all-types background waits in three coordinator sessions produced 0 prompts, while one session that only polled with `--peek` and `--ack` produced 139 (in a session window of about 66 hours, 2026-11-23T21:40Z to 2026-11-26T15:52Z); the structured-delivery-lane explanation was tested and ruled out for every run Orca's own store records. It stays partial because the comparison is across different sessions, projects and dates; heartbeat arrival during the armed waits is unconfirmed; and the 139 prompts do not match the 2 heartbeats Orca stored for that session's run. A contract edit can reach pointer prompts but not wakes, which Orca delivers once per heartbeat by design, so "half the frequency" is reachable only for prompts and needs the person to say which noise they mean.

## Documentation Context

- **Relevant refs**: CHANGELOG.md (WC-16 entry), docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (currency unknown), .dev/brainstorms/20261107-190223-orchestrator-v2-worker-liveness/adversarial/merged-output.md (stale brainstorm), docs/designs/issue-pipeline-fu1.md (currency unknown)
- **Documented behavior**: the coordinator waits on all nine types including heartbeat; a delivery is the whole FIFO batch; one run-notes line per message ID is written before `--ack`; unknown types are shown to the person.
- **Restrictions honored**: heartbeat stays in the wake set; persist-before-ack; no silent ack of unknown types; the sweep keeps its own cadence.
- **Restrictions overridden**: None. A DONE / NEXT exemption for coordinators (F2) would reverse pragmatic.md:25 and is left to the person.
- **Card path**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/doc-context.md

## Diagnosability Context

**Verdict**: insufficient
**Complexity classification**: trivial (score 0; soft-warn, no hard stop)
**Captured-bytes (failing run)**: n/a

Orca's pointer path logs nothing (five swallowing catches, no counter) and records no pointer injections, so the pointer rate comes only from saved transcripts. Orca's own message store (7,498 rows) and the transcripts were readable read-only and gave two partial measurements, so the gap is smaller than in the first run. Consequence: every hypothesis rests on correlation plus source reading of an older Orca snapshot. Next step: rows M1 and M2 of the tasklist (M2 observed, M1 partly).

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: SUPPORTED, NOT ESTABLISHED (calibrated confidence 0.58): the prompt is written only while no armed wait covers the arriving type, and the contract lets the coordinator run without an armed wait. This is a mechanism statement, not an enum value, so the producer-row menu is empty by construction (the producer is in Orca, outside this repo).

**Cause class**: Other (cross-component contract gap: consumer rule missing, producer outside this repo)

**Falsifiers**:
- Core M2: observed, consistent (360 armed all-nine waits, 0 prompts; one session with no armed wait, 139 prompts). Predictions: no prompt under an armed wait (claim holds) or at least one (claim refuted); outcomes no overlap = consistent, any overlap = refuted, no armed wait = inconclusive. Missing to distinguish the claim from "no heartbeats arrived during those waits": heartbeat arrival during the armed waits (background-wait output is not stored in the transcripts, and Orca's message table ends 2026-11-26T18:30, before most wait windows).
- Core M1: partly observed. Heartbeats are 62% of all stored messages and 58% in coordinator run mailboxes; the share of prompts that are heartbeat-only is unobserved (Orca does not record pointer injections, and the reference run's stored messages, 2 heartbeats and 1 worker_done, do not reproduce its 139 prompts). Outcome so far: inconclusive for the per-prompt claim.
- Run 2 discriminator (pre-registered by the root-cause card): structured lane or waiter. Observed: no run in the store has `coordinator_handle` null with a session id present (0 of 65), and the reference run reads handle present, session absent. Hypothesis B (structured lane) is refuted for runs up to 2026-11-26T18:38; unobserved for the 2026-11-27 sessions, which lie after the store ends.

**Detailed explanation**: Read from source (Orca commit dc57b3d6e8, 2026-10-27; running build unverified): when a message arrives, Orca resolves any waiter whose type list covers it and writes no prompt; only when none covers it does it queue the prompt, and the prompt is written only while the coordinator is idle (Evidence 6, 7). Both delivery lanes sit behind that same check and build the text with the same function, so the lane cannot suppress or create the prompt (Evidence 8). A live heartbeat is recorded and left unread, and a held batch is replayed, which produces the "not acknowledged" form of the prompt (Evidence 9, 10); 77 of the 139 prompts in the no-wait session are that form. The contract tells the coordinator which wait to run but not to re-arm it after every return, and has no rule for a heartbeat-only batch (Evidence 1-4). Observed: the contrast in Evidence 15. Inferred, not shown: that the 139 prompts came from the gap between waits, rather than only from unacknowledged batches. Not reachable by a contract edit: the per-heartbeat wake under an armed wait (Orca delivers it by design and the contract keeps heartbeat in the wake set), and the DONE / NEXT table, which the pragmatic style requires on every reply (Evidence 12).

## Evidence

1. `src/superclaude/core/WORKER-CONTRACT.md:104` — `orca orchestration check --wait --types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000`
2. `src/superclaude/core/WORKER-CONTRACT.md:106` — "`--types` only decides when a waiter wakes. A returned Delivery is the whole FIFO batch, replayed until `--ack`"; `src/superclaude/core/WORKER-CONTRACT.md:107` — one run-notes line per message ID before `--ack`, and "If the notes write fails, the batch is not acked."
3. `src/superclaude/core/WORKER-CONTRACT.md:108` — "An unknown type puts its sender in S11 and is shown to the person, never silently acked."; `src/superclaude/core/WORKER-CONTRACT.md:111` — "`heartbeat` updates the worker's heartbeat record and is never a stall proof"
4. `src/superclaude/core/WORKER-CONTRACT.md:102-111` contains no rule that the wait must be re-armed after every return and no rule for a heartbeat-only batch (absence over the read range; the closest rule is line 110, `worker-list` after three empty waits).
5. `src/superclaude/core/WORKER-CONTRACT.md:115` — "Deadline W is `max(10 min, 2 x the observed median heartbeat interval)`, or the worker's declared `expect_silence_min`, capped at 45 minutes."; `src/superclaude/core/WORKER-CONTRACT.md:117` — "a named state or an L5 report by 15 minutes after the last semantic change".
6. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:64` — `if (consumers.length === 0) {` followed at line 69 by `queueMicrotask(() => this.deps.deliverForHandle(mailboxHandle, reservedTypes))`; lines 72-74 resolve the covering waiters instead.
7. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-eligibility.ts:46` — `const excludedTypes = new Set(input.reservedTypes)`; lines 47-51 add every type in each waiter's `typeFilter`; lines 43-45 return nothing when an unfiltered waiter exists.
8. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:33-38` — the structured lane is tried first and the terminal pointer otherwise; `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/structured-session-mail-target.ts:33` — `if (run.coordinator_handle !== null) {` and line 36 `return currentRunCoordinatorOrcaSessionId(run)`; `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/terminal-pane-mail-routing.ts:262` — `const sessionId = run ? handleLessCoordinatorSessionId(run) : null`.
9. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/formatter.ts:124` — ``return `\nYou have ${count} orchestration ${noun}. Run \`${cliCommand} orchestration check${runFlag}\`.\n` ``; line 122 is the held form "after delivery ... which you have not acknowledged".
10. `/home/coder/workspaces/IronOrca/src/main/runtime/rpc/methods/orchestration/messaging/send-point-to-point.ts:132` — `return recordReceiptForPostCommitNudge(recordMutationReceipt, receipt, () =>` followed at line 133 by `runtime.notifyMessageArrived(msg.to_handle, msg.type)`; `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/lifecycle-reconciliation.ts:161` — `db.recordHeartbeat(dispatchId, msg.created_at)` for a live heartbeat, left unread.
11. `/home/coder/workspaces/IronOrca/src/shared/orchestration-heartbeat.ts:10` — `ORCHESTRATION_HEARTBEAT_INTERVAL_MINUTES = 5`; lines 11-12 give the 1 and 60 minute bounds.
12. `src/superclaude/output-styles/pragmatic.md:22` — "EVERY response includes a DONE / NEXT table."; `src/superclaude/output-styles/pragmatic.md:25` — "There is no general exemption for coordinators, for other skills or for file output."
13. `tests/skills/test_worker_contract.py:206` — the pinned nine-type wait string; lines 207-209 pin the FIFO sentence, the run-notes sentence and the three-empty-waits sentence.
14. `.dev/codegraph-migration/orchestration/wait-actionable.sh:8` — `--types "worker_done,escalation,question"`; line 14 logs `select(.type != "heartbeat")` only; lines 17-18 ack heartbeat-only deliveries with no run-notes line.
15. Captured counts (read-only `jq` counts over saved coordinator transcripts, and counts over a private copy of Orca's store, with provenance in `.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/tier1-observation.md`): session 13857fc3, session window 2026-11-23T21:40Z to 2026-11-26T15:52Z, 139 pointer prompts (77 held form), peak 44 in the hour 2026-11-23T23, no armed wait; IronOrca sessions c70ac6da (249 armed all-nine waits) and 2ad1c684 (110) and IronClaude session 2ef80283 (1): 0 prompts; Orca's store: 7,498 messages of which 4,664 heartbeat (62%), 3,348 of 5,748 (58%) in coordinator run mailboxes; 65 runs, 0 with the structured-lane facts.
16. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/db/schema/create-core-tables-sql.ts:23` — the `messages` table definition (columns through line 49: `type`, `run_id`, `to_handle`, `created_at`, `delivered_at`), the table counted in item 15.

## Proposed Fix

No causal fix established. Next discriminating observation: heartbeat arrival under armed waits (M2's missing part) and the heartbeat-only share per prompt (M1), from a fresh coordinator session with the worker count recorded.

Conditional proposal (a proposal only, valid if M2's missing part comes back consistent; not applied, and not offered for Tier 3 while the status is partial): in `src/superclaude/core/WORKER-CONTRACT.md`, add new bullets after line 110 without editing the pinned lines 104, 106, 107 and 110: (a) re-arm the all-nine wait in the same step as `--ack` or a timeout, and never idle between waits on `--peek` and `--ack` polling; (b) a batch is heartbeat-only only when every message has type `heartbeat`; such a batch still updates the heartbeat records, gets one run-notes line per message ID, is acked, and the wait is re-armed; a heartbeat-only delivery is not an empty wait; (c) the sweep keeps its own 5-minute cadence (the first run's "run no sweep" is dropped because it would starve stall detection). Then `make sync-dev`, a new `RULE_PHRASES` entry in `tests/skills/test_worker_contract.py` with the new phrases, and repair or retire `.dev/codegraph-migration/orchestration/wait-actionable.sh`. Avoid backtick spans starting with `make`, `uv`, `sh` and `--setup` on the new lines (the repo-setup gate at test_worker_contract.py:918-933 would then demand the user-instruction gate phrase).

Decisions for the person, outside this proposal: whether "half the frequency" means prompts (reachable), printed DONE / NEXT output (needs a coordinator exemption, which conflicts with pragmatic.md:25) or wakes (needs Orca coalescing or a longer heartbeat interval; W follows the interval up to 22 minutes and fewer than two heartbeats are guaranteed before the 15-minute L5 mark from 8 minutes up). The decision ledger is a separate feature.

**Files to change** (conditional): `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`, `.dev/codegraph-migration/orchestration/wait-actionable.sh`.

**Test to verify**: `uv run pytest tests/skills/test_worker_contract.py -v` should pass with the new pins. Batching, FIFO replay, timeout and prompt-delivery behaviour cannot be regression-tested in this repo because no repo code runs the wait.

**Apply with**: not offered (status partial).

## Alternative Fixes Considered

- **F2 — a coordinator exemption to the DONE / NEXT rule in pragmatic.md** (from system-architect). Not chosen: it conflicts with `src/superclaude/output-styles/pragmatic.md:25` and affects every session using the style; the person decides.
- **F3 — raise the Orca heartbeat interval, coalesce heartbeats in Orca, or move the coordinator to the structured lane** (from system-architect, Tier 1). Not chosen: outside this repo; the structured lane is chosen by the run's session facts and no setting for it was found; the lane does not remove the per-delivery nudge.
- **F4 — build the decision ledger here** (from system-architect). Not chosen: a separate feature; no existing store or design found by name.
- **"Run no sweep after heartbeat-only batches"** (first run's clause). Rejected by the quality-engineer card: it would starve stall detection.

## Risk + Rollback

- **Likelihood of regression**: low in the contract text; medium that the wording does not change coordinator behaviour (the per-heartbeat wake is by design and unchanged).
- **Test coverage of the changed code**: partial. Only the wording can be pinned in this repo.
- **Rollback**: `git revert` of the contract and test edits.

## Follow-up tasks

- Re-measure the pointer rate (prompts per hour, normalised by worker count) after any contract change, from a coordinator transcript. Suggested type: observability.
- Establish heartbeat arrival under armed waits and the heartbeat-only share per prompt (M1, M2). Suggested type: observability.
- Open or link the decision-ledger feature (issues 716-718 line of work). Suggested type: docs.
- Decide whether the pragmatic style gets a routine-batch exemption. Suggested type: docs.

## Grounding Gaps

- The Orca source read is commit dc57b3d6e8 (2026-10-27); the running build is unverified.
- Heartbeat arrival during the armed waits is unobserved (background-wait output is outside the transcripts; Orca's message table ends 2026-11-26T18:30 and its runs table 2026-11-26T18:38).
- The heartbeat-only share per prompt is unobserved, and the 139 prompts do not reconcile with the 2 heartbeats stored for the reference run (several runs, or replay of held batches; neither checked).
- No session-to-run mapping for the IronOrca sessions; the structured lane is ruled out only for runs recorded up to 2026-11-26T18:38.
- `mailbox-pointer-stage`, `reconcileLifecycleMessage` beyond its heartbeat branch, `deliverPendingMessagesForHandle` and `handleLessCoordinatorSessionId`'s helper `currentRunCoordinatorOrcaSessionId` were not read in full.
- The transcript-count commands were not recorded verbatim, so the counts cannot be re-run from the observation file alone; retention of Orca's store is unchecked.
- Whether git tracks `wait-actionable.sh` and whether any copy of WORKER-CONTRACT.md is covered by `make verify-sync` are unverified.
- The codegraph index was not used (markdown contract and out-of-repo TypeScript).
- Producer-menu citation check skipped (producers.md is empty by construction).
- Validator disposition: 16 of 18 citations verified; one sub-claim dropped (the first-prompt and last-prompt times and the "about 26 hours" rate, which are not in the captured observation; the transcripts hold them but they were not recorded with provenance in this run, so no per-hour baseline is given here; the captured peak is 44 prompts in the hour 2026-11-23T23). Assertion A5 (`consensus_on_unobserved`, contributes partial): the one fix set is consensus across four cards, but every card's runtime part rests on log or source evidence and the variable "heartbeat arrival during armed waits" was not observed; the Proposed Fix stays conditional. A2, A6 and A9 skipped (inputs absent).
- Evidence item 10: that a live heartbeat stays unread is read from the absence of a mark-read call in that branch (only the inactive-dispatch branch calls `markAsReadAndDelivered`), not from a quoted line.
- Evidence item 15 was checked by the validator against the observation file only; the transcripts and the database were not re-read by it.

## Next Steps

- Run row M1 of the diagnosability tasklist (per-prompt heartbeat-only share): outcomes heartbeat-only batches the majority of prompts = consistent, other types the majority = refuted, no reconstruction possible = inconclusive. Pending reason: Orca does not record pointer injections; needs a captured `check --peek --json` before filtering.
- Run the missing part of row M2 (heartbeat arrival during armed waits): no prompt in armed intervals with heartbeats present = consistent, a prompt in an armed interval = refuted, no heartbeat arrivals = inconclusive. Pending reason: background-wait output is not stored.
- Linked enabling task (Task 1): record the baseline and window in the coordinator run notes (verification: counts, window and source written; rollback: delete the note).
- After M1 and the missing part of M2: re-run `/sc:troubleshoot "<same description>" --fix --scope src/superclaude/core/WORKER-CONTRACT.md`; until then apply nothing.

## Audit

- **Hypothesis cards**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md, tier2-system-architect-hypothesis.md
- **Adversarial artifacts** (Tier 2 only): Not invoked — one fix set (candidate-fixes.md)
- **Self-review** (Tier 2 only): Not run (no adversarial merge to review)
- **Task file** (Tier 3 only): none
- **Audit log**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/audit.log

## Pipeline Hardening Closure

Pipeline hardening not applicable: HC0 boundary scan, one row per trigger boundary — CLI/subprocess: not an escape, the `orca` CLI is only called by prose instructions; file/stdin/prompt delivery: the pointer is a prompt written by Orca, but no generated artifact is parsed and no defect escaped a gate; generated-artifact parser: none; gate/severity/status enum: none; duplicated evaluator: none; persisted/resume state: the ack and replay rule is read, not changed; review/audit selector: none; sibling pipeline: none; prior-escape unmask: none. The finding is a frequency and wording gap in a prose contract, not a pipeline escape.
