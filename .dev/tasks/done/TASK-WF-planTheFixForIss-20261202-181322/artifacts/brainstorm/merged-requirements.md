---
adversarial_status: partial
convergence_score: 0.943
open_invariants: [INV-002, INV-003]
source: ./adversarial/merged-output.md
---

<!-- Provenance: This document was produced by /sc:adversarial (Step 5, merge-executor) -->
<!-- Base: Variant 1 (opus:architect) -->
<!-- Merge date: 2026-12-02T20:15:49Z -->

# Issue 980: decision record for how to build the four fixed owner decisions

<!-- Source: Base (original, modified) — title and numbering reshaped per refactor-plan.md Overview (sections 0 to 7) -->

## 0. Preface

<!-- Source: Base (original, modified) — preface assembled per Overview; root cause paragraph merged per Change #1 -->

**Status: partial: INV-002 and INV-003 are not closed.** The debate reached 94.3% agreement (33 of 35 points). Two of the 14 invariant findings stay open because no part of the safety net has run yet (`orca automations list --json` returns an empty list today). Everything below is a decision text. No code was built and no paid session was run. Items not yet shown are labelled UNVERIFIED.

**Scope and the four fixed decisions.** The owner fixed four decisions on 2026-12-02. This record chooses only how to build them. Each item below names the decision it serves.

1. **Decision 1:** an ask reaches the owner on both channels (Dispatch push and transcript polling) under one id.
2. **Decision 2:** the detector looks for a marker line (`DECISION NEEDED:`) pinned by a test, or a pending selection (`AskUserQuestion`). Nothing else counts as an ask.
3. **Decision 3:** sessions started by `/sc:issue --claim` are bound to a Dispatch and get a stated delivery time.
4. **Decision 4:** the safety net does not depend on the memory or the life of one session.

<!-- Source: Variant 2 (sonnet:analyzer), Section 1, merged per Change #1 -->
**Why the sweep misses these asks (root cause).**

- The transcript reader keeps only ids and times. `_tail_from_bytes` (src/superclaude/cli/sweep/probes.py:873-903) reads `timestamp` and `sessionId`, and `TranscriptTail` (src/superclaude/cli/sweep/models.py:167-178) has no field for text or tool use. A marker or a pending selection is invisible before any rule runs.
- A session that joins no Dispatch row has no Orca row. The rule `waiting_signal` (src/superclaude/cli/sweep/classify.py:227-249) needs `orca.agent_wait`, a Dispatch-row field, so it cannot fire. Such a session falls to `idle` or `person_active`, which are classifications and not pending-ask states.
- The contract's own states need a bound worker. S4 needs a non-null `agentWait` (WORKER-CONTRACT.md:141), S5 needs an open `question` message (:142), WC-16 says person-started sessions are never messaged (:324), and WC-14 lets a turn end on an `ask` (:66), which a no-Dispatch session never sends. The launch prompt makes the loss routine: it tells the worker to print "Waiting for approval" with no marker (launch-prompt.md:31 and :64), and `grep DECISION NEEDED src tests` finds nothing.

<!-- Source: Base (original, modified) — one-paragraph summary of what changed from the three variants -->
**What changed from the three variants.** The base (Variant 1) supplies the structural ids, the detector module, the idempotent installer and the precheck. Variant 2 supplies the root cause above, the 2 MiB backward read, the last-text-record marker rule, the pilot case C0 and the per-case call caps. Variant 3 supplies the delivery and resolution states, the sidecar lock, the `[ASK-RELAY]` delivery definition, the never-approved wording, the card-comment health surface and the in-flight budget reserve. Variant 2 dropped its text hash and Variant 3 dropped its allocated occurrence id; both survive only as optional aliases or not at all. Rounds 2 and 2.5b fixed the final wording of the rules.

## 1. Mechanism and ask id

<!-- Source: Base (original, modified) — Variant 1 sections 1 and 2, reshaped per Changes #2 to #7 -->

### 1.1 Build options

<!-- Source: Base (original, modified) — option E reason edited per Change #2 -->

Every option from the brief is compared with one reason. Option A is the chosen floor. Option E is the chosen push channel for claimed sessions only.

