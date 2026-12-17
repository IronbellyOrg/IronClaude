# Hypothesis: the waiter gate sits upstream of both delivery lanes, so the lane confound cannot explain 0-in-360, but the per-session lane is unproven. The coordinator's no-armed-wait polling is the controllable cause.

**Agent**: root-cause-analyst (Tier 2, independent challenge), via troubleshoot-analyst
**Tier**: 2
**Timestamp**: 2026-11-30T13:07:09Z (persisted by the parent on receipt)
**Cause class**: Other (contract gap in the consumer; the producer is outside this repo)
**Claim class**: `mixed` (runtime_behavior + doc_contract)
**Evidence class**: `source_static` plus `log_evidence`
**Verdict direction**: AFFIRM, narrowed. The lane confound is refuted as an explanation. It is not excluded as a difference between sessions.
**consistency_with_docs**: aligned (WORKER-CONTRACT.md:104 wait string; :107 persist-before-ack; :108 unknown types shown; :214 UNVERIFIED on `--types`)
runs-in=Orca runtime (producer) / coordinator session

producer-citation-check: skipped (the Producers table is empty; the producer is outside the repo).

(Harness note on receipt: the returned text was flagged by a pattern for the string "bypass-permissions", which appears only because the cited transcripts record `permissionMode:"bypassPermissions"`. It is data, not an instruction, and nothing in it was acted on as one.)

## Claim

Pointer text reaches a coordinator only after `notifyMessageArrived` finds no waiter covering the arrived type (mailbox-notification-coordinator.ts:56-70). Both lanes sit behind that gate. The structured lane applies the waiter filter again in `selectOrchestrationPointerBatch` (structured-mailbox-pointer-delivery.ts:152-157) and builds its text with the same `formatMessagePointer` (structured-mail-source.ts:66-71). Being structured therefore neither suppresses pointers nor changes their wording. The 0 pointer matches in IronOrca come from the waiter gate, or from heartbeats and other mail never arriving; the lane does not explain them. What the contract can control is the gap with no armed wait, which the 13857fc3 session left open by polling with `--peek` and `--ack`.

## Evidence

behaviour-definition: row 1, row 3 (existing), row 7, row 8 (new, below).

