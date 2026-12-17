# Hypothesis: heartbeat pointer text is produced only while no waiter covers `heartbeat` and the coordinator pane is idle, so the narrow `worker_done,escalation,question` background waits cause it. The all-nine wait itself never prints it.

**Agent**: root-cause-analyst (lens, via troubleshoot-analyst)
**Tier**: 2
**Timestamp**: 2026-11-30T03:15:02Z (persisted by the parent on receipt)
**Cause class**: Other (producer rule combined with a consumer wait-coverage gap)
**Claim class**: `mixed` (runtime_behavior + doc_contract)
**Evidence class**: `source_static`
**Verdict direction**: AFFIRM (of H-a; REFUTE of H-b as the source of the pointer text)
**consistency_with_docs**: aligned. WORKER-CONTRACT.md:104-106 already says `--types` only decides wakes. The local `wait-actionable.sh` conflicts with it.
runs-in=Orca runtime (producer) / coordinator session (consumer of the pointer)

## Claim

`notifyMessageArrived` wakes a typed waiter when one covers the arriving type, and then writes no pointer. It writes a pointer only when no waiter covers the type, and then only while the coordinator pane is idle. An armed all-nine-type wait covers every type, so it never produces pointer text. Its cost is one wake per heartbeat (H-b), which is a separate source of noise. The pointer prompts in the issue come from the actionable-only waits: `heartbeat` is the uncovered type, so every idle edge emits "You have N orchestration message(s)". The contract has no rule against that gap or for a heartbeat-only batch.

## Evidence

behaviour-definition: row 1, row 2, row 3, row 4, row 5, row 6 (rows 3-6 added and verified by the parent by Reading the cited lines).

- `notifyMessageArrived` (`/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:56-70`): `consumers` holds waiters whose `typeFilter` is unset or includes the arrived type. `if (consumers.length === 0) { ... queueMicrotask(() => this.deps.deliverForHandle(mailboxHandle, reservedTypes)); return }`. Otherwise it resolves the waiters (lines 72-74) and writes no pointer. This confirms H-a and refutes H-b as pointer text.
- `selectOrchestrationPointerBatch` (`.../mailbox-pointer-eligibility.ts:43-58`): an unfiltered waiter returns no messages. Every type in a waiter's `typeFilter` goes into `excludedTypes`, and the SQL excludes them.
- `deliverForHandle` (`.../mailbox-pointer-delivery.ts:42`): `if (leaf.lastAgentStatus !== 'idle' || !leaf.lastAgentStatusObservedLive) return`. A busy coordinator gets no pointer; mail accumulates for the next batch.
- `formatMessagePointer` (`.../formatter.ts:111-125`) has two forms. With `heldDeliveryId` it prints "You have N new orchestration message(s) after delivery <id>, which you have not acknowledged...". Without it, "You have N orchestration message(s). Run `... check`". The captured transcript line (i339_txt.tsv:944) is the held form: the coordinator made a consuming check and had not acked when the next uncovered heartbeat arrived (H-c, an amplifier on top of H-a; the held form still goes through the same waiter exclusion, line 52 only adds `excludeIds`).
- `getOrCreateMailboxDelivery` (`.../db/messages/role-mailbox-delivery.ts:48-57` before 59-73): an outstanding delivery returns `replayed: true` before the `wakeTypes` check runs. While a batch is unacked, every `check --wait` returns at once with the same batch, whatever `--types` says.
- `reconcileHeartbeatMessage` suppresses only heartbeats for a dispatch that is no longer `dispatched` (`.../lifecycle-reconciliation.ts:144-149`: `db.markAsReadAndDelivered([msg.id])`, returns `suppressed`). A live heartbeat is recorded (line 161, `db.recordHeartbeat(dispatchId, msg.created_at)`) and stays unread; `send-point-to-point.ts:132-134` then notifies. Orca does not coalesce live heartbeats.

Producer-menu citation check skipped (empty Producers table).

## Proposed Fix

One change, doc plus script, in the repo. Add to the "The wait" block in `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md`, then run `make sync-dev`:
- The all-nine wait is the only wait on the Run inbox, and it is re-armed immediately after every ack or timeout. A narrower wait is forbidden, because a type left out of `--types` becomes pointer text when the pane is idle.
- A heartbeat-only batch gets one run-notes line per ID, an ack and a re-arm, with no sweep and no printed output.
- An outstanding-decision ledger paragraph (the issue's done-when item).
- Ack before any further `check --wait`, because an unacked batch is replayed at once.
Also retire `.dev/codegraph-migration/orchestration/wait-actionable.sh` (the narrow-wait producer that silently acks heartbeats). Pin the new wording in `tests/skills/test_worker_contract.py`.

## Confidence

Self-reported 0.55; cap for `runtime_behavior` on `source_static` is 0.65. Evidence grounding 1.0 (six function bodies read); Runtime check 0.0; Symptom coverage 0.5 (explains pointer text and held form, not DONE/NEXT volume); Reproducibility fit 0.0; Fix directness 0.5; Domain coherence 1.0.

## Risks

The all-nine wait wakes once per heartbeat, by design (`notifyMessageArrived` lines 72-74). The fix converts pointers into silent wakes and does not halve wakes. Only a producer-side change would coalesce them (for example marking a heartbeat read after `recordHeartbeat`); outside this repo and unverified. A short window between a wake and the re-arm lets an idle pane get a pointer.

## If I'm wrong, it's probably because...

The running Orca build differs from this commit (dc57b3d6e8), or the coordinator is never idle-with-no-waiter and the prompts are the held-delivery form triggered only by unacked batches.

## Falsification standard

# Discriminator: pointer text under an all-nine wait
Hypothesis A: pointer text appears only when `heartbeat` is not in any armed waiter's `--types`.
Hypothesis B: pointer text appears even while an all-nine wait is continuously armed.
Observable that differs: a heartbeat pointer line with an armed all-nine wait spanning its timestamp (coordinator transcript line plus tool-call start and end times).
Exact probe: for each pointer line in a coordinator transcript, test whether an all-nine `check --wait` call interval covers it. The parent must supply the transcript. Missing transcript means unobserved.
Primitive under dispute, fetched verbatim: `mailbox-notification-coordinator.ts:64-74`.
Reference-context value: n/a (first instrumented run).
Pre-registered outcomes: covered=true makes A refuted and B consistent. covered=false makes A consistent and B inconclusive.
Falsifier: if covered=true on any pointer line, A is false.

## Evidence classification

Claim class mixed (runtime dispatch plus contract gap); evidence class source_static; runtime check performed: no (worker cannot run commands; run-site unobservable); coverage statement not applicable (AFFIRM).

## Alternatives considered

H-b, the wake-count design, is real but is not the pointer text; it is the likely driver of repeated consuming checks and DONE/NEXT output. H-c is real as an amplifier (held form and replay) but not the root cause, because it still needs an uncovered type. `mailbox-pointer-resume` only recovers the persisted staged phase after a restart; not a steady-state emitter.

## Grounding gaps

Not read: `deliverPendingMessagesForHandle`, `getUndeliveredUnreadMessages`, `stageMailboxPointerEnter` (once-each semantics rest on the comment at `mailbox-pointer-eligibility.ts:36`), `coordinator.ts:211`, `check-direct.ts:43`. Running Orca build UNVERIFIED. No coordinator transcript and no pointer rate; diagnosability verdict insufficient. No codegraph.