| Option | Verdict | One reason | Decision |
|---|---|---|---|
| A. Transcript-marker polling of every open session | **Chosen as the floor (polling channel)** | The sweep already reads the tail of every open session's transcript with no Orca verb (`read_transcript_tail`, probes.py:952; 256 KiB cap at probes.py:107). The change is a parser on bytes the sweep already holds, `ALLOWED_ORCA` (probes.py:54) stays as it is, and Claude Code writes the transcript whether or not the worker remembers anything. | 1, 2, 4 |
| B. Worker-side relay file read by the sweep | Rejected | It is a second record of the ask that the worker must remember to write, which is the same failure as a forgotten marker, and person-started sessions do not follow the contract so they would never write it. | 4 |
| C. Hook writer on the issue 950 `cap_reached` row | Rejected as a trigger; maybe a later accelerator | `cap_reached` is absent from `src/superclaude/cli/sweep`, and `worker-stop-guard.sh` is log-only, exits at line 29 when `ORCA_TERMINAL_HANDLE` is unset, and writes `pending_ask: "unknown"` (line 239) and `ask_message_id: null` (line 245), so it never sees a session with no Orca terminal handle. | 2, 4 |
| D. Coordinator-loop screen watcher | Rejected | `draft` was absent in 12 of 12 Claude terminal reads and prompt text shows inline as `❯ <text>`, so a grey suggestion, a placeholder and typed input look like an ask. | 2 |
| E. Start every worker as a Dispatch | Rejected as the only mechanism; used for claimed sessions | Person-started sessions are never messaged (WORKER-CONTRACT.md:324, WC-16), so they cannot become Dispatches; but since issue 949 the coordinator starts a claimed work agent with `worker-start` (refs/claim.md:125, one Task and one Dispatch id), which gives claimed sessions the push channel. | 3 |

### 1.2 Units

<!-- Source: Base (original, modified) — "ordered tuple of detector classes" replaced per Change #3 (V3 objection: no class hierarchy) -->

There are three units, each with one job. This serves decisions 1, 2 and 4.

1. **One pure module, `cli/sweep/asks.py` (new).** It holds three plain detector functions: marker, selection and Bash `orca orchestration ask`. They are added to a list. There is no class hierarchy. `detect_asks(records)` returns the asks found in the parsed tail. A new kind of ask is one more function in the list.
2. **Sweep integration (read-only).** `TranscriptTail` gains `pending_asks`. A new `Rule("pending_ask", ...)` sits right after `waiting_signal` in `RULES` (classify.py:346-356) and returns waiting kind `"a"`. It must come before `working`, because `RULES` takes the first match and a working row would otherwise hide an ask. The existing "waiting on a person" part of the report (report.py:240) and `to_json` then carry asks with no new report path.
3. **`cli/asks/` (new, outside the sweep).** `superclaude asks relay` reads the sweep's JSON, keeps the ledger and sends. All writes and the Orca `send` call live here, so the sweep's read-only tests stay green.

### 1.3 Id format and alias map

<!-- Source: Base (original, modified) — id format plus alias map per Change #4 (V1 Round 2 point 1, V3 Round 2 point 1; V2 hash dropped) -->

Decision 1 needs one id on both channels. The canonical ids come from the transcript, so no worker has to remember or copy an id.

```
ask1:<session_id>:tu:<tool_use.id>                 # AskUserQuestion, or a Bash `orca orchestration ask`
ask1:<session_id>:rec:<assistant record uuid>#<n>  # n-th `DECISION NEEDED:` line in that record's text
```

- `session_id` is the transcript file stem, which equals the record's `sessionId`.
- `api-request-blob` copies have no `uuid`, so they can never mint an id.
- The `ask1` prefix lets a later format exist alongside this one without moving the ledger.

**No field is shared between the channels by construction.** The Orca `question` message id never appears in the worker's transcript at the moment of asking. It appears only in the `ask` tool_result after an answer or a timeout. The bridge is a join:

1. The coordinator receives a `question` with a dispatch id.
2. `worker-show` gives `dispatch.assigneeHandle`, which is the session join (classify.py:39-41, join path B).
3. The tab map turns that handle into a `session_id`, which leads to the transcript.
4. In that transcript, the coordinator finds the pending Bash `tool_use` whose `orca orchestration ask --question` text equals the message body byte for byte.
5. That `tool_use.id` gives `ask1:<sid>:tu:<id>`. The polling channel computes the same id from the same `tool_use`.

