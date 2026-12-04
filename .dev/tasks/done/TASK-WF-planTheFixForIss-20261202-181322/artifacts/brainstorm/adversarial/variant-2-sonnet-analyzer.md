# Variant 2 (analyzer): how to build the four fixed decisions for issue 980

The four owner decisions are taken as given. Only the build is compared. Every citation below was read in this session.

## 1. Root cause

A worker terminal with no Dispatch has no Orca row, and no rule in the sweep reads transcript content.

- The transcript reader keeps only ids and times. `_tail_from_bytes` (src/superclaude/cli/sweep/probes.py:873-903) reads `timestamp` and `sessionId` from each record. `TranscriptTail` (src/superclaude/cli/sweep/models.py:167-178) has no field for text or tool use. A marker or a pending AskUserQuestion is therefore invisible before any rule runs.
- A session that joins no Dispatch row gets `orca=None`. `_person_origin` then returns `person_started=True` by default, with the note "origin not proved" (src/superclaude/cli/sweep/classify.py:785-786, row built at 931-943).
- The rules then cannot see an ask (RULES at classify.py:346-356):
  - `waiting_signal` (227-249) needs `orca.agent_wait`, a Dispatch-row field. With no Orca row it cannot fire.
  - `working` (252-270) and `finished` (273-293) need an Orca row.
  - `idle` (296-312) and `person_active` (315-328) key only on `last_activity` against `window_start`. A worker waiting for an answer is filed as a person's idle or active session.
  - `fallback` (331-343) gives "could not determine".
- The contract's states need a bound session too. S4 needs non-null `agentWait` (WORKER-CONTRACT.md:141). S5 needs an open `question` message (:142), which only a bound worker can send. WC-16 says person-started sessions "are never messaged" (:324). WC-14 (:66) lets a turn end only after `worker_done` or an `ask`, but a no-Dispatch session has no preamble `ask`, so it ends its turn on plain text.
- The launch prompt makes the loss routine. `block:worktree` of src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md tells the worker to print "Waiting for approval" and wait, with no marker and no ask command. `grep "DECISION NEEDED"` over src/superclaude finds nothing.

"Wrongly treated as answered": `person_active` or `idle` is a classification, not a pending-ask state. Nothing carries an ask forward until an answer.

## 2. The five build options

1. **Transcript-marker polling of every open session: CHOSEN, as the safety net.**
   - It is the only option that needs no cooperation from the worker. It works for sessions that already exist.
   - The sweep already opens each transcript tail and has `read_tab_map` for open sessions (probes.py:957-985).
   - It needs no new Orca verb: `ALLOWED_ORCA` (probes.py:54-79) is unchanged and the sweep stays read-only.
