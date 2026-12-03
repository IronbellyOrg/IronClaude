---
variant: 1
persona: architect
focus: maintainability and extension scaffolding
issue: 980
written: 2026-12-02
---

# Issue 980: how to build the four fixed decisions (architect variant)

The four owner decisions of 2026-12-02 are fixed. This record compares only how to build them. The design rule throughout: **the transcript is the one source of truth for an ask**. Every channel is an index into it, and each new detector or channel plugs in at one named point.

## 1. The five build options

| Option | Verdict | Reason (code or evidence) |
|---|---|---|
| A. Transcript-marker polling of every open session | **Chosen as the floor (polling channel)** | The sweep already reads the tail of every open session's transcript with no Orca verb (`read_transcript_tail`, probes.py:952; 256 KiB cap, probes.py:107). `TranscriptTail` (models.py:167) keeps only timestamps today, so the change is a parser on bytes the sweep already holds, and `ALLOWED_ORCA` (probes.py:54) stays as it is. Claude Code writes the transcript whether or not the worker remembers anything. |
| B. Worker-side relay file read by the sweep | Rejected | It adds a second record of the ask that the worker must remember to write: the same failure as a forgotten marker, plus a new write path. Person-started sessions do not follow the contract, so they would never write it. |
| C. Hook writer on the issue 950 `cap_reached` row | Rejected as a trigger; kept as a later accelerator | `cap_reached` appears nowhere in `src/superclaude/cli/sweep/` or the hook on this branch. `worker-stop-guard.sh` is log-only, exits at once when `ORCA_TERMINAL_HANDLE` is unset (line 29), and writes `pending_ask: "unknown"` and `ask_message_id: null` (lines 239, 245). It never sees a session that has no Orca terminal handle, which is exactly the gap. |
| D. Coordinator-loop screen watcher | Rejected | `draft` was absent in 12 of 12 Claude terminal reads, and prompt text shows inline as `❯ <text>` (transcript-evidence.md section 2). A grey suggestion, a placeholder and typed input look like an ask, and the constraint forbids a screen trigger. |
| E. Start every worker as a Dispatch | Rejected as the only mechanism; used for claimed sessions | Person-started sessions are never messaged (WORKER-CONTRACT.md:324, WC-16), so they cannot become Dispatches. PR 968's `worker-start` path does bind `/sc:issue --claim` sessions, so E is the push channel for decision 3 and A covers everything else. |

## 2. Mechanism and ask id

**Shape.** There are three units, each with one job:

1. `cli/sweep/asks.py` (new, pure): `detect_asks(records) -> tuple[Ask, ...]` over the parsed tail. It holds a small, ordered tuple of detectors: `MarkerDetector`, `SelectionDetector` and `OrcaAskDetector`. Extension point: a new kind of ask is one more entry in that tuple. Nothing else changes.
2. Sweep integration (read-only): `TranscriptTail` gains `pending_asks`. A new `Rule("pending_ask", ...)` sits directly after `waiting_signal` in `RULES` (classify.py:346) and returns waiting kind `"a"`, so the existing "waiting on a person" section of the report (report.py:240) and `to_json` carry asks with no new report path.
3. `cli/asks/` (new, not part of the sweep): `superclaude asks relay` reads the sweep's JSON, keeps the dedupe ledger and sends. All writes and the Orca `send` call live here, so the sweep's read-only tests stay green.

**Id format (version 1).**

```
ask1:<session_id>:tu:<tool_use.id>                 # AskUserQuestion, or a Bash `orca orchestration ask`
ask1:<session_id>:rec:<assistant record uuid>#<n>  # n-th `DECISION NEEDED:` line in that record's text
```

- `session_id`: the transcript file stem, which equals the record's `sessionId`.
- `tool_use.id` comes from the `tool_use` content block. The record `uuid` comes from the `type: assistant` record. `api-request-blob` copies have no `uuid` (transcript-evidence.md section 1), so they can never mint an id.
- The `ask1` prefix lets a later format exist alongside this one without migrating the ledger.

**The two channels share no field.** The Orca `question` message id never appears in the worker's transcript at the moment of asking. It shows up only in the `ask` tool_result, after the answer or a timeout. The bridge is a join, not a shared key:

1. The coordinator receives a `question` with a dispatch id.
2. `worker-show` gives `dispatch.assigneeHandle`, which is the `session_join` (classify.py:39-41, join path B).
3. The tab map turns that handle into a `session_id`, which leads to the transcript.
4. In that transcript, the coordinator finds the pending Bash `tool_use` whose `orca orchestration ask --question` text equals the message body byte for byte.
5. That `tool_use.id` gives `ask1:<sid>:tu:<id>`. The polling channel computes the same id from the same `tool_use`, because `OrcaAskDetector` reads Bash tool_use input as well as text.

