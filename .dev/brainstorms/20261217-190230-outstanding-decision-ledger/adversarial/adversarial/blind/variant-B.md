---
variant: 2
persona: analyzer
topic: outstanding-decision ledger (issue 989)
source: .dev/brainstorms/20261217-190230-outstanding-decision-ledger/seed-brief.md
checked_at: aa218cd15 (worktree HEAD, issue-989)
---

# Specification variant 2 (analyzer): outstanding-decision ledger

Every `file:line` below was read in this worktree at aa218cd15. A claim I could not check is marked UNVERIFIED and no decision rests on it.

## 1. Summary and scope

Built:

- One append-only event log in JSON Lines (one JSON object per line) in the Coordinator checkout, `.dev/decisions/rollup.jsonl`. It is the one source of truth for owner asks and owner answers.
- One copy per worktree, `<worktree>/.dev/decisions/<worktree-name>.jsonl`, holding only that worktree's events. It is a projection: rebuildable from the roll-up and never read to decide status.
- Writers: the existing `asks` engine module (it already runs every 5 minutes) appends `asked` events and the worker-session `answered` events it can prove; one new command, `superclaude asks answer`, appends a chat or relay answer and reads the person's words from a transcript record itself.
- One read command, `superclaude asks outstanding [--if-changed]`, that folds the log into the outstanding list and prints it only when the list changed or when run without `--if-changed`.
- One new sub-bullet in the output style `pragmatic.md` that drops the DONE / NEXT table only for the reply that carries that command's output after an automated trigger.
- Two small fixes found by the root-cause trace: a damaged `asks.json` is kept and renamed instead of overwritten, and the worker-contract rule "a pending ask is re-reported every 15 minutes" is replaced by the change-only rule (needs the owner's go, section 13).

Not built: new ask detection (file questions are issue 917 Track C); the dashboard answer path (issues 727 and 726); the Decide pipelines (issue 917); a new engine module; a new wake; log rotation.

## 2. Root-cause analysis

The flow today, end to end, with the link that breaks at each step.

| Step | What happens | Evidence | Broken link |
|---|---|---|---|
| 1 Detect | `detect_asks` returns only OPEN asks from the transcript tail | `src/superclaude/cli/sweep/asks.py:338-373` | none for detection |
| 2 Settle | a marker ask is dropped as soon as ANY later human record exists; the settling record is not returned | `sweep/asks.py:115-121` | RC-1: the answer's evidence (record uuid, time, text) is thrown away at the moment it is seen |
| 3 Publish | the sweep JSON lists open asks; text goes through `sanitize`, which folds newlines and neutralises `\|`, HTML tags and links | `src/superclaude/cli/sweep/report.py:1037-1063`, `:796-811` | RC-2: the published question is not verbatim |
| 4 Record | `store.observe` creates a row per new ask id; a pending row missing from a complete scan becomes `reply_observed` | `src/superclaude/cli/asks/store.py:132-192`, `:170-191` | RC-3: "answered" is inferred from disappearance; no answer text, channel, answerer or time is stored (`store.py:12-16`) |
| 5 Record (damage) | `read_store` returns an empty ledger when the file is unreadable; `observe` then writes that empty ledger plus the current asks over the damaged file | `store.py:48-60`, `:132-133`, `:192` | RC-4: one damaged file erases every past row, and every open ask is new again, so it is relayed a second time (`store.py:78-85`) |
| 6 Relay | each pending, undelivered ask is sent once as `[ASK-RELAY] <ask id>` | `src/superclaude/cli/asks/relay.py:330-343`, `:462-483`; `store.py:209-228` | none; one send per id works |
| 7 Re-report | the contract orders a pending ask to be re-reported every 15 minutes | `src/superclaude/core/WORKER-CONTRACT.md:157`, `:183` | RC-5: repetition is a written rule, not a bug |
| 8 Show | the coordinator's outstanding list has no producer in code: a search for `outstanding decision` in `src/superclaude` finds only `coord_watch/changes.py:17,161`, which is about sweep rows; `coord_watch` excludes terminal asks from its decision set | `src/superclaude/cli/coord_watch/observation.py:80-83` | RC-6: the list the owner sees is rebuilt from the model's memory, so it goes stale and keeps answered items |
| 9 Format | every reply carries a DONE / NEXT table; the only exemption is the `/sc:sweep` summary | `src/superclaude/output-styles/pragmatic.md:41-45` | RC-7: an automated check that finds nothing still produces a full reply with a table |
| 10 Close (who) | `_is_human_reply` filters six injected prefixes and five nudges; the coordinator types copies of its replies into worker terminals with `orca terminal send --text` | `sweep/asks.py:35-44`, `:76-85`; `WORKER-CONTRACT.md:190`, `:192` | RC-8: text the coordinator typed is a user record with no injected prefix, so it can settle a marker ask; the contract says a relay typed into a terminal does not count (`WORKER-CONTRACT.md:61`) |
| 11 Close (which) | one human reply settles every earlier marker ask of the session | `sweep/asks.py:120` | RC-9: a reply to question B also closes question A |
| 12 Close (dispatch) | a Dispatch ask is settled by its own `tool_result`, which carries the coordinator's reply, not the person's | `sweep/asks.py:275-291` | RC-10: the coordinator's own word can make an ask `reply_observed`; WC-3 says a coordinator's own word never counts (`WORKER-CONTRACT.md:62`) |

Two facts that limit the design:

- Tick budget: the asks module has 45 s and its comment states the sum is 235 s of the 240 s tick (`src/superclaude/cli/asks/module.py:225`; modules listed in `src/superclaude/cli/engine/registry.py:13-17`). A new module has no room, so the ledger writer runs inside the asks module.
- `coord_watch` has never seeded or sent a wake on this host (`docs/developer-guide/sweep-engine.md:9`), keys rows by sweep row id, not ask id, and excludes terminal asks on purpose (`observation.py:80-83`). Building the change-only view on it would rest on an unproven path and change its decision set.

UNVERIFIED: whether Claude Code marks text typed with `orca terminal send` differently in the transcript (for example `isMeta`). The design does not rely on it either way (section 5 adds a fixed prefix). Root causes outside this issue: file-only questions and subagent transcripts are never scanned (survey gaps 1 and 2); the 4 MiB tail cap can push an ask out of view before its reply is seen.

## 3. Decisions

### 3.1 Source of truth

- Choice: two linked layers. The roll-up `rollup.jsonl` is the truth for asks and answers; `asks.json` stays the delivery index (one relay per ask id) and is not changed in shape. The link is the ask id plus `payload_hash`, copied into every `asked` event. Per-worktree files are projections of the roll-up.
- Evidence: `asks.json` lives outside any repo and is shared by every Run (`store.py:1-6`, `:39-45`); a damaged file is replaced by an empty one (`store.py:48-60`, RC-4), which is acceptable for a send-once index but not for the owner's answers. Worktrees are retired after merge, so a truth that lives only in a worktree is lost with it. The roll-up sits in the Coordinator checkout, which the owner named as the place for Decide's records (issue comment, item 4).
- Rejected: `asks.json` as truth (global, outside git, wiped on damage); per-worktree files as truth (lost on retire, and a fold over N live worktrees cannot see retired ones); a third store for answers (the brief forbids a second store).
- Falsified by: a retired worktree's answer that is missing from the roll-up after one tick; or the owner ruling that the roll-up must not live in the Coordinator checkout.

### 3.2 File format

- Choice: JSON Lines, append-only events `asked`, `answered`, `withdrawn`, `flagged`, `decided`; status is a fold (section 4). No header block: each line carries `v: 1`, which is the whole "frontmatter".
- Evidence: answers and questions hold commas, quotes and newlines, and options and Decide results are nested lists (research-deep.md section 1); time to answer needs the ask time and the answer time as separate facts, which an event per fact gives without rewriting a row.
- Rejected: CSV (needs RFC 4180 quoting for free text and flattening for options, research section 1); one mutable JSON record per ask (the history the owner asked to keep apart is overwritten, and concurrent read-modify-write needs a whole-file lock per edit like `asks.json`).
- Falsified by: a consumer that needs a field per ask that cannot be computed by folding the events of that ask.

### 3.3 How a worktree's file reaches the Coordinator branch

- Choice: the writer appends to the roll-up first, then to the worktree file, each under its own lock, never nested. Each tick the asks module copies any roll-up event of a live worktree that its file lacks (by `event_id`). The roll-up is committed by the coordinator on the `Coordinator` branch with its next commit; no ledger code stages or commits anything.
- Evidence: the engine passes the checkout only as `ctx.root` (`docs/developer-guide/sweep-engine.md:29`, `:45`); sweep rows carry `worktree_path` (`src/superclaude/cli/sweep/models.py:179`, seen by grep). Writing the central copy first means a crash between the two appends loses only the projection, which the next tick repairs.
- Rejected: copy at closeout (a skipped or failed closeout loses the answers); a read-time roll-up that never writes (nothing is ever saved in the Coordinator branch, which the owner asked for).
- Falsified by: an event present in a worktree file and absent from the roll-up (the order makes that impossible unless a writer skipped the roll-up).
- UNVERIFIED: that the host cron line passes the Coordinator checkout as `--root`. The roll-up path is `<ctx.root>/.dev/decisions/rollup.jsonl`; the plan must check the host cron line once and stop if it names another checkout.

### 3.4 Matching a worker-session answer to its question

- Choice: a human record R in session S closes ask A only when one of these holds, checked in this order: (1) A is a selection and R is A's own `tool_result` (match `tool_result`); (2) R names A's short code `q-<6 hex>` or A's alias (match `explicit_pointer`); (3) A is the only entry of S that is open and whose ask record comes before R in record order (match `single_open`). Otherwise the tick writes one `flagged` event with reason `ambiguous_reply`, naming every candidate; every candidate stays open.
- Evidence: RC-9 (`sweep/asks.py:120` closes all earlier asks); research section 4 (LangGraph strict resume: mismatch means stop; email threading: trust an explicit pointer, never guess).
- Rejected: "newest ask wins" (answers to an older question close the wrong entry); "a reply closes all earlier asks" (today's rule, RC-9); matching by text similarity (a guess, cannot be checked).
- Falsified by: a test transcript with two open marker asks and one reply naming no code that ends with either entry closed.

### 3.5 Who may close, and how "human, not injected" is decided in code

- Choice: three closers, one per WC-3 channel. (a) The asks module, for `worker_session` answers only, when R passes `_is_human_reply` extended with three prefixes (`[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]`). (b) `superclaude asks answer --channel chat|relay`, run by the coordinator, which reads the person's words itself from `--transcript <path> --record <uuid>` and refuses a record that fails `_is_human_reply`. (c) `--channel dashboard`, refused in code until the dashboard answer path is released. Dispatch asks (`tu:` with a Bash `orchestration ask`) are never closed by their `tool_result`.
- Evidence: WC-3 channels and what never counts (`WORKER-CONTRACT.md:60`, `:62`); dashboard timing (`:63`); RC-8 and RC-10.
- Rejected: the coordinator types the owner's quote as a CLI argument (the quote is then the agent's copy, which can drift from the owner's words); trusting `reply_observed` from `asks.json` (RC-3).
- Falsified by: any `answered` event whose `answer` text differs from the text of its evidence record.

### 3.6 Where the change-only view lives

- Choice: in the coordinator's own check, as the command `superclaude asks outstanding --if-changed`, with its last-shown fingerprint in `$XDG_STATE_HOME/superclaude/decisions-view.json`. New asks keep arriving by the existing `[ASK-RELAY]` send; no new wake.
- Evidence: no tick budget for a new module (`asks/module.py:225`); `coord_watch` excludes terminal asks and has sent no wake yet (`observation.py:80-83`; `sweep-engine.md:9`); the coordinator already runs `superclaude asks net-status` at every start, wake and wait timeout (`WORKER-CONTRACT.md:165`), so one more command at the same moments adds no new trigger.
- Rejected: inside `coord_watch` (changes its decision set and depends on an unproven send); a new `ledger` engine module (no budget, and a second wake).
- Falsified by: a wake handled by the coordinator in which the list changed and the command printed nothing.

### 3.7 DONE / NEXT exemption wording

- Choice: one sixth sub-bullet in `pragmatic.md`, the "decision-view exception", worded in section 7, narrower than the sweep exception: it applies only to a reply whose turn was started by an automated message or timer, and the reply holds the command's stdout and nothing else.
- Evidence: RC-7; the style allows only the sweep exception and says there is no general exemption for coordinators (`pragmatic.md:41`, `:44`); the drift test pins five lines and that sentence (`tests/commands/test_sweep_command.py:552-564`, `:385-389`).
- Rejected: a general coordinator exemption (contradicts `pragmatic.md:44`); a fixed "nothing changed" line (that is the empty-decision notice the owner wants gone).
- Falsified by: a reply to a message the person typed that omits the table under this exception.

### 3.8 Decide and dashboard fields in version 1

- Choice: the dashboard reads the fold (section 8) and writes later through `superclaude asks answer --channel dashboard`; Decide writes `decided` events whose fields are optional and marked provisional. Readers ignore unknown event names and unknown fields.
- Evidence: Decide formats exist only in the 917 worktree (accuracy-check row 11); no dashboard write path exists (accuracy-check row 13).
- Rejected: copying `decide-result/1` fields now (they may change before 917 merges); a separate dashboard table (the brief forbids a second store).
- Falsified by: issue 917 merging a result field that cannot be held in a `decided` event without changing `v`.

## 4. Record format v1

One JSON object per line, UTF-8, ending in `\n`. Times are `YYYY-MM-DDTHH:MM:SSZ` (the format of the engine state record, `src/superclaude/cli/engine/state.py:91`). Text fields hold the raw text, JSON-escaped; display code sanitizes, the file never does (fixes RC-2 for answers).

Fields on every line:

| Field | Type | Meaning |
|---|---|---|
| `v` | int, always 1 | record version |
| `event` | `asked` \| `answered` \| `withdrawn` \| `flagged` \| `decided` | what happened |
| `event_id` | str | deterministic, so a repeated observation writes nothing (section 11) |
| `ask_id` | str | `ask1:<session>:rec:<uuid>#<n>` or `ask1:<session>:tu:<id>` (`WORKER-CONTRACT.md:75`); `flagged` uses the first candidate |
| `at` | time | when the line was written |
| `by` | str | writer: `engine:asks`, `coordinator:<name>`, `dashboard:<login>`, `decide:<config>` |

`asked` adds: `code` (str, `q-` plus the first 6 hex of sha256 of `ask_id`), `worktree` (str or null), `session` (str), `dispatch` (str or null), `kind` (`marker` \| `selection` \| `dispatch`; `file` reserved for issue 917 Track C), `question` (str), `options` (list of `{label, description}`), `payload_hash` (str, the same hash as `store.payload_hash`, `store.py:63-70`), `asked_at` (time of the ask record, else `asks.json` `first_seen`), `category` and `complexity` (str or null until issue 1298 defines them).

`answered` adds: `answer` (str, the person's words as recorded), `channel` (`chat` \| `worker_session` \| `relay` \| `dashboard`), `answered_at` (time of the evidence record), `match` (`tool_result` \| `explicit_pointer` \| `single_open` \| `named_by_cli`), `payload_hash` (copied from the `asked` event at write time), `evidence` (`{record_uuid, transcript}` for chat and worker_session; `{record_uuid, transcript, coordinator}` for relay; `{answer_row_id, person_id}` for dashboard).

`withdrawn` adds the same fields as `answered` plus `reason` (str); the evidence must be the person's words asking to drop the question.

`flagged` adds: `reason` (`ambiguous_reply` \| `hash_mismatch` \| `evidence_lost` \| `answered_twice`), `candidates` (list of ask ids), `evidence` (`{record_uuid, transcript}`), `excerpt` (first 200 characters of the reply).

`decided` adds (provisional until issue 917 merges): `pipeline` (`quick` \| `standard` \| `deep`), `config` (str), `answer` (str), `tokens` (int or null), `seconds` (number or null), `result_ref` (path of the `decide-result/1` file or null).

`event_id` rules: `asked:<ask_id>`; `answered:<ask_id>:<record_uuid or answer_row_id>`; `withdrawn:<ask_id>:<record_uuid>`; `flagged:<reason>:<record_uuid>`; `decided:<ask_id>:<pipeline>:<config>`.

Example lines (wrapped here only by the reader's screen; each is one line in the file):

```jsonl
{"v":1,"event":"asked","event_id":"asked:ask1:6f1c:rec:9a2e#0","ask_id":"ask1:6f1c:rec:9a2e#0","at":"2026-12-17T19:10:05Z","by":"engine:asks","code":"q-3b7d10","worktree":"issue-989","session":"6f1c","dispatch":null,"kind":"marker","question":"Approve the plan at .dev/tasks/to-do/x/x.md?","options":[],"payload_hash":"5e0c...","asked_at":"2026-12-17T19:06:41Z","category":null,"complexity":null}
{"v":1,"event":"answered","event_id":"answered:ask1:6f1c:rec:9a2e#0:c41d","ask_id":"ask1:6f1c:rec:9a2e#0","at":"2026-12-17T19:20:05Z","by":"engine:asks","answer":"Yes, approve it.","channel":"worker_session","answered_at":"2026-12-17T19:18:12Z","match":"single_open","payload_hash":"5e0c...","evidence":{"record_uuid":"c41d","transcript":"/home/coder/.claude/projects/k/6f1c.jsonl"}}
{"v":1,"event":"withdrawn","event_id":"withdrawn:ask1:6f1c:rec:77aa#0:d002","ask_id":"ask1:6f1c:rec:77aa#0","at":"2026-12-17T20:01:00Z","by":"coordinator:COORD-IronClaude","answer":"Drop q-91c2e0, not needed now.","channel":"chat","answered_at":"2026-12-17T20:00:41Z","match":"explicit_pointer","payload_hash":"aa01...","reason":"owner dropped it","evidence":{"record_uuid":"d002","transcript":"/home/coder/.claude/projects/c/coord.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:ambiguous_reply:e9f0","ask_id":"ask1:6f1c:rec:a1#0","at":"2026-12-17T21:00:05Z","by":"engine:asks","reason":"ambiguous_reply","candidates":["ask1:6f1c:rec:a1#0","ask1:6f1c:rec:a1#1"],"evidence":{"record_uuid":"e9f0","transcript":"/home/coder/.claude/projects/k/6f1c.jsonl"},"excerpt":"Go with the second one"}
{"v":1,"event":"decided","event_id":"decided:ask1:6f1c:rec:9a2e#0:quick:q1","ask_id":"ask1:6f1c:rec:9a2e#0","at":"2026-12-17T19:12:30Z","by":"decide:q1","pipeline":"quick","config":"q1","answer":"Approve","tokens":18234,"seconds":95.2,"result_ref":null}
```

Fold, per ask id, over the roll-up in file order:

- `open` when an `asked` event exists and no `answered` or `withdrawn` event does; `answered` or `withdrawn` from the FIRST such event; `flagged` events never change status, they add a flag to each open candidate; `decided` events never change status.
- An `answered` event whose `payload_hash` differs from the `asked` event's is not applied: the fold adds flag `hash_mismatch` and the entry stays open.
- An event with no `asked` event for its ask id is kept and reported as an orphan; it does not create an entry.
- Time to answer (seconds) = `answered_at` of the first applied `answered` event minus `asked_at`. Null while open or withdrawn. Decide time is its own `seconds`.

## 5. Closing authority and matching rules

| Channel | Writer | Evidence the writer must hold | Checked in code by |
|---|---|---|---|
| `worker_session` | asks module (tick) | a user record R in the asking session, after the ask record, passing the human test below | a new pure function `settlements(parsed, session_id)` in `sweep/asks.py`, returning `(ask_id, record_uuid, record_time)` per settled ask; the sweep JSON gains `ask_settlements` with those three fields plus the transcript path, no text |
| `chat` | coordinator, `superclaude asks answer <code or ask id> --channel chat --transcript <path> --record <uuid>` | the person's message in the coordinator's own session | the command reads R itself, applies the human test, and copies R's text as `answer` |
| `relay` | a worker or coordinator recording a relayed answer, same command with `--channel relay --coordinator <name>` | the relay message carrying the person's quoted words (`WORKER-CONTRACT.md:60`, clause c) | same record read; refused unless `--coordinator` is given |
| `dashboard` | dashboard, same command with `--channel dashboard --answer-row <id> --person <id>` | an answer row created under the person's login | refused with exit 2 while the constant `DASHBOARD_ANSWERS_RELEASED` is False (WC-3 timing, `WORKER-CONTRACT.md:63`) |

The human test, in code, is `_is_human_reply` (`sweep/asks.py:76-85`) with `_INJECTED_PREFIXES` (`:35-42`) extended by `[ASK-RELAY]`, `[SWEEP-CHANGE]` and `[COORD-TYPED]`. The contract gains one sentence: every text the coordinator types into a worker terminal with `orca terminal send` starts with `[COORD-TYPED]`. This removes RC-8 whatever Claude Code records for typed text.

Never a closer: the `tool_result` of a Dispatch ask (RC-10); `asks.json` `reply_observed`, `coverage_excluded`, `cancelled` or `closed_unanswered`; a worker's `worker_done`; a `decided` event; elapsed time; a coordinator message with no person's record behind it. Each of these writes nothing that changes status.

Matching (worker session), for one human record R in session S:

1. Candidates C = entries of S whose status is open and whose ask record comes before R in record order (index, not timestamp). Asks after R are never candidates.
2. Selection ask with its own `tool_result` in R: close it, `match: tool_result`. Done.
3. R contains the `code` or the alias of exactly one member of C: close that one, `match: explicit_pointer`. Codes of several members: close each named one.
4. |C| = 1: close it, `match: single_open`.
5. |C| > 1 and no pointer: write one `flagged` event, reason `ambiguous_reply`, `candidates` = C; close none.
6. |C| = 0: write nothing (the reply was not to an open ask).

Matching (chat and relay): the command takes a code or ask id. When R names a code, that code must equal the argument, else exit 2 `pointer_mismatch`. When R names no code, the command closes the entry only if it is the only open entry in the whole roll-up (`match: named_by_cli`); otherwise exit 2 `ambiguous` and nothing is written, so the coordinator asks the person which question. The relay body gains the code on its second line (`relay.py:334`), so the person can name it.

Mismatch: an answer whose `payload_hash` differs from the asked one is written (it is evidence) but not applied (flag `hash_mismatch`, section 4).

## 6. Change-only presentation

- Fingerprint: sha256 of the sorted list of `(ask_id, status, sorted flags)` for every entry with status open. Answered and withdrawn entries are not in it, so answering removes an entry and changes the fingerprint once.
- Last-shown state: `$XDG_STATE_HOME/superclaude/decisions-view.json`, `{"v":1,"rollup":"<absolute path>","fingerprint":"<hex>","shown_at":"<time>"}`, written with `write_atomic` (`engine/state.py:65-79`) under the lock `decisions-view.lock` (`locked`, `engine/state.py:33-62`). Env override `SUPERCLAUDE_DECISIONS_VIEW`, following the existing per-file overrides.
- `superclaude asks outstanding`: always prints the list, never writes the state. This is the "asked for" path.
- `superclaude asks outstanding --if-changed`: folds; if the fingerprint equals the stored one, prints nothing and exits 1; else prints the list (or `No outstanding decisions.` once, when the list became empty), stores the new fingerprint and exits 0. Exit 3 when the roll-up is damaged (section 11); it prints the damage line and never stores a fingerprint.
- Output: one line per open entry, oldest `asked_at` first: `<code> | <worktree> | <age> | <question, first 160 characters, sanitized> | <flag or ->`, then the options numbered as in the relay body. No header, no table border, no DONE / NEXT.
- Request path: the coordinator runs `--if-changed` at the same moments it already runs `superclaude asks net-status` (every start, wake and wait timeout, `WORKER-CONTRACT.md:165`). The person asking "what is open" gets the plain form.

## 7. Output-style change

The primary bullet at `pragmatic.md:41` changes from "The only exception is the sweep chat-summary exception defined in the four sub-bullets below." to "The only exceptions are the sweep chat-summary exception defined in the four sub-bullets below and the decision-view exception in the fifth." A fifth sub-bullet is added after the Scope sub-bullet, with exactly this text:

> Decision-view exception. The ordinary DONE / NEXT table and the WHAT / WHY / RECOMMENDED ACTION wrapper are omitted only when ALL of these hold: (1) the session has a coordinator assignment as defined in "What establishes the assignment" above; (2) the turn was started by an automated message or a timer (a wake message, a wait timeout or a scheduled check), not by a message the person typed; (3) in this turn the session ran `superclaude asks outstanding --if-changed` and it exited 0 or 1. On exit 0 the reply is the command's stdout word for word and nothing else. On exit 1 the reply contains no text about decisions and no table. Any other exit code, any error and any reply to the person's own message use ordinary formatting. This exception covers no other coordinator message; there is still no general exemption for coordinators.

Test: extend `tests/commands/test_sweep_command.py`: `test_style_rule_is_one_bullet_with_four_sub_bullets` (`:552-556`) becomes one bullet with five sub-bullets; the primary-sentence test (`:559-564`) asserts the new sentence; a new test asserts the fifth sub-bullet text byte for byte, and that "There is no general exemption for coordinators, for other skills or for file output." is still present (`:385-389`). UNVERIFIED: whether Claude Code shows an empty final message when a turn ends with no text after exit 1; the plan must test it once in a live coordinator session before release.

## 8. Dashboard and Decide interfaces

Both read one thing: `superclaude asks outstanding --json` (all entries, not only open, when `--all` is given), which prints the fold as a JSON list. Neither reads the JSONL file directly, so the fold rules live in one function.

Dashboard, read fields per entry (v1): `code`, `ask_id`, `worktree`, `kind`, `question`, `options`, `asked_at`, `status`, `flags`, `answered_at`, `channel`, `answer`, `time_to_answer_s`. Write path: `superclaude asks answer <code> --channel dashboard --answer-row <id> --person <id>`, refused until `DASHBOARD_ANSWERS_RELEASED` is True; the dashboard never appends to the file itself. Text shown is sanitized by the dashboard at display time; the file keeps the raw text.

Decide, write: `superclaude asks decided <ask id> --pipeline quick|standard|deep --config <name> --answer-file <path> [--tokens N] [--seconds S] [--result-ref <path>]` appends one `decided` event (idempotent by `event_id`). Decide, read for the scoring table: `--json --all` gives per ask the human `time_to_answer_s`, the human `answer` and every `decided` event. Decide never calls `asks answer`; `decided` never changes status (REQ-989004).

## 9. Requirements

Functional:

- FR-001 (REQ-989001): when `store.observe` returns an ask id in `new`, or a pending `asks.json` row of this project has no `asked` event, the asks module appends one `asked` event to the roll-up and then to the worktree file, before any send in that tick.
- FR-002 (REQ-989002): every append holds the target file's sidecar lock (`decisions.lock`, via `locked`), reads the file, and writes nothing when a line with the same `event_id` exists. A repeated observation adds no line and no relay.
- FR-003 (REQ-989002): a damaged `asks.json` (not JSON, not an object, wrong version) is renamed to `asks.json.invalid-<time>` and never overwritten; rows created after that set `duplicate_possible: true` until the next complete scan, so a repeat relay is labelled (fixes RC-4).
- FR-004 (REQ-989003): the sweep exposes `ask_settlements` (ask id, record uuid, record time, transcript path); the asks module reads the record's raw text from that transcript (same 4 MiB cap as the sweep) and applies the matching rules of section 5.
- FR-005 (REQ-989003): `superclaude asks answer` reads the answer text from the named record and writes `answered` or `withdrawn` with channel, time, match and evidence; it never takes answer text as an argument.
- FR-006 (REQ-989003): every `answered` event carries `payload_hash`; a different hash is kept and flagged, not applied.
- FR-007 (REQ-989004): no code path writes `answered` or `withdrawn` from a Dispatch `tool_result`, an `asks.json` resolution, `worker_done`, a `decided` event or elapsed time.
- FR-008 (REQ-989004): `_INJECTED_PREFIXES` gains `[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]`; the worker contract requires `[COORD-TYPED]` on typed text.
- FR-009 (REQ-989005): `superclaude asks outstanding --if-changed` behaves as section 6 states (exit 0 changed, 1 unchanged, 3 damaged).
- FR-010 (REQ-989005): `pragmatic.md` gains the decision-view exception of section 7, word for word.
- FR-011 (REQ-989005): the S14 line "A pending ask is re-reported every 15 minutes" (`WORKER-CONTRACT.md:157`, `:183`) becomes "A pending ask is shown again only when the outstanding list changes or the person asks"; applied only with the owner's go.
- FR-012 (REQ-989006): the dashboard and Decide paths of section 8 exist as commands; the dashboard path is refused until released.
- FR-013 (REQ-989001): each tick copies roll-up events of a live worktree that its file lacks, only into a path that resolves inside a worktree of the same repository, opened without following symlinks.
- FR-014 (REQ-989003): `--json --all` reports `time_to_answer_s` per entry, computed as section 4 states.

Non-functional:

- NFR-001 (REQ-989002): one line is written with one `write` call under the flock; a file that does not end in `\n` gets one before the append.
- NFR-002 (REQ-989001): the ledger work in the asks module finishes within 5 s for 2,000 entries, so the 45 s module budget (`asks/module.py:225`) is kept.
- NFR-003 (REQ-989003): files are created 0600 and folders 0700 (`private_umask`).
- NFR-004 (REQ-989005): the reader never reports "nothing outstanding" when any line before the last is unreadable.
- NFR-005 (REQ-989006): a reader ignores unknown event names and unknown fields; a line with `v` other than 1 is reported, not folded.
- NFR-006 (REQ-989002): a roll-up over 32 MiB stops appends with reason `ledger_too_large` shown by `engine status`; nothing is dropped silently.

## 10. Risks

| # | Risk | Probability | Impact | Mitigation | Detection |
|---|---|---|---|---|---|
| R1 | The cron `--root` is not the Coordinator checkout, so the roll-up lands elsewhere | medium (UNVERIFIED) | high: Decide records not on the Coordinator branch | check the cron line once in the plan; the module writes nothing and reports `rollup_root_mismatch` when `<root>` has no `Coordinator` branch checked out | `engine status` reason token |
| R2 | The coordinator types text without `[COORD-TYPED]`, and that text closes a marker ask | medium | high: an automated message closes an entry (REQ-989004) | contract sentence plus a static test on the contract and on the coordinator skill; a closed entry keeps its evidence uuid, so it can be audited | weekly audit test of section 12 over real transcripts |
| R3 | The person answers in a worker session without naming the code while two asks are open | high | low: entries stay open and flagged, the list shows the reply excerpt | flag, never guess; the code is in the relay body and the view | `flagged` events counted in `--json` |
| R4 | The ask record leaves the 4 MiB tail before its reply is seen (tick down for hours) | low | medium: the answer is never recorded from the worker session | when `asks.json` marks the row `reply_observed` and no settlement was seen, write `flagged` reason `evidence_lost`; the entry stays open until the person answers by chat | `evidence_lost` flag in the view |
| R5 | Writing into other worktrees from the tick opens a path attack (a crafted `worktree_path`) | low | high | FR-013: resolve, require a git worktree of the same repository, open with `O_NOFOLLOW`, never create folders outside `<worktree>/.dev/decisions/` | a test with a symlinked target that must write nothing |
| R6 | The empty final reply on exit 1 is not allowed or shows as an error in Claude Code | medium (UNVERIFIED) | low: one short reply per check remains | live check before release; if it fails, the owner picks the one fixed word the exit-1 reply may hold | live test in section 12 |
| R7 | Issue 917 changes `decide-result/1` before merge | medium | low | `decided` fields are optional and readers ignore unknown fields | 917 merge review |
| R8 | The roll-up grows past 32 MiB | low (about 2 KiB per event) | medium: appends stop | NFR-006 stops loudly; rotation is an open item | `ledger_too_large` |

## 11. Edge cases and invariants

Invariants (each is a test):

- I-1: status changes only through an `answered` or `withdrawn` event whose `channel` is one of the four and whose evidence names a record or answer row.
- I-2: for every ask id, at most one `asked` event exists in the roll-up (deterministic `event_id`).
- I-3: every event in a worktree file also exists in the roll-up.
- I-4: the fold is a pure function of the file: folding the same bytes twice gives the same list and the same fingerprint.

Edge cases:

- Empty or missing roll-up: zero entries; `--if-changed` with no stored fingerprint prints `No outstanding decisions.` once and stores the empty fingerprint; later runs exit 1.
- Single ask: one `asked` line; one reply in its session closes it with `single_open`.
- Max size: one line over 1 MiB is refused with reason `event_too_large` and the ask is flagged; the roll-up limit is NFR-006.
- Off-by-one: candidates are asks whose record index is strictly lower than R's; an ask in the same record as R does not exist (R is a user record, asks are assistant records); two marker lines in one record (`#0`, `#1`) are two candidates.
- Duplicate observation: the same settlement seen in ten ticks writes one line (FR-002).
- Restart: the roll-up and view state are on disk; the first tick after a restart re-derives settlements still in the tail and writes only missing lines.
- Concurrent writers: the tick and `asks answer` both take `decisions.lock`; the second waits up to 10 s (`LOCK_TIMEOUT_SECONDS`, `engine/state.py:25`), then exits with `lock_timeout` and writes nothing. Lock order is roll-up then worktree file, never nested, so no deadlock.
- Torn last line: skipped by the reader and reported; the next append first writes `\n`.
- Unreadable line before the last: the reader stops, `outstanding` exits 3, appends continue (append does not depend on the fold), so no new event is lost.
- Two asks with the same text: different record uuids give different ask ids and two entries; a reply with no code while both are open is `ambiguous_reply`.
- A human reply answering an older question than the newest: with codes it closes the named one; without codes and two open asks it flags both; it never closes the newest by default.
- The same answer in chat and in the worker session: the first applied `answered` event sets status and time; the second is written and flagged `answered_twice`.
- An ask that reappears after it was answered (`store.py:167-169` reopens the `asks.json` row): the ledger does not reopen; `asked` already exists, so nothing is written.
- Ask with no worktree path: written to the roll-up only, `worktree: null`.

## 12. Verification plan

Unit tests (new files under `tests/asks/` unless named):

- `test_ledger_append_idempotent`: the same event twice gives one line (FR-002, I-2).
- `test_ledger_fold_status_and_time`: asked then answered gives `answered` and the right `time_to_answer_s`; withdrawn gives null time (FR-014).
- `test_ledger_hash_mismatch_not_applied` (FR-006).
- `test_ledger_reader_torn_last_line` and `test_ledger_reader_damaged_middle_exit_3` (NFR-004).
- `test_match_single_open`, `test_match_explicit_pointer`, `test_match_ambiguous_flags_all`, `test_match_answers_older_question` (section 5).
- `tests/sweep/test_asks.py::test_settlements_returns_first_human_record` and `::test_coord_typed_prefix_not_human` (FR-004, FR-008).
- `test_answer_cli_reads_text_from_record` and `test_answer_cli_refuses_injected_record` (FR-005).
- `test_answer_cli_dashboard_refused_until_released` (FR-012).
- `test_store_damaged_file_renamed_not_overwritten` in `tests/asks/test_asks.py` (FR-003).
- `test_outstanding_if_changed_exit_codes` (FR-009).
- `test_projection_refuses_symlink_target` (FR-013, R5).
- `tests/commands/test_sweep_command.py` changes of section 7 (FR-010).

Proof that automated events never close an entry (REQ-989004), three layers:

1. Static: a test greps the ledger writer module and asserts that `answered` and `withdrawn` are built in exactly two functions (the tick's settlement path and `asks answer`), and that neither reads `resolution`, `worker_done`, `decided` or a Dispatch `tool_result`.
2. Property test: generate transcripts of random sequences of assistant asks, tool results, injected records (each of the nine prefixes), nudges, `[COORD-TYPED]` copies and coordinator messages, with no person's record; run the tick path; assert the count of `answered` plus `withdrawn` lines is zero.
3. Fold test: append every non-closing event kind (`flagged`, `decided`, events with an unknown name) to an open entry; assert it stays open.

Live checks before release (each needs the owner's go): one marker ask in a throwaway worker, answered in that session, appears as `answered` with `channel: worker_session` within one tick; `--if-changed` run twice in the coordinator prints once; the exit-1 reply behaviour of R6.

## 13. Out of scope and open items

Out of scope: detection of file-only questions (917 Track C) and subagent asks; the dashboard UI and its login (727, 726); Decide pipelines (917); rotation or archiving of the roll-up; committing the roll-up automatically; any change to how `asks.json` sends relays beyond FR-003 and the code in the relay body.

Open items for the owner:

- O-1: FR-011 replaces the 15-minute re-report in the worker contract with the change-only rule. It is the owner's rule from issue 980, so it changes only with his go.
- O-2: the `[COORD-TYPED]` prefix on every typed coordinator text (FR-008) is a contract change.
- O-3: whether the per-worktree file is committed with the worker's branch. This spec stages nothing; the file name carries the worktree name, so merges of several branches never touch the same file.
- O-4: the category and complexity values wait for issue 1298.

Not checked: `plugins/` copies; `observe/` code (not read); whether the asks module's git allowlist permits the branch read R1 needs (UNVERIFIED); no test was run.
