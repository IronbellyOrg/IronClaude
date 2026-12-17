# Hypothesis: heartbeat-only "You have N orchestration message(s)" pointers are injected by Orca whenever no wait that lists `heartbeat` is armed while the coordinator is idle, and the repo contract has no rule that forbids that gap or says how to handle a heartbeat-only batch

**Agent**: root-cause-analyst (lens) via troubleshoot-analyst
**Tier**: 1
**Timestamp**: 2026-11-30T03:11:50Z (persisted by the parent on receipt)
**Cause class**: Other (cross-component contract gap: consumer rule missing, producer outside this repo)
**Claim class**: `mixed` (runtime_behavior + doc_contract)
**Evidence class**: `source_static`
**Verdict direction**: AFFIRM
**consistency_with_docs**: aligned (the fix keeps heartbeat in the wake set, persist-before-ack and no silent ack of unknown types). The local workaround script conflicts with the contract; see Evidence.
runs-in=Orca runtime (producer) / coordinator session (consumer of the pointer)

## Claim

Orca withholds the pointer only for message types that an armed `check --wait` lists in `--types`. If no waiter is armed, or the armed waiter has a narrow list, unread heartbeat mail is pointer-eligible whenever the coordinator is idle. That produces "You have 1 orchestration message". The repo contract tells the coordinator to wait on all nine types. It does not say the wait must stay armed continuously, and it gives no rule for a batch that holds only heartbeats. The coordinator's actionable-only background waits (issue body) therefore leave heartbeat uncovered.

## Evidence

behaviour-definition: row 1 (pointer eligibility), behaviour-definition: row 2 (heartbeat send).

Read from source:
- `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-eligibility.ts:46-51` builds `excludedTypes` from each waiter's `typeFilter` and nothing else. Lines 54-58 select only unread mail outside those types. An unfiltered waiter returns nothing (lines 43-45).
- `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-delivery.ts:42` allows delivery only when `lastAgentStatus === 'idle'`. Lines 92-95 and 113-118 apply the waiter gate and the selection.
- `/home/coder/workspaces/IronOrca/src/main/runtime/rpc/methods/orchestration/messaging/send-point-to-point.ts:132-134` calls `notifyMessageArrived(msg.to_handle, msg.type)` for each non-suppressed heartbeat. Lines 107-135 are behaviour-definition row 2. What `reconcileLifecycleMessage` suppresses was not read.
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md:104` lists all nine types. Line 106 says the returned Delivery is the whole FIFO batch. Line 111 says heartbeat only updates the record. No line in 98-118 covers a heartbeat-only batch or says the wait must stay armed.
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/codegraph-migration/orchestration/wait-actionable.sh:8` waits on `worker_done,escalation,question`, so heartbeat is not excluded and pointers fire. Line 14 logs non-heartbeat messages only. Lines 17-18 ack heartbeat-only deliveries with no run-notes line. That breaks contract lines 104 and 107, and it drops the heartbeat arrival times the sweep needs (line 113).

Inferred, not read: that the coordinator's idle gaps (between waits, or while a background wait runs) are when these pointers fire. The Orca build that is running is UNVERIFIED. The pointer text builder (`mailbox-pointer-stage`) was not read.

Producer-menu citation check skipped: `producers.md` has an empty Producers table, because the producer is outside this repo.

## Proposed Fix

Doc-only, in `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md`, then `make sync-dev`:
1. One line saying the all-nine-type wait is re-armed immediately after every ack or timeout, and no narrower or actionable-only wait replaces it. The reason: a typed waiter is what suppresses the pointer (marked UNVERIFIED, same as line 214).
2. A heartbeat-only batch rule. The coordinator updates the heartbeat records, writes one run-notes line per message ID, acks, re-arms the wait, runs no sweep and prints nothing. Heartbeat stays in the wake set and the persist-before-ack order is unchanged. Unknown types stay shown to the person.
3. The outstanding-decision ledger, as a separate paragraph: it holds unanswered person questions and clears only on a real person answer. This is the largest part of the issue and the least grounded here.

Tests: extend `tests/skills/test_worker_contract.py`, which pins lines 104 and 107, with the new wording. Retire or fix `wait-actionable.sh`. Two files in the repo, so the fix is not multi-domain.

## Confidence

Self-reported: 0.50. The runtime claim rests on static source of an older Orca snapshot, so it is capped at 0.65 and the open points below pull it lower.
- Evidence grounding: 0.5, three source reads, no captured run.
- Runtime check: 0.0, no captured transcript or trace.
- Symptom coverage: 0.5, fits "waits armed for actionable messages"; does not separate pointer prompts from wake results.
- Reproducibility fit: 0.0, no repro (run-site unobservable).
- Fix directness: 0.5, doc rule is direct; whether a new rule changes coordinator behaviour is untested.
- Domain coherence: 1.0, consistent with the contract and Orca source.

## Risks

Doc-only wording may not change coordinator behaviour. If the real driver is the all-types wait waking on every heartbeat, which is by design and FR-011, rule 2 reduces printed output but not wake count, and the 50 percent target is unmeasured (no baseline).

## If I'm wrong, it's probably because...

The prompts come from the all-types wait waking once per heartbeat (N workers at 5 minute intervals), or from the running Orca build's eligibility differing from this snapshot.

## Falsification standard

If a coordinator transcript shows a heartbeat-only pointer while an all-nine-type wait was continuously armed (tool-call timestamps), this mechanism is false. This is the M1 discriminator row, pending: no coordinator transcript has been supplied, so the check is unobserved. No other discriminating falsifier exists.

## Evidence classification

- **Claim class**: mixed, runtime dispatch plus contract gap.
- **Evidence class**: source_static, no execution.
- **Runtime check performed?**: no, the worker may not run commands and the run-site is unobservable.
- **Coverage statement**: not applicable (AFFIRM).

## Alternatives considered

- Pointers come from non-heartbeat batches: unsupported; the issue body names heartbeats.
- Producer is wrong to notify on every heartbeat: an Orca change, outside this repo's authority; noted for the issue.

## Grounding gaps

Orca source is commit dc57b3d6e8 (2026-10-27); the running build is UNVERIFIED. `mailbox-pointer-stage` and `reconcileLifecycleMessage` were not read. There is no coordinator transcript or pointer rate. Diagnosability verdict: insufficient (`diagnosability-context.md`; the producer logs nothing), so the frequency claim cannot be measured today. The codegraph index was not fresh and was not used.