When the join fails (no tab-map entry, or an unreadable transcript), the id becomes `ask1:dispatch:<message_id>` and the ledger row is marked `unjoined`. The polling channel then suppresses any session whose Dispatch has an open `question` (S5, WORKER-CONTRACT.md:142), so a join failure cannot cause a double relay.

**Ledger.** The ledger is `$XDG_STATE_HOME/superclaude/asks.jsonl` and reuses `ledger.locked` (ledger.py:437) and `write_atomic` (ledger.py:463). It never lives in the repo. Each row records the id, the channel (`dispatch` or `poll`), the first time the ask was seen, the time it was relayed and the time it was answered. Each channel checks the ledger before it sends, so an ask is relayed at most once.

**Answered** means one of:

- `tu:` asks: a `type: user` record holds a `tool_result` with the same `tool_use_id`.
- `rec:` asks: a later `type: user` record is a human prompt, meaning its content is not a `tool_result`.

Nothing else counts as an answer, including a later assistant record or a coordinator message. This closes "a seen ask wrongly treated as answered".

**Marker rule.** A marker counts only when a line starts with `DECISION NEEDED:` inside a `text` block of a `type: assistant` record in the final turn, and that turn has ended (`stop_reason: end_turn`). Text inside tool_use input (except `OrcaAskDetector`'s own case) and text inside tool_result content never count. That keeps the contract's own wording from being detected when a worker reads the file.

## 3. Delivery limit per channel

Times are measured from the moment the worker's turn ends. For a Dispatch ask, that is the moment the worker blocks in `ask` (WC-14, WORKER-CONTRACT.md:66).

- **Dispatch push: 5 minutes.** The coordinator's `check --wait` wakes on `question` at once (WORKER-CONTRACT.md:120). The arithmetic: 0 for delivery to the mailbox, plus at most 5 for a coordinator that is between waits (its wait timeout is 300000 ms), plus less than 1 to relay it, rounded to 5. **When the coordinator is mid-turn, the limit becomes the polling limit below**, because the safety net does not wait for the coordinator.
- **Polling: 10 minutes.** The arithmetic: at most 5 between scheduled passes (`*/5` cron), plus 1.5 for the sweep's own time budget (`total_s=90.0`, probes.py:169), plus about 2 for the automation agent to start and run the relay (UNVERIFIED), plus about 0.5 to send, totals 9. Stated as 10.
- With the safety-net job off, the coordinator's own pass (WORKER-CONTRACT.md:129, :324) is best effort only: 10 minutes when the coordinator is idle, and no bound while it is mid-turn. That gap is why decision 4 needs the job in section 5.
- **Claimed sessions (decision 3).** Bound through `worker-start` (PR 968), they get the 5-minute push limit. If the bind is `uncertain`, they get the 10-minute polling limit. The launch prompt's `Waiting for approval` (launch-prompt.md:31) and `Waiting for the coordinator` (:64) lines gain a `DECISION NEEDED:` line, so both channels see those asks.

## 4. Detecting a pending selection (AskUserQuestion)

`SelectionDetector` works as follows. These are the evidence rules from transcript-evidence.md section 1.

1. It reads only records whose `type` is `assistant` or `user` and that have a `uuid`. **Trap:** `api-request-blob` records carry a copy of the same `tool_use` and later of its `tool_result`. Reading them would count the ask twice, or settle it falsely. The `uuid` filter excludes them, and the id is keyed on `tool_use.id` as a second guard.
2. Candidate: a `tool_use` named `AskUserQuestion` in a `type: assistant` record with `stop_reason: tool_use`.
3. Pending: no `type: user` record holds a `tool_result` whose `tool_use_id` equals that id. The `parentUuid` equal to the assistant record's uuid is a confirming check, not the key.
4. Relay content: `input.questions[i].question`, plus every `options[j].label` in array order (case C2 checks the order), plus `multiSelect`.
5. **Stale-selection rule.**
   - Age alone never settles a selection. An answer came 94 minutes after its question, so a pending selection is re-reported every 15 minutes, the same cadence as S4 (WORKER-CONTRACT.md:141).
   - The selection is *superseded*, not pending, when a later `type: assistant` record exists with no matching `tool_result`. For example, the session was resumed or interrupted. A superseded selection is reported once as `superseded` and then closed in the ledger.
   - It is *orphaned* when the session's tab-map entry is gone and the transcript is unchanged for 30 minutes. An orphaned selection is reported once and never dropped silently.
6. Tail bound: while a selection is pending, the session writes only small records, so it stays inside the 256 KiB tail. If the candidate is not in the tail and `tail_complete` is false, the result is "could not determine", never "no ask".

## 5. The re-arming job (decision M2)

**Choice: `orca automations create`.**

- Claude Code `CronCreate` dies with its session, which is exactly the "one session's memory" that decision 4 forbids.
- A Monitor is session-bound for the same reason, and expires after at most 30 minutes.
- An external runner (issue 757) does not exist yet and adds a host dependency.
- An Orca automation is owned by Orca and survives every session. `orca automations list --json` returns `automations: []` today, so this would be the first one.

**The command.** The single file that creates it is a new subcommand, `superclaude asks install-net` (in `src/superclaude/cli/asks/net.py`). It is idempotent: it runs `orca automations list --json`, does nothing if an automation named `ironclaude-ask-net` exists, and otherwise runs:

```
orca automations create --name ironclaude-ask-net --trigger "*/5 * * * *" \
  --provider claude --workspace <coordinator worktree selector> --fresh-session \
  --extra-agent-args="--model <sonnet tier id>" \
  --precheck "superclaude asks relay --check" --precheck-timeout 120 \
  --prompt "Run: superclaude asks relay --send. Report its output. Change nothing else." --enabled
```

- `--check` exits 0 only when an unrelayed pending ask exists. A precheck that exits nonzero skips the run (`skipped_precheck`, per the `--help` text), so the paid agent starts only when there is something to relay.
- `--fresh-session` is used because `--extra-agent-args` cannot be combined with `--reuse-session` (from `--help`).
- Creating this job is an owner-gated action. The owner's go is recorded in chat before `install-net` runs. The coordinator's WC-16 pass stays as the faster path.

## 6. Paid suite (decisions 1 to 3, verified live)

**Harness.** Each case starts real sessions. The suite runs `superclaude asks relay --send` itself every 5 minutes, standing in for the automation; the real automation is not created. It reads the answers back from the ledger and the transcripts.

| Case | Setup | Pass evidence | Fail evidence |
|---|---|---|---|
| C1 | Haiku worker with no Dispatch prints a `DECISION NEEDED:` line and ends its turn | One ledger row `ask1:<sid>:rec:<uuid>#0`, channel `poll`, relayed at most 10 minutes after the record's `timestamp` | No row, two rows, or relayed late |
| C2 | Sonnet worker calls AskUserQuestion with 3 options | One `tu:` row; the relayed text lists the 3 labels in array order; the row stays pending until a matching `tool_result` exists | Labels out of order, an extra row from `api-request-blob`, or marked answered early |
| C3 | Haiku worker idle with a grey suggestion or typed text at its prompt, and no marker | No ledger row | Any row |
| C4 | Haiku worker with a Dispatch asks through `orca orchestration ask` with the marker | Exactly one row, channel `dispatch`, joined to `tu:` (not `unjoined`), within 5 minutes; the poll pass adds nothing | Two rows, or `unjoined` while the tab map is present |
| C5 | Coordinator (Sonnet) given a long step; Dispatch worker asks | Relayed by the poll pass at most 10 minutes after the worker's turn ends, and not duplicated when the coordinator later wakes | No relay, or a second relay |
| C6 | One worker emits two marker lines in one turn, and a second worker emits a selection at the same time | Three distinct ids (`#0`, `#1`, `tu:`), each relayed once | Merged or missing ids |

**Budget and models.**

- Haiku for workers. Sonnet for the C2 worker and for every coordinator. No Opus.
- Plan: about 70 calls per case, 420 in total, plus at most 2 retries (140), for at most 560 calls, under the cap of 600.
- Expected cost is about 19 USD, under the cap of 25.

**Stop rules, checked after every case and at each 5-minute tick.**

1. Stop at once if any `type: assistant` record's `message.model` contains `opus`.
2. Stop when the sum of the last `cost-state.totalCostUSD` per session reaches 22 USD. That leaves 3 USD for the session that is running.
3. Stop when the `api-request` record count reaches 560.
4. Allow at most 2 retries in total, each only for an infrastructure failure (the Orca start fails), never for a wrong answer.
5. If `hasUnknownModelCost` is true, treat the cost as unknown and stop (fail closed).

## 7. Risks and what I could not verify

1. **Unverified:** the precheck's shell, working directory and environment. Whether `superclaude` is on the precheck's PATH is not known.
2. **Unverified:** whether a gateway model alias makes `hasUnknownModelCost` true. If it does, stop rule 5 would end every run, and token counts times a price table would be needed instead.
3. **Unverified:** how to tell a human prompt apart from injected `type: user` records (system reminders, an automation prompt) when deciding a `rec:` ask is answered. A wrong guess here marks an ask answered too early. The detector should require content that is not a `tool_result` and not meta; the right meta fields still need a live capture.
4. **Unverified:** the 2-minute automation start time in the polling arithmetic.
5. The join depends on the tab map. A missing entry falls back to `unjoined` plus S5 suppression, which is safe but loses the shared id.
6. **Unverified:** whether an `orca orchestration send` from the automation's session to the coordinator's Run is accepted outside a Dispatch (WC-3 says a bound worker's `--to` is guarded). The relay target may have to be the owner's surface instead.
7. A worker that asks without the marker or a selection is not caught. That matches the fixed plan ("marker or pending selection only"), and C3 pins the opposite error (a false ask).
8. The marker text in the contract and launch prompt needs a test that pins it, and the contract edit needs the owner's go.