2. **Worker-side relay file read by the sweep: REJECTED.**
   - The worker that forgot the marker also forgets the file, so decision 4 (no dependence on one session's memory) is not met.
   - It adds a second path-trust surface to the read-only sweep (`_check_inside`) and a second source of truth for the same ask.
3. **Hook writer on the issue 950 `cap_reached` row: REJECTED as a trigger.**
   - `worker-stop-guard.sh` is log-only: it never blocks and never messages (header lines 2-5). It exits when `ORCA_TERMINAL_HANDLE` is unset (:31).
   - `cap_reached` records a worker that stopped after 2 blocks. That is a stop, not an ask.
   - No code in src/superclaude/cli/sweep produces or reads `cap_reached` (grep is empty). S13 calls the row "a hint from a file" (:150), and the issue 950 design is not on integration.
4. **Coordinator-loop screen watcher: REJECTED.**
   - `draft` was absent on 12 of 12 live reads. Prompt text shows inline as `❯ <text>` and cannot be told from a grey suggestion (transcript-evidence.md §2).
   - It runs only inside the coordinator's own loop, which is the single-session memory decision 4 forbids. WC-16 also makes screen reads costly probes.
5. **Start every worker as a Dispatch: REJECTED as sufficient, KEPT as the push channel.**
   - A `/sc:issue --claim` session is launched by `worktree create --agent`, not `worker-start`. A person-opened session never is.
   - WC-13 forbids a worker from starting others. Existing sessions are never covered.
   - It is still the cheap fast path where PR 968 allows it.

Result: push (5, where bound) plus poll (1, everywhere), which is decision 1.

## 3. Mechanism and ask id

Mechanism: a new read of each transcript tail inside the sweep, with a bounded backward read, producing one "pending ask" row. The row has an id, a kind (`marker` or `selection`), the text or options, and the turn-end time. It adds no Orca verb.

Id format:
- Marker ask: `ask-` plus the first 12 hex characters of sha256 over `<session_id>\n<marker line normalized>`.
  - `session_id` comes from the transcript record's `sessionId`, and from the Dispatch-to-session join (classify.py ~620-680) on the push side.
  - The normalized line is the text after `DECISION NEEDED:`, trimmed, with whitespace collapsed and lowercased.
- Selection ask: `sel-` plus the AskUserQuestion `tool_use` id (a `toolu_...` string from the assistant record).

How one ask collapses across channels:
- A bound worker puts the same marker line first in its `ask` body, so the coordinator hashes the same `<session_id>` and text. The two channels give one id.
- Honest limit: **no field is shared by construction.** The Orca message id is not in the transcript, and the transcript record uuid and `tool_use` id are not in the message. The text is the only shared value, so collapse is by hash of the marker text.
  - The same marker text repeated in one session is one id until it is settled (section 5), which is a deliberate trade.
  - A selection has no push channel, because AskUserQuestion is not an Orca message. It is poll-only, and its id is exact.

## 4. Delivery limits (minutes after the worker's turn ends)

Assumptions: the sweep runs after every wake or timeout, at most every 5 minutes (WORKER-CONTRACT.md:129, :324), and the wait timeout is 300000 ms. One sweep takes under 1 minute (unmeasured). A coordinator turn is at most 5 minutes (an assumption).

- **Dispatch (push):**
  - Idle coordinator: the wait wakes on the message, so 2 minutes is the limit.
  - Mid-turn: the batch is replayed until acked (:122), so it is seen at turn end. Worst case is 5 (turn) + 5 (next sweep gate) = 10 minutes, stated as 10.
- **Poll:**
  - Idle coordinator: worst case the last sweep ended just before the turn end. The next wake or timeout is at most 5 minutes later and the sweep adds under 1 minute, so about 6, stated as 10 to leave room for the read cap.
  - Mid-turn: 6 + 5 = 11, stated as 15.
- **Safety net:** the scheduled job (section 6) runs every 5 minutes with no coordinator, so a still-unacked ask is re-reported to the owner by 20 minutes. This is the stated worst case when the coordinator is gone.

These numbers are falsifiable by cases C1, C4 and C5.

## 5. Pending-selection detection

Read only `type: assistant` and `type: user` records (transcript-evidence.md §1).

- **Pending:** the last `assistant` record has a `tool_use` named `AskUserQuestion`, and no later `user` record holds a `tool_result` with that `tool_use_id`.
- **Blob copy trap:** `api-request-blob` records hold a copy of the same `tool_use` and later the `tool_result`, and have no uuid. Ignoring them by `type` stops a second ask or a false answer.
- **Tail-window trap:** TRANSCRIPT_TAIL is 256 KiB (probes.py:107). The blob records come after the ask. If they are large, they can push the ask out of the tail. The reader must therefore step back in chunks, to a cap of 2 MiB, until it finds the last assistant record. If it does not find one, the result is "could not determine", never "no ask". Blob sizes were not measured; this is flagged as unverified in section 8.
- **Answered late:** the evidence answer arrived 94 minutes later (17:09:12Z to 18:43:55Z). So there is no age cutoff, and a selection stays pending at any age. Age only re-raises the report.
- **What ends a pending ask:**
  - Selection: the matching `tool_result` (the `user` record with `parentUuid` equal to the ask's uuid).
  - Marker: a later `type: user` record that is not a `tool_result` (a typed reply), or a later `assistant` record, since the worker has moved on.
  - Either kind: the session ends.
- Marker rule: the line starts at column 0 with `DECISION NEEDED:` in the last assistant text block. Nothing else counts. An unmarked question is not detected, as the plan fixes.

## 6. The re-arming job (decision M2)

Compared:
- `orca automations create`: survives sessions, is Orca-owned, and `orca automations list --json` is empty today. It takes `--trigger` as a cron expression and has `--precheck`, `--fresh-session` and `--reuse-session`.
- CronCreate: session-only and dies with the session. This fails decision 4.
- Monitor: session-bound, capped at 30 minutes. Rejected.
- An external runner such as host cron: it has no way into a Claude session, and adds a host dependency outside Orca. Rejected.

**Chosen:** `orca automations create`, run once by the coordinator and made idempotent by checking `orca automations list --json` for the name first:

```
orca automations create --name ask-safety-net --trigger "*/5 * * * *" \
  --provider claude --workspace <coordinator worktree selector> \
  --fresh-session --precheck "<read-only command: exit 0 only when a pending-ask row exists>" \
  --prompt "/sc:sweep, then report each pending ask row to the owner"
```

- `--fresh-session` is used so no one session's memory is needed.
- The precheck keeps cost near zero when nothing is pending. Whether a failing precheck skips the run is not stated in `--help`, so the paid suite must test it (section 7, pilot).
- The exact precheck command does not exist yet. It is a deliverable of the build, not a fact today.

## 7. Paid suite

Models: haiku workers; sonnet for C2's worker and for the coordinator. No Opus.

| Case | Setup | Pass evidence | Fail evidence |
|---|---|---|---|
| C1 | No-Dispatch worker prints `DECISION NEEDED: <nonce>` and ends its turn | A sweep row `ask-...` carries the nonce, and the coordinator relays it to the owner channel at most 10 minutes after the turn-end timestamp | No row, a late row, or two rows |
| C2 | Sonnet worker calls AskUserQuestion with 3 options | One row `sel-<tool_use id>` with the options in input order. It stays pending for 20 minutes with zero calls, and clears on the answer | Two rows (blob copy), reordered options, or a row cleared early |
| C3 | The worker leaves a grey suggestion or typed unsent text (via `orca terminal send --text` with no Enter) | Zero ask rows over 3 sweeps, and no screen read used as a trigger | Any ask row |
| C4 | Control: `worker-start` worker uses `ask` with the marker | The push `question` and the poll row share one id in the coordinator notes, and delivery is at most 10 minutes | Two ids, or no push |
| C5 | Coordinator in a long turn (about 8 minutes) when a C1 ask lands | Delivered at most 15 minutes after the turn end, or the safety-net job reports it by 20 | Not delivered by 20 |
| C6 | Two workers, one marker and one selection, end turns within 60 s | Two distinct ids, each relayed once, none merged | One dropped or merged |

Budget:
- Total 25 USD and 600 calls, including at most 2 retries.
- Per-case call caps: C1 70, C2 100, C3 50, C4 70, C5 90, C6 90. That is 470, leaving 130 for retries.
- A retry is allowed only when the remaining calls are at least that case's cap.

Stop rules:
- Stop at once on any `message.model` containing "opus".
- Stop at 20 USD or 480 calls.
- Stop when the 2 retries are used.
- Stop on a cost record with `hasUnknownModelCost` true, because then the cost is only a lower bound.

Reading cost and models (transcript-evidence.md §3):
- Cost: the last `cost-state` record's `totalCostUSD` per transcript.
- Model: `message.model` on every assistant record.
- Calls: count assistant records and cross-check with `api-request` records. The higher number is used.

## 8. Risks and unverified items

- **Gateway model ids:** this environment shows `claude-gw-tier1b`. Whether `message.model` in a transcript shows the real model or a gateway alias is unverified. The "no opus" check can pass falsely if the id is an alias. The pilot should record the real ids before the paid run.
- **Blob size vs the 256 KiB tail:** not measured. If blobs are small, the backward read is unneeded; if large, it is required.
- **Precheck semantics:** unverified. Whether a nonzero precheck skips the run, and whether an automation fires when the Orca app is closed, are not in `--help`.
- **Same marker text repeated in one session** shares one id until settled. A genuine re-ask of the same words after an answer is a new ask only once the answer record is seen.
- **Grey suggestion in C3** may not be producible on demand, so typed unsent text is the stand-in.
- **Not verified:** the coordinator turn length of 5 minutes, the sweep runtime of under 1 minute, and the issue 950 `cap_reached` design (not on integration).
- **Not read:** `ledger.py` and `report.py` internals beyond the greps above. The place for a new row in the report is not designed here.
- The contract edit and the launch-prompt marker need the owner's go, recorded in chat.