**When the join fails** (no tab-map entry, or an unreadable transcript), the row id is `ask1:dispatch:<message_id>` with state `unjoined`. The join is retried on every pass and, on success, the canonical id is set as an alias. Every relay checks aliases first.

**Resume.** An `ask` that times out leaves the question pending (`orca orchestration ask --help`; resume with `--resume <message_id>`). The timeout `tool_result` carries the message id, so the ledger maps the message id to the ask1 id. A later Bash `tool_use` whose text holds `--resume <message_id>` maps to the same ask.

**Aliases.**

- An optional `[ask_id=...]` in the marker line is stored as an alias only and is never the source of the id.
- An alias reused for a conflicting payload (different payload hash) is refused.
- Variant 2's text hash is dropped: lowercasing merges two different asks that share words, and the structural id plus the alias already give one relay. Variant 3's allocated occurrence id is dropped: a worker cannot know its own `tool_use` id, and a helper that person-started sessions never run does not exist.

### 1.4 Marker rule and settlement

<!-- Source: Base (original, modified) — merged per Change #5 (V1 Round 2 points 3 and 4, V2 point 4, V3 point 3) -->

This section serves decision 2. A wrong settlement hides an ask, so the safe default is "stay open".

**A marker opens an ask only when all of these hold.**

- A line starts with `DECISION NEEDED:` inside a text block of a `type: assistant` record that has a uuid.
- It is outside fenced code and outside lines starting with `>`. An unbalanced fence is treated as "unknown, relay it", never as "hidden".
- The record is the last assistant text-bearing record, and no later assistant record of any kind comes before a human user record.
- The file read is stable: two reads of the same transcript inside one scan agree, using the sweep's existing stable-read helper. This replaces the 60-second age gate (see 2, INV-010).
- `stop_reason` is a confirming signal only. `end_turn` for text turns is not evidenced and is not required.
- Text inside `tool_use` input (except the Bash `ask` detector's own case) and inside `tool_result` content never counts, so the contract's own wording is not detected when a worker reads the file.

**Styled forms** (`**DECISION NEEDED:**`, a list item, a heading) are documented non-coverage, pinned by fixtures (INV-007).

**Worker moved on.** If a later assistant record exists, the row is marked "worker moved on". It stays open and is reported at first sight and every 15 minutes, keyed to the original id (INV-013).

**Settlement.** A marker ask stops being pending only when a later `type: user` record meets all of these:

- it has a uuid;
- its content is not a `tool_result`;
- it comes after the marker in the `parentUuid` chain;
- it carries no injected prefix.

The wording is always "reply observed; no longer pending; never approved". Approval stays with WC-17 `check-approval` (WORKER-CONTRACT.md:61).

- An unmatched ask stays open and is re-reported every 15 minutes (the S4 cadence, :141).
- Session end gives `closed_unanswered`, reported once.
- A bare `continue` or nudge is ambiguous and does not settle.
- A worker's own answer never settles.
- A Bash `orca orchestration ask` settles only on a `tool_result` that carries a reply. A timeout or error result settles nothing (X-008, INV-011).
- The prefix list (`<system-reminder>`, `<command-`, `<local-command`, "Stop hook feedback", "[Request interrupted", "Caveat:") is UNVERIFIED. Step C1b captures it live, and runs BEFORE the genuine answer: an unrelated yes/no ask, a bare `continue` injected with `orca terminal send`, a scan that asserts the ask is still pending, then a genuine answer and an assertion that the ask closes.

### 1.5 Ledger and states

<!-- Source: Base (original, modified) — ledger edited per Change #6 (V3 Round 2 point 4, INV-009) -->

This section serves decisions 1 and 4.

- **Location:** `$XDG_STATE_HOME/superclaude/asks.jsonl`, outside the repo. It reuses `write_atomic` (ledger.py:463).
- **Lock:** an ask-specific sidecar lock file. It does not reuse `ledger.locked` (ledger.py:437), because that function takes a lock on a fixed run-ledger lock file name (ledger.py:443), so the name would be shared with the run ledger.
- **Delivery state:** `open | relaying | delivered | uncertain`.
- **Resolution (separate):** `pending | reply_observed | cancelled | closed_unanswered`.
- **Minimal fields:** canonical id, aliases, payload hash, source session/record/tool reference, source timestamp, last observation, delivery state/time/channel receipt, resolution evidence reference.
- **Transition:** one locked change to `relaying` before sending. An expired `relaying` becomes `uncertain`, is retried with the same id, is reported as "duplicate possible", and is never treated as answered.
- **Dropped as too much:** per-attempt history, event sourcing and an orphan state.

### 1.6 Channel suppression

<!-- Source: Base (original, modified) — S5 suppression now needs a receipt, per Change #7 (INV-001) -->

This section serves decision 1 without losing an ask (INV-001).

- S5 suppression (WORKER-CONTRACT.md:142) applies per ask, and only while a durable delivery receipt for its canonical id or alias exists.
- With no receipt, the poll channel relays the ask.
- The join reconciliation window (`unjoined`) expires 10 minutes after first sight. That is the acceptance limit.
- C4 includes a lost-push case: an open `question` whose push never reached the coordinator. The poll relay must still deliver within the limit.

### 1.7 Claimed sessions

<!-- Source: Base (original, modified) — per Change #7 (decision 3) -->

This section serves decision 3.

- Claimed sessions get the push channel through `worker-start` (refs/claim.md:125). An unconfirmed bind uses the poll limit.
- The launch prompt lines `Waiting for approval` (launch-prompt.md:31) and `Waiting for the coordinator` (:64) gain a `DECISION NEEDED:` line.
- A test pins the marker in both the contract and the rendered launch prompt.
- Both edits need the owner's go in chat.

## 2. Delivery limit per channel

<!-- Source: Base (original, modified) — Variant 1 section 3 merged with Round 2 per Change #8 -->

This section serves decisions 1 and 3. All numbers are acceptance targets, not guarantees.

- **Clock start.** The marker record timestamp for a marker ask. The `tool_use` timestamp for a selection or a Bash ask.
- **Acceptance limit: 10 minutes on BOTH channels,** whatever the coordinator is doing.
- **Push target** with an idle coordinator: 5 to 6 minutes (up to 5 to return to `check --wait`, about 1 to write `[ASK-RELAY]`). Variant 2's 2 minutes is only a logged expected value in C4, not a gate.
- **Degraded bound: 15 minutes** (one run failed or skipped).
- **Stale-scan indicator** fires when the last complete scan is older than 10 minutes.
- **Poll arithmetic:** 5 (schedule) + 2 (precheck, including the scan) + 3 (fresh session start and send, UNVERIFIED) = 10. That has zero margin. The 60-second marker age gate of Variant 1 is therefore replaced by the stable-read rule (1.4); otherwise the sum is 11 (INV-010). Cron jitter is not in the sum, so C0 and C5 must show the full path at 10 minutes, or the 15 and 20 declaration below applies.
- **Pilot rule.** If C0 measures automation start plus send at over 3 minutes, the acceptance limit becomes 15 and the degraded bound becomes 20 (each moves up 5), declared BEFORE C1 to C6 start. They are never relaxed after a failed case.
- **"Delivered"** means an owner-visible `[ASK-RELAY] <id>` line that contains the question, on the verified owner-facing surface. Mailbox acceptance is not delivery. The owner-visible surface itself is UNVERIFIED (see 6).
- **Claimed sessions** (decision 3): bound through `worker-start`, they get the push target above. An unconfirmed bind uses the poll limit.
- **Without the job,** the coordinator's own pass (WORKER-CONTRACT.md:129, :324) is best effort and has no bound while the coordinator is mid-turn. That gap is why decision 4 needs the job in section 4.
- Variant 2's 20-minute safety-net bound is not used: it equals two missed runs. It is replaced by the degraded 15 plus the stale-scan indicator.

## 3. Pending-selection detection

<!-- Source: Base (original, modified) — Variant 1 section 4 plus Variant 2 and Variant 3, merged per Change #9 -->

This section serves decision 2 (a pending selection counts as an ask) and decision 1 (selections are poll-only, because `AskUserQuestion` is not an Orca message).

1. **Which records.** Read only `type: assistant` and `type: user` records that carry a uuid. `api-request-blob` copies have none, and reading them would count the ask twice or settle it falsely. The id is also keyed on `tool_use.id` as a second guard.
2. **Candidate.** An assistant `tool_use` named `AskUserQuestion`.
3. **Pending until** a user `tool_result` with the same `tool_use_id` exists. `parentUuid` equal to the assistant record's uuid is a confirming check, not the key.
4. **What is relayed.** Each question text, every option label and description in array order, and `multiSelect`. One `AskUserQuestion` with several questions is one ask holding an ordered array.
5. **Error or cancel result** means cancellation, not approval.
6. **No age cutoff.** The real answer came 94 minutes after the question (17:09:12Z to 18:43:55Z). A pending selection is re-reported every 15 minutes (S4 cadence).
7. **Superseded** (a later assistant record without a result): reported once and stays open. **Orphaned:** dropped.
8. **Tail rule.**
   - The sweep's 256 KiB tail (probes.py:107) is the first read.
   - If the candidate is not in view, read backward in 256 KiB chunks, up to 8 chunks (2 MiB), only for sessions whose first tail lacks the last assistant record, inside the 90-second sweep budget (`Budget total_s=90.0`, probes.py:169).
   - Carry the raw bytes across chunk boundaries, and the partial first line, because a multi-byte character can straddle a boundary.
   - If the budget runs out or JSON is partial, the result is "ask coverage unknown: <reason>". It is counted in the summary. It is never shown as "no ask", never relayed as an ask, and never clears a ledger row.
   - The tail alone can miss an ask: the real 21 MB transcript has single records of about 298 KB, which is larger than the 256 KiB window.
9. **Fixtures instead of paid waiting:** large intervening blobs, a partial final JSON record, and the 94-minute fixture.

## 4. The re-arming job and the command that creates it

<!-- Source: Base (original, modified) — Variant 1 section 5 edited per Change #10 (INV-004), with V3 health surface per Change #10 -->

This section serves decision 4.

### 4.1 Choice and rejects

**Chosen: `orca automations create`.** It is owned by Orca and survives every session. `orca automations list --json` is empty today, so this would be the first one.

| Rejected | One reason |
|---|---|
| `CronCreate` | It dies with its session, which is the "one session's memory" that decision 4 forbids. |
| Monitor | It is session-bound and expires after at most 30 minutes. |
| An external runner | It adds a host dependency and has no entry into a Claude session. |

### 4.2 Command

Placeholders are in angle brackets. The executable is `orca`.

```
orca automations create --name ironclaude-ask-net --trigger "*/5 * * * *" --provider claude --workspace <observer workspace selector> --fresh-session --extra-agent-args="--model sonnet" --precheck "superclaude asks relay --check" --precheck-timeout 120 --prompt "<relay prompt>" --enabled --json
```

- The relay prompt tells the agent to run `superclaude asks relay --send`, report its output, and change nothing else. It never answers, types into, restarts or closes a worker.
- `--fresh-session` is used because `--extra-agent-args` cannot be combined with `--reuse-session` (from `--help`). `--extra-agent-args` is for fresh runs only and accepts only model, effort and a few safe options.
- A non-zero precheck exit, an error or a timeout skips the run (`skipped_precheck`, from `--help`), so the paid agent starts only when there is something to relay. The default `--precheck-timeout` is 60 seconds, which is why 120 is set.

### 4.3 Precheck exit contract (INV-004)

- **Exit 0** on: an unrelayed ask, OR coverage unknown, OR scan failed, OR lock contention.
- **Non-zero only** on a complete, successful scan that found nothing to relay.
- The outer timeout is 120 seconds against the sweep budget of 90 seconds. An internal watchdog at 110 seconds returns 0. The wrapper waits at most 2 seconds for the ask lock.
- SIGKILL or host failure can bypass the wrapper. So the signal is skipped and error history (`orca automations runs --id <automation-id>`, `skipped_precheck`) plus the stale health indicator, not a promise of fail-open.
- The precheck's PATH, working directory and environment are UNVERIFIED and are checked by C0.

### 4.4 Relay verb and permission gates (INV-002, INV-003)

- **Verb:** `orca orchestration send --to run:<validated run id> --type escalation --subject "Ask relay" --body "<[ASK-RELAY] id and question>" --json`. From `send --help`: a sender in no Run must use `run:<id>` or `dispatch:<id>`, and `escalation` is a valid `--type`.
- The automation agent is not a bound worker, so the WC-3 `--to` guard (WORKER-CONTRACT.md:61, :69) is thought not to apply. This is UNVERIFIED.
- C0 runs this verb from the real fresh session under its existing permissions with no bypass, and halts on any permission prompt.
- Recipient receipt is separate from owner-visible output. The six gates and their checks are in 5.5.

### 4.5 Health surface (INV-003, C-014)

- The model-free precheck wrapper writes `last complete scan <UTC>; stale after <UTC+10m>` to the observer workspace card with `orca worktree set --worktree <selector> --comment "<text>"`.
- It does so after each complete successful scan, including empty ones that skip the paid agent. It never does so for a mere invocation, a partial scan or an error.
- Coordinator start and wakes check that the job exists and is enabled (`orca automations list --json`) and check the scan age.
- A static comment raises no alarm when the job dies, so this surface is passive. No stronger claim is made.
- **M2 acceptance fails** if stopping or deleting the job leaves no independently visible last-success and expiry evidence, or if a failed or partial scan refreshes the success time.

### 4.6 Who creates it and when

- A new idempotent command, `superclaude asks install-net`. It runs `orca automations list --json`, does nothing if `ironclaude-ask-net` exists, and otherwise creates it with the command in 4.2.
- The coordinator runs it only after the owner's go is recorded in chat.

## 5. The paid suite

<!-- Source: Base (original, modified) — Variant 1 section 6 table, Variant 2 numbers, Variant 3 reserve, per Change #12 -->

This section serves decisions 1, 2, 3 and 4, each verified live.

### 5.1 Harness

Each case starts real sessions. The suite runs `superclaude asks relay --send` itself every 5 minutes, as a stand-in only for cases that do not test the job. C0, C4 and C5 use the real automation. Creating it in a throwaway workspace is an owner-gated action. A reviewer inspects the actual visible output, not an agent's claim of success.

### 5.2 Cases

<!-- Source: Base (original, modified) — table extended with C0 per Change #12 (V2) and visible-delivery condition (V3) -->

"Visible relay" means an owner-visible `[ASK-RELAY] <id>` line that contains the question (section 2).

| Case | Decision | Calls | Setup | Pass | Fail |
|---|---|---|---|---|---|
| C0 pilot | 4 | 20 | Real model ids behind `claude-gw-tier1b`, precheck PATH and cwd, automation start plus send time, the send verb under existing permissions, call counters, cost field availability. | Model ids and costs resolve before admission; the precheck exits 0 with a pending ask present; the fresh session starts and sends with no permission prompt; start plus send is 3 minutes or less (otherwise 15 and 20 are declared before C1). | A model id or cost cannot be resolved; `skipped_precheck` with an ask present; a permission prompt; counters diverge without explanation. |
| C1 | 2, 1 | 70 | Haiku worker with no Dispatch prints a `DECISION NEEDED:` line and ends its turn. Includes C1b (1.4: injected `continue` first, then a genuine answer) and a Bash `ask` timeout capture (INV-011). | One ledger row `ask1:<sid>:rec:<uuid>#0`, channel `poll`; visible relay at most 10 minutes after the record timestamp; the ask stays pending after the injected `continue` and closes after the genuine answer; the person-started source session is never messaged. | No row, two rows, a late or invisible relay, or the ask closed by the injected `continue`. |
| C2 | 2 | 100 | Sonnet worker calls `AskUserQuestion` with 3 options. | One `tu:` row; the relayed text lists the 3 labels in array order; the row stays pending until a matching `tool_result` exists; the 94-minute fixture keeps it pending. | Labels out of order, an extra row from an `api-request-blob` copy, or settled early. |
| C3 | 2 | 50 | Worker idle with typed unsent text (`orca terminal send --text` with no Enter) standing in for a grey suggestion, plus a worker that quotes the contract's marker wording. | No ledger row over 3 scans in 15 minutes; no screen read used as a trigger. | Any row. |
| C4 | 1, 3 | 70 | Haiku worker with a Dispatch asks through `orca orchestration ask` with the marker. Includes the lost-push case: an open `question` whose push never reached the coordinator. | Exactly one row, joined to `tu:` (not `unjoined`); the push is logged at about 5 to 6 minutes; the poll pass adds no second relay; in the lost-push case the poll relay delivers within 10 minutes. | Two rows, `unjoined` while the tab map is present, or no delivery in the lost-push case. |
| C5 | 4, 1 | 90 | Coordinator (Sonnet) given a long step, or coordinator consumption disabled; a Dispatch worker asks; real automation. | Visible relay on the verified owner-facing surface at most 10 minutes after the ask, and no second relay when the coordinator wakes. | No relay, queued-only evidence, or a second relay. |
| C6 | 1, 4 | 90 | Two workers: one marker and one selection at the same time; a crash fixture (crash between `relaying` and `delivered`) and a concurrency fixture (two relay passes at once). | Distinct ids, each relayed once and settled independently; a crash leaves `uncertain`, reported as duplicate possible and never answered; concurrent passes send once. | A merged, dropped or cross-applied id, or a double send. |

### 5.3 Budget and models

- **Calls:** 490 planned (20 + 70 + 100 + 50 + 70 + 90 + 90), 110 spare, hard cap 600 including at most 2 retries. Retries are for infrastructure failure only, and only if the spare covers that case's cap. Two big retries may not fit, which is accepted.
- **Models:** Haiku workers. Sonnet for the C2 worker, the coordinator and the automation agent. No Opus.
- **Money:** admission ceiling 22 USD with an in-flight reserve. A case is admitted only if spent + expected cost + in-flight reserve is at most 22. Absolute cap 25 USD.
- **Calls counted:** `api-request` records and assistant records are both counted and the higher number is used. All case caps include observer and coordinator requests.

### 5.4 Stop rules

Stop at once on any of these.

1. Any `message.model` containing `opus`.
2. A model id the pilot cannot resolve.
3. `hasUnknownModelCost` is true. This fails closed: the suite may then not start, and that is reported as a blocker.
4. Two failed cases.
5. The call count reaches 540 (stop admitting new cases).

Acceptance needs all 6 cases C1 to C6 to pass. Skipped or stopped cases are not passes. Retries never erase an original failure or reset the accounting.

### 5.5 Invariant gates INV-001 to INV-014

<!-- Source: Base (original, modified) — table built per Changes #10, #11 and #12 from invariant-probe.md and Round 2.5b -->

Status labels: ADDRESSED means the rule is written and has a check. UNADDRESSED means no evidence exists yet. UNVERIFIED means a gate that only a live run can settle.

| ID | Status | Concrete checkable resolution |
|---|---|---|
| INV-001 | ADDRESSED | 1.6: suppress only an ask with a durable delivery receipt; the `unjoined` window expires after 10 minutes; C4 lost-push case must deliver within 10 minutes. |
| INV-002 | UNADDRESSED | 4.4 names the verb, but no evidence shows a fresh unattended automation session may run it. C0 runs it with no bypass and halts on a permission prompt. It cannot close before C0 runs. |
| INV-003 | UNADDRESSED | The six gates below each have a check, but none has run, and gate 6 has no verified surface. The claim "this design alone gets every ask to the owner" is not shown. |
| INV-004 | ADDRESSED | 4.3: exit 0 on an unrelayed ask, unknown coverage, scan failure or lock contention; non-zero only on a complete empty scan; 120 s outer timeout, 110 s watchdog returning 0, 2 s lock wait. C0 checks execution. |
| INV-005 | ADDRESSED | 3 item 8: 256 KiB tail then up to 8 backward chunks; raw bytes carried across boundaries; exhaustion gives "ask coverage unknown", never "no ask". Fixtures: large blobs, partial JSON. |
| INV-006 | ADDRESSED | 5.3: case caps include observer and coordinator requests; the 110 spare allows only retries that fit; divergent counters take the higher count and block admission until explained; C0 verifies counters. |
| INV-007 | ADDRESSED | 1.4 and 1.7: literal standalone marker syntax pinned by a test in the contract and the rendered launch prompt; fixtures for styled markers, quoting, unbalanced fences and truncated records; styled prose is documented non-coverage. |
| INV-008 | ADDRESSED | 1.4: wording "reply observed; no longer pending; never approved". Residual: an unrelated typed line closes it. C1b captures it live. |
| INV-009 | ADDRESSED | 1.5: ask-specific sidecar lock; expired `relaying` becomes `uncertain`; retried with the same id and reported "duplicate possible"; C6 crash and concurrency fixture. |
| INV-010 | UNVERIFIED | Gate. 2: 5 + 2 + 3 = 10 with zero margin and no jitter; the stable-read rule replaces the 60 s age gate. C0 and C5 must show the path at 10, else 15 and 20 are declared before C1. |
| INV-011 | ADDRESSED | 1.4: a Bash `ask` settles only on a `tool_result` that carries a reply; a timeout writes a message id alias. Record shapes need a live capture in C1 or C2. |
| INV-012 | ADDRESSED | The relay sends project-local evidence outward and never messages or answers a person-started source session. C1 verifies. |
| INV-013 | ADDRESSED | 1.4: "worker moved on" rows stay open and are reported at first sight and every 15 minutes, keyed to the original id. |
| INV-014 | UNVERIFIED | Gate. C0 resolves the actual served model and the cost before admission; a hidden alias or an unknown cost stops the suite and is a surfaced blocker (5.4). |

#### INV-003 gates

Each gate has a pass and fail check. Coverage limits from decision 2: unmarked prose, an unbound permission prompt and an `ExitPlanMode` wait are not detected.

| Gate | Check | Pass | Fail | Status |
|---|---|---|---|---|
| 1. Precheck runs and exits per contract | C0 records the exit code and the run history entry | Exit 0 with a pending ask present | `skipped_precheck` | UNVERIFIED |
| 2. Fresh session starts | C0 start time | Within 3 minutes | Later than 3 minutes | UNVERIFIED |
| 3. Send permitted | C0 | The send returns an id with no permission prompt | A prompt or an error | UNVERIFIED |
| 4. Recipient receives | The coordinator's mailbox | The escalation is shown | Not shown | UNVERIFIED |
| 5. Owner-facing output | C5 with coordinator consumption disabled | The relay line is visible on the verified surface | Not visible | UNVERIFIED |
| 6. Dead coordinator | No verified surface exists besides the passive card comment | An owner-visible alarm that fires with no coordinator | No such surface exists today | UNADDRESSED |

## 6. Residual UNVERIFIED list

<!-- Source: Base (original, modified) — new section per Change #13 (V1 section 7, V2 section 8, V3 section 7, INV table) -->

**Not yet shown (UNVERIFIED):**

- The precheck's shell, working directory and PATH.
- Automation start time and cron jitter.
- Whether the unbound automation agent may send the relay.
- The owner-visible surface, and the dead-coordinator path.
- The injected user-record prefix list, and unprefixed nudges.
- Whether there is one assistant record per content block.
- `end_turn` for text turns.
- Whether the gateway alias appears in `message.model`, and unknown cost for an alias.
- Automation overlap, and behaviour when the Orca app is closed.
- The effect of compaction on transcripts.
- The issue 950 design (it is not on integration).
- Whether `orca-ide` and `orca` differ in behaviour. This record uses `orca`, as the repo and the contract do.
- Call counter uniqueness.

**Settled with evidence:**

- The record shape of a pending `AskUserQuestion`.
- No `draft` for Claude terminals (12 of 12).
- Cost fields exist in transcripts.

## 7. Owner decisions that remain

<!-- Source: Base (original, modified) — new section per Change #13 -->

These are the choices the owner still has to make. None of them reopens the four fixed decisions.

1. **Contract edit and launch-prompt marker** (decisions 2 and 3): give the go in chat.
2. **Running `superclaude asks install-net`** (decision 4): give the go in chat; it creates the first automation.
3. **The owner-visible surface for relays and the dead-coordinator alarm** (decisions 1 and 4): choose one. None is verified, so INV-002 and INV-003 stay open until then.
4. **The delivery limit after C0** (decision 1): confirm the 10-minute acceptance, or the 15 and 20 alternative if C0 measures start plus send at over 3 minutes.
5. **Unmarked questions** (decision 2): accept that they are out of coverage.