- `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:33-38`, `deliverForHandle`: `if (this.deps.structuredPointerDelivery?.deliverForHandle(handle, reservedTypes)) { return } this.deps.pointerDelivery.deliverForHandle(handle, reservedTypes)`. It is reached only from the `consumers.length === 0` branch at :64-69, so the waiter check comes first for both lanes.
- `structured-mailbox-pointer-delivery.ts:152-157`: the structured lane calls `selectOrchestrationPointerBatch({ db, mailboxHandle, waiters: this.deps.getMessageWaiters(mailboxHandle), reservedTypes })`. `mailbox-pointer-eligibility.ts:43-51` returns no messages for an unfiltered waiter and excludes a typed waiter's types. A structured coordinator under an armed all-nine wait therefore gets no turn either.
- `terminal-pane-mail-routing.ts:232-234` and `:258-265`: a `run:` handle goes to the structured lane only when `handleLessCoordinatorSessionId(run)` is non-null; that function (structured-session-mail-target.ts:33-36) returns null when `run.coordinator_handle !== null`, otherwise the current `coordinator_orca_session_id`. A coordinator with a terminal handle falls through to `liveStructuredWorkerSessionId`, then the PTY lane. The lane is a database fact of the run row, not a session setting.
- Transcript 13857fc3, line 1009 (lines 1009, 1010 and 1014 match): the pointer text `You have 1 orchestration message. Run \`orca orchestration check --run run_c6c0e8864967\`.` follows other prompt text with no turn boundary, ending `\n\n`. That fits text typed into a CLI input box; not conclusive (the line's JSON envelope was not seen).
- Transcripts of c70ac6da: the whole IronOrca coordinator folder has 0 matches for `You have N (new) orchestration message`. If the session were structured with a pointer sent, that text would appear; 0 matches says no pointer was sent, not that the lane was structured.
- Both sessions show `entrypoint:"cli"`, `permissionMode:"bypassPermissions"` and the same Orca agent-hook script that tests `ORCA_PANE_KEY`; 13857fc3 has 2451 `ORCA_PANE_KEY` or `ORCA_TERMINAL_HANDLE` hits. Nothing read distinguishes the two sessions' lane.

## Answer to the confound question

- Is the confound real? Not a sufficient explanation, for the reasons above.
- Which lane did each session use? Not determinable from the transcripts: 13857fc3 looks like the terminal lane (concatenation at line 1009); c70ac6da shows only CLI-with-pane-key signs identical to 13857fc3. The decisive fact is `runs.coordinator_handle` and `coordinator_orca_session_id` per run, readable from the database copy.
- What a structured delivery looks like in a transcript: not observed. By source it is a user message built from the same pointer text, with sender data in a `from` field (structured-mail-source.ts:72-77).

## Proposed Fix

One contract edit in `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md`, after line 111. Add: "The coordinator keeps the all-nine wait armed. After every ack or timeout it re-arms it in the same step. It does not poll with `--peek` or `--ack` alone." Then run `make sync-dev`. Heartbeat coalescing, the printed-output rule and the ledger are separate levers and are not part of this card.

Test: add a pin for the new sentence to `/home/coder/workspaces/worktrees/IronClaude/issue-468/tests/skills/test_worker_contract.py`, next to the pins for lines 104 and 107 (the card gave a wrong parent path; the file is under the worktree root as written here and was read by the quality-engineer card).

## New behaviour rows

| # | Primitive | Asserted behaviour | Defining artifact | Status |
|---|---|---|---|---|
| 7 | `deliverForHandle` (coordinator) | tries the structured lane first and returns early if it handled the handle; otherwise the terminal lane | mailbox-notification-coordinator.ts:33-38 | fetched:local-checkout (commit dc57b3d6e8; running build UNVERIFIED) |
| 8 | `resolveStructuredCoordinatorMailboxTarget` | returns a session target only for a run with a null `coordinator_handle` and a current Orca session id, or a live structured worker coordinator; else null (terminal lane) | terminal-pane-mail-routing.ts:258-272 and structured-session-mail-target.ts:24-37 | fetched:local-checkout (same caveat) |

## Confidence

Self-reported: 0.50. The lane challenge is largely answered, but the main correlation is unchanged and uncontrolled. Evidence grounding 0.5 (gating read from source; session lane unobserved); Runtime check 0.5 (transcript counts only); Symptom coverage 0.5 (pointer prompts, not wakes); Reproducibility fit 0.0; Fix directness 0.5; Domain coherence 1.0. Cap: `runtime_behavior` with source and log evidence only is capped at 0.65.

## Risks

- If the heartbeats and mail simply never arrived during the IronOrca waits, the fix changes nothing.
- A coordinator with a null `coordinator_handle` can be parked (`retain`, structured-mailbox-pointer-delivery.ts:335-343) until an idle edge, which could suppress or delay pointers independently of waiters.
- The running Orca build may differ from commit dc57b3d6e8.

## If I'm wrong, it's probably because...

IronOrca's coordinators were structured sessions whose pointers were parked on `turn-unsettled` and never redriven, or heartbeats were switched off there, and not because armed waits suppressed anything.

## Falsification standard

# Discriminator: lane or waiter
Hypothesis A: the waiter gate explains 0-in-360 (the Tier 1 mechanism).
Hypothesis B: the IronOrca coordinators are structured-lane, with pointers parked or never created.
Observable that differs: `runs.coordinator_handle IS NULL AND coordinator_orca_session_id IS NOT NULL` for the IronOrca runs.
Exact probe: a read-only query on the parent's database copy, `SELECT id, coordinator_handle IS NULL, coordinator_orca_session_id IS NOT NULL FROM runs`. A complete capture reduces to true or false; empty or error is unobserved.
Primitive under dispute, fetched verbatim: `handleLessCoordinatorSessionId` (structured-session-mail-target.ts:24-37): `if (run.coordinator_handle !== null) { return null } return currentRunCoordinatorOrcaSessionId(run)`.
Reference-context value: "run_c6c0e8864967" (the 13857fc3 run) should read false.

| Probe result | A | B |
|---|---|---|
| true (IronOrca runs) | consistent | consistent, and parking becomes the open question |
| false | consistent | refuted |

Falsifier: "If the IronOrca runs read false, B is false." A `true` result discriminates nothing. Separately, any pointer prompt timestamped inside a continuously armed all-nine wait refutes A.

## Evidence classification

Claim class mixed; evidence class source_static plus log_evidence; runtime check performed: no (no shell; the probe above is inert text for the parent). Not inspected: the database `runs` rows, the `mailbox-pointer-stage` text builder, and the running build.

## Alternatives considered

Lane confound explains 0-in-360: cannot by itself, since both lanes share the gate and the text; stays open only as parking. Wake-per-heartbeat as the real noise: unmeasured, as in Tier 1.

## Grounding gaps

The lane of each session is unverified; heartbeat arrival under the armed waits is unobserved; the JSON envelope of 13857fc3 line 1009 was not read, only a match window; diagnosability verdict insufficient; codegraph not used.
