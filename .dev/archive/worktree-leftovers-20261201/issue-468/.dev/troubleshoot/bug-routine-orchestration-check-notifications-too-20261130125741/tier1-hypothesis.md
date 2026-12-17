# Hypothesis: Orca writes the "You have N orchestration messages" pointer only while no armed wait lists the arriving type, so the pointer noise comes from gaps in the all-nine-type wait, and the contract never requires that wait to stay armed

**Agent**: root-cause-analyst (lens) via troubleshoot-analyst
**Tier**: 1
**Timestamp**: 2026-11-30T13:02:41Z (persisted by the parent on receipt)
**Cause class**: Other (contract gap in the consumer; producer gating is outside this repo)
**Claim class**: `mixed` (runtime_behavior + doc_contract)
**Evidence class**: `log_evidence` (transcript counts) plus `source_static`
**Verdict direction**: AFFIRM (run 1's claim, narrowed to pointer prompts only)
**consistency_with_docs**: aligned. The fix keeps heartbeat in the wake set (WORKER-CONTRACT.md:104, test pin :206), keeps persist-before-ack (:107) and keeps unknown types visible (:108). It conflicts with pragmatic.md:22-25 only if it asks for printed output to be dropped (see Risks).
runs-in=Orca runtime (producer) / coordinator session

producer-citation-check: skipped (producers.md has an empty Producers table; the producer is outside this repo).

## Claim

Pointer prompts depend on whether an all-nine wait is armed, not on heartbeats in themselves. With such a wait armed, Orca resolves the waiter and sends no pointer. With no wait armed, every unread type, heartbeat included, can be pointed at when the coordinator is idle. The contract tells the coordinator which wait to run (:104). It does not say the wait must be re-armed at once after every ack or timeout. It also has no rule for a heartbeat-only batch.

## Evidence

behaviour-definition: row 1, row 2, row 3, row 4, row 5, row 6.

(1) Observed (parent-collected counts, tier1-observation.md)
- 360 armed all-nine background waits in three coordinator sessions: 0 pointer prompts.
- One session with no armed wait, using `--peek` and `--ack` only: 139 prompts. 77 of them are the "after delivery <id>, which you have not acknowledged" form. The busiest hour had 44.
- Orca's store, from a read-only copy: heartbeats are 4664 of 7498 messages (62%), and 58% in coordinator run mailboxes. Per run the share is up to 81%.

(2) Read from source (Orca commit dc57b3d6e8, running build UNVERIFIED)
- `mailbox-pointer-eligibility.ts:43-45` returns no messages when an unfiltered waiter exists. Lines 46-51 exclude exactly the waiter's `typeFilter` types, and lines 54-58 select the rest.
- Lines 63-83 (`shouldReleaseOrchestrationPointer`) release a queued pointer once a covering waiter exists.
- `mailbox-notification-coordinator.ts:56-70` queues `deliverForHandle` only when no waiter covers the arrived type.
- `send-point-to-point.ts:107-135` notifies on every heartbeat.
- The held form is `formatter.ts:121-124`.
- An unacked delivery is replayed (`role-mailbox-delivery.ts:48-73`).
- `lifecycle-reconciliation.ts:144-149,161` records live heartbeats and leaves them unread.

(3) Inferred
- The 139 prompts came from the gap in waiter coverage.
- The 77 held-form prompts came from batches left unacked during `--peek` polling.

## What 0-in-360 does NOT show

- Heartbeat arrival under those waits is unconfirmed. Background-wait output is not in the transcripts, and the store copy ends 2026-11-26T18:30, before most wait windows.
- Waits could have been quiet, so 0 prompts may not mean that heartbeats were present and suppressed.
- The sessions differ in project, date and worker count, so the comparison is a correlation, not a controlled run.
- It says nothing about wake count or printed output under armed waits. Under an armed wait a heartbeat resolves the waiter and wakes the coordinator, a different noise channel that was not measured.
- Heartbeat-only share per prompt (M1) remains unobserved.

## Proposed Fix

One contract edit in `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md` (near lines 102-117), then `make sync-dev`.
- Clause A: re-arm the all-nine wait in the same step as `--ack` or a timeout. Never idle on `--peek`/`--ack` polling, and never use a narrower wait.
- Clause B: for a heartbeat-only batch, update the heartbeat records, write one run-notes line per message ID, ack, re-arm, and run no sweep.
- The outstanding-decision ledger is a separate lever and is not part of this card.
- Test: extend `/home/coder/workspaces/worktrees/IronClaude/issue-468/tests/skills/test_worker_contract.py` (pins lines 104 and 107) with the new wording.

## Target reachability and levers

- Clause A addresses pointer prompts. Observed baseline: 139 prompts in about 49 hours, against 0 under armed waits. A 50% cut is plausible there, but only if the correlation is causal.
- Clause B addresses printed DONE / NEXT output per heartbeat batch. The target may be reachable if the table can be skipped for a batch with no reply. pragmatic.md:22-25 gives coordinators no exemption, so the person must decide. No baseline for printed output exists.
- Wakes are not reachable by a contract edit. Heartbeat must stay in the wake set, and Orca wakes once per heartbeat. Only an Orca coalescing change, or a longer heartbeat interval (an Orca setting, 1-60 min), reduces them.
- The 50% target is therefore reachable for prompts, conditionally reachable for printed output, and unreachable for wakes by this edit. Which of the three the target means is undefined.

## Confidence

Self-reported: 0.50. Run 1's 0.30 rose on the new correlational evidence and stays capped by confounds and the unverified build. Evidence grounding 0.5; Runtime check 0.5 (transcript counts, no controlled run); Symptom coverage 0.5 (covers pointers, not wakes); Reproducibility fit 0.0; Fix directness 0.5; Domain coherence 1.0.

## Risks

- Clause A could change nothing if the user's noise is the per-heartbeat wake. The fix would then be cosmetic.
- Clause B conflicts with pragmatic.md's rule that every response carries the table.
- The running Orca build may differ from the snapshot.

## If I'm wrong, it's probably because...

The complaint is about wakes under armed waits (one batch per heartbeat), which transcripts do not show and only Orca can coalesce.

## Falsification standard

Any pointer prompt timestamped inside a continuously armed all-nine wait interval in any coordinator transcript refutes it. So does a session with no armed wait and zero heartbeats that still shows heartbeat-style pointer volume.

## Evidence classification

- **Claim class**: mixed
- **Evidence class**: log_evidence plus source_static
- **Runtime check performed?**: no (the worker cannot run commands)
- **Coverage statement**: not applicable (AFFIRM)

## Alternatives considered

- Wake-per-heartbeat is the noise: plausible, unmeasured. It would need an Orca change.
- Pointer production is unconditional: refuted by row 1 and the 0-in-360 count.

## Grounding gaps

Heartbeat arrival under armed waits; per-prompt batch composition; `mailbox-pointer-stage` and `reconcileLifecycleMessage` were not read; the running Orca build; retention of the store; diagnosability verdict insufficient (the producer logs nothing).
