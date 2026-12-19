---
variant: 1
persona: architect
focus: maintainability and extension scaffolding (architecture domain)
source: .dev/brainstorms/20261217-190230-outstanding-decision-ledger/seed-brief.md
issue: 989
written: 2026-12-17
---

# Outstanding-decision ledger: specification, variant 1 (architect)

## 1. Summary and scope

**Built.** One new package, `src/superclaude/cli/decisions/`, that owns a per-worktree, append-only event log of the owner's decisions (JSON Lines, one event per line), the fold that turns events into a status, the matching of a typed answer to its ask, a read-only view (`decisions-view/1`) shared by the coordinator, the dashboard and Decide, and a CLI group `superclaude decisions` (`outstanding`, `answer`, `withdraw`, `record-decide`, `rollup`, `doctor`). Three existing components gain small hooks: the sweep's ask detector emits answer evidence, the `asks` engine module appends events, and `coord_watch` reads the ledger's outstanding set as a second input. The output style gains one second, narrow exemption.

**Not built.** No new detector (issue 917 Track C owns file-only questions). No new engine module and no second change-only notifier. No dashboard answer UI (issues 727 and 726); only the write path it will call, switched off. No Decide pipeline (issue 917); only the optional `decided` event. No change to `asks.json` delivery semantics: relay-once stays where it is.

**Architect's thesis.** Three facts decide the shape: (1) `asks.json` already solves "relay once" and must not be duplicated; (2) the owner's answers need an audit-grade history, which `asks.json` cannot hold safely because `read_store` returns an empty ledger on a bad file (`src/superclaude/cli/asks/store.py:48-60`); (3) three consumers will each want new fields over the next releases. So: two linked layers with one job each, events instead of mutable status, closing rules enforced in the fold (not only at write time), and one closed list of status-changing events with an open list of annotations, so new consumers add events without touching the status logic.

## 2. Decisions

### D1. Source of truth: two linked layers, one job each

- **Choice.** The per-worktree JSONL file is the truth for the decision lifecycle (asked, answered, withdrawn, flags, Decide results). `asks.json` stays the truth for delivery (open, relaying, delivered, uncertain) and gains one optional key per row, `ledger` (absolute path of the JSONL file that holds the ask), set when the `asked` event is written. The ask id is the join key in both.
- **Why.** Each layer keeps its single writer and its own failure mode. `asks.json` is rewritten whole by `write_atomic` (`src/superclaude/cli/engine/state.py:65-79`) on every scan; holding the owner's verbatim words in a file whose corrupt-read path is "empty" (`store.py:48-60`) would turn one bad write into lost answers. The JSONL never rewrites a past byte.
- **Rejected.** (a) `asks.json` as truth, worktree files as projections: puts answers behind the empty-on-corrupt reader, and the file is global per user, outside every repo, so the `Coordinator` roll-up would be a copy of a copy. (b) JSONL as the only store, `asks.json` retired: rewrites the delivery code that issue 980 and PR 1410 hardened (`begin_relay`, `finish_relay`, `store.py:209-245`) for no gain. (c) Two layers with duplicated fields: drift; the only shared values are the ask id and the payload hash.

### D2. File format: JSONL events, no CSV

- **Choice.** JSON Lines, one event per line, past-tense event names, status derived by folding. No frontmatter; every line carries `v` (format version).
- **Why.** Questions carry options lists and verbatim free text with commas, quotes and newlines; JSONL keeps them without quoting rules (research section 1). Events give the resolved history the owner asked for "kept apart" for free, and an error is fixed with a new event, never an edit.
- **Rejected.** One JSON record per ask rewritten in place: read-modify-write of the whole file under lock, history lost. CSV: needs flattening rules for options and Decide results; a CSV export can be generated later from `decisions-view/1` if a spreadsheet is wanted.

### D3. How a worktree file reaches the `Coordinator` branch: per-name files, mirrored each tick, final copy at closeout

- **Choice.** Each worktree writes `.dev/decisions/<worktree-name>.jsonl` inside its own checkout. The roll-up is the folder `.dev/decisions/` of the `Coordinator` checkout: one mirror file per worktree under the same name, plus `Coordinator.jsonl` for the coordinator's own asks. The `asks` engine module copies a source file over its mirror each tick when the source grew (temp file plus `os.replace`); `/sc:closeout` runs `superclaude decisions rollup --worktree <name>` once more before archive and retire. The coordinator commits the folder under its normal commit rules.
- **Why.** File names that differ per worktree mean two feature branches never touch the same path, so merges into `integration` never conflict on the ledger. A mirror is a derived file with one writer, never edited on its own, so the roll-up can always be rebuilt from sources (and from git history after a worktree is retired). The tick mirror means a worktree removed without closeout loses at most one tick (300 s) of events.
- **Rejected.** (a) Coordinator writes both files: two writers of the same fact, divergence on any partial failure. (b) Read-time roll-up only, never written to the branch: the owner asked for records saved in the coordinator's branch, and a retired worktree's file would vanish. (c) One shared `decisions.jsonl` name in every worktree: every PR would append to the same path and conflict.

### D4. Matching a worker-session answer to its question

- **Choice.** An answer closes an ask only through an explicit pointer (the tool-use id for a selection; the ask's alias or full id quoted in the reply) or because exactly one ask was open when the reply arrived. Anything else writes `flagged` with reason `ambiguous_reply` for every candidate, stores the reply words in that event, and closes nothing. Full rules in section 6.
- **Why.** The current settle rule lets one human reply settle every earlier marker ask (`src/superclaude/cli/sweep/asks.py:118-121`, survey gap 4). That is safe for "stop relaying" but not for "record the owner's answer". Research section 4 (LangGraph strict resume, email `In-Reply-To`): trust the pointer, never guess, flag the orphan.
- **Rejected.** Text similarity or "the latest ask wins": guesses that cannot be audited. Closing all candidates with the same words: records an answer the owner never gave to N-1 of them.

### D5. Who may close, and how "human, not injected" is decided in code

- **Choice.** A closed authority table (section 5.2) maps each channel to the WC-3 clause it implements, the evidence it needs and the only recorder allowed to write it. The fold, not only the writer, enforces it: an `answered` or `withdrawn` event that breaks the table is ignored for status and shown as `flagged` `invalid_close`. Human-ness of a transcript record is one shared predicate, `decisions.match.is_owner_record`, built on `_is_human_reply` (`sweep/asks.py:76-85`) plus an envelope deny-list (`[ASK-RELAY]`, `[SWEEP-CHANGE]`, `ack `, `DECISION NEEDED:`). The chat recorder must cite the transcript record uuid of the owner's message; the CLI re-reads that record and refuses when the predicate fails or the words are not a verbatim substring of it.
- **Why.** WC-3 already says what counts (`src/superclaude/core/WORKER-CONTRACT.md:60-65`) and S14 says only the person's own answer settles a terminal ask (`WORKER-CONTRACT.md:155`). Enforcing in the fold means a future writer (dashboard, Decide) that forgets a check still cannot close an entry.
- **Rejected.** Trusting the recorder's word (a coordinator's own word "never counts", `WORKER-CONTRACT.md:62`). A free-form `authority` field: one more value to get wrong.

### D6. Where the change-only view lives: inside `coord_watch`

- **Choice.** `coord_watch` gains a second observation source, the ledger's outstanding set, and two change kinds, `decision_closed` and `decision_flagged`. Opening a decision is not a watcher change: the ask relay already announces each new ask once (`[ASK-RELAY]`, `WORKER-CONTRACT.md:154-156`). The last-shown state is the watcher's existing durable baseline in `watch.json` (`src/superclaude/cli/coord_watch/state.py:1-10`), advanced only after an accepted send.
- **Why.** The seed forbids a second change-only wake; `coord_watch` already has seeding, hysteresis, the capped bootstrap (`BOOTSTRAP_LINES = 20`, `src/superclaude/cli/coord_watch/changes.py:41`) and recovery.
- **Rejected.** A new `ledger` engine module: a second notifier with its own state. A fingerprint held by the coordinator session: a chat session is not a durable single writer.

### D7. DONE / NEXT exemption: a second named sub-exception with the same contract shape

- **Choice.** Turn the single sweep exception into a list of two named chat-presentation exceptions: the existing sweep chat-summary exception, unchanged in substance, and a new decision-view exception whose conditions mirror it (assignment established, exact command, exit 0, parsed output). Exact wording in section 8.
- **Why.** The style says "There is no general exemption for coordinators" (`src/superclaude/output-styles/pragmatic.md:44`); keeping that sentence and adding one enumerated, test-pinned exception leaves ordinary replies untouched.
- **Rejected.** A coordinator-wide exemption (weakens every reply). No style change, with checks that write no chat at all (the coordinator must still show the list on change).

### D8. Version-1 Decide and dashboard fields

- **Choice.** Decide: one optional annotation event, `decided`, with `pipeline`, `answer`, `tokens`, `secs`, `ref` (path of the `decide-result/1` file) and `schema`. Dashboard: no new stored field; it reads `decisions-view/1` and writes through `superclaude decisions answer --channel dashboard`, refused until the WC-3 dashboard release gate opens (`WORKER-CONTRACT.md:63`). `cat` and `cx` (category and complexity from issue 1298) are optional nullable strings on `asked`.
- **Why.** Issues 917 and 727 are not on integration (accuracy check rows 11 and 13); more would be a guess. Annotations never change status, so later fields cost no change to the fold.
- **Rejected.** Copying the `decide-result/1` body into the ledger (two copies of 917's format). A dashboard-specific status field (a second status vocabulary).

## 3. Record format v1

### 3.1 Common fields (every line)

| Key | Type | Meaning |
|---|---|---|
| `v` | int | Format version, `1` |
| `seq` | int | Per-file sequence, starts at 1, +1 per line, assigned under the lock |
| `ev` | string | Event name (3.2) |
| `id` | string | Ask id, WC-20 scheme `ask1:<session>:rec:<uuid>#<n>` or `ask1:<session>:tu:<tool use id>` (`WORKER-CONTRACT.md:75`) |
| `at` | string | UTC time the line was written, `YYYY-MM-DDTHH:MM:SSZ` |
| `by` | string | Recorder: `asks-module`, `coordinator-cli`, `dashboard`, `decide`, `closeout` |

### 3.2 Events

Status-changing (closed set; adding one is a format version bump): `asked`, `answered`, `withdrawn`.
Annotations (open set; never change status; unknown names are kept and ignored by the fold): `flagged`, `decided`.

| Event | Extra keys (type) |
|---|---|
| `asked` | `wt` (str, worktree name), `session` (str), `dispatch` (str or null), `kind` (`marker`, `selection`, `dispatch`), `q` (str, verbatim), `opts` (list of `{label, desc}`), `qh` (str, `payload_hash` of `store.py:63-70`), `asked_at` (str, the ask record's own time), `alias` (str or null), `cat` (str or null), `cx` (str or null) |
| `answered` | `ch` (`session`, `chat`, `dashboard`), `words` (str, verbatim), `said_at` (str), `asked_at` (str, copied from `asked`), `qh` (str, must equal the `asked` value), `ref` (str, evidence: `rec:<uuid>`, `tu:<id>` or `row:<id>`), `match` (`pointer`, `sole`, `confirmed`), `who` (`owner` or the dashboard person id) |
| `withdrawn` | `ch` (`chat`, `dashboard`), `words` (str), `said_at`, `ref` |
| `flagged` | `reason` (`ambiguous_reply`, `payload_conflict`, `qh_mismatch`, `unresolved_worktree`, `seen_after_answer`, `untracked`, `unverified_source`, `invalid_close`), `cands` (list of ask ids, may be empty), `words` (str or null), `ref` (str or null) |
| `decided` | `pipeline` (`quick`, `standard`, `deep`), `answer` (str), `tokens` (int), `secs` (number), `ref` (path of the `decide-result/1` file), `schema` (`decide-result/1`) |

### 3.3 One example per event

```json
{"v":1,"seq":1,"ev":"asked","id":"ask1:9f2c:rec:5e1a#0","at":"2026-12-17T18:40:05Z","by":"asks-module","wt":"issue-989","session":"9f2c","dispatch":null,"kind":"marker","q":"approve the plan at .dev/tasks/to-do/x/x.md?","opts":[],"qh":"3b7d…","asked_at":"2026-12-17T18:36:11Z","alias":null,"cat":null,"cx":null}
{"v":1,"seq":2,"ev":"decided","id":"ask1:9f2c:rec:5e1a#0","at":"2026-12-17T18:44:30Z","by":"decide","pipeline":"quick","answer":"approve","tokens":41200,"secs":96.4,"ref":".dev/decide/9f2c-5e1a-0/quick.json","schema":"decide-result/1"}
{"v":1,"seq":3,"ev":"answered","id":"ask1:9f2c:rec:5e1a#0","at":"2026-12-17T18:50:02Z","by":"asks-module","ch":"session","words":"Yes, approve it","said_at":"2026-12-17T18:47:30Z","asked_at":"2026-12-17T18:36:11Z","qh":"3b7d…","ref":"rec:77c0","match":"sole","who":"owner"}
{"v":1,"seq":4,"ev":"flagged","id":"ask1:9f2c:rec:8d02#0","at":"2026-12-17T19:05:00Z","by":"asks-module","reason":"ambiguous_reply","cands":["ask1:9f2c:rec:8d02#0","ask1:9f2c:rec:8d02#1"],"words":"go with B","ref":"rec:a913"}
{"v":1,"seq":5,"ev":"withdrawn","id":"ask1:9f2c:rec:8d02#1","at":"2026-12-17T19:20:40Z","by":"coordinator-cli","ch":"chat","words":"drop the second question","said_at":"2026-12-17T19:20:12Z","ref":"rec:c55e"}
```

### 3.4 Status and time to answer

- `status(id)` folds the file's valid lines in `seq` order: `open` after `asked`; `answered` after the first valid `answered`; `withdrawn` after the first valid `withdrawn`. The first closing event wins; a later closing event for a closed id is kept, ignored for status and shown as `flagged` `invalid_close`.
- `flag(id)` is the reason of the latest `flagged` after the latest status change, else null. A closing event clears it.
- Time to answer (seconds) = `said_at - asked_at` of the `answered` line alone, so it is computable from one record. Decide time is `secs` of each `decided` line.

### 3.5 Versioning rule

- A reader handles `v` up to the highest it knows; a line with a higher `v` is skipped and counted in `skipped_newer`, never treated as corrupt.
- Adding an annotation event or an optional key does not bump `v`. Adding or changing a status-changing event, or changing the meaning of a key, bumps `v` and needs a fold change plus a test.
- Unknown keys are preserved by every copy (mirrors are byte copies) and ignored by the fold.

## 4. Storage, placement, locking, recovery

- **Placement.** Source: `<worktree root>/.dev/decisions/<worktree-name>.jsonl`. Roll-up: `<Coordinator root>/.dev/decisions/<worktree-name>.jsonl` (mirror) and `<Coordinator root>/.dev/decisions/Coordinator.jsonl` (source for the coordinator's own asks). Lock: `.dev/decisions/decisions.lock` beside each file, through `locked(path, lock_name="decisions.lock")` (`engine/state.py:32-62`, 10 s wait, `LockTimeout` after). A `.dev/decisions/.gitignore` holding `*.lock` keeps the lock out of commits; the JSONL files are tracked.
- **Worktree resolution.** The `asks` module maps an ask to its worktree through the sweep row of the ask (`asks[].row_id`, `src/superclaude/cli/sweep/report.py:1037-1063`) and that row's worktree path. When no path resolves, the event goes to `Coordinator.jsonl` with a `flagged` `unresolved_worktree` line. Feature branches do not stage their own source file; the mirror on `Coordinator` is what is committed.
- **Append.** Under the lock: (1) read the last 64 KiB to find the last `seq`; (2) if the file does not end with `\n`, write `\n` first (a torn tail becomes one bad line, never glued to the next); (3) serialize the event as one line with `json.dumps(..., ensure_ascii=False, separators=(",", ":"))` plus `\n`; (4) one `os.write` on an `O_APPEND` descriptor; (5) `os.fsync`. Steps 2-5 never rewrite an existing byte. `O_APPEND` alone is not relied on because a line can exceed 4096 bytes (research section 2).
- **Size limits.** One line at most 64 KiB; `words` and `q` over 32 KiB are cut with a trailing `…[cut N bytes]` and the full text stays in the transcript named by `ref`. A file over 8 MiB is still appended to, and `decisions doctor` reports it (the same 8 MiB figure as `coord_watch/state.py:26`).
- **Reading.** The reader streams lines, parses each on its own and returns `(events, problems)`. A line that is not JSON, not an object, lacks a common key or has a bad type is a problem `{line, reason}`; the reader never returns an empty ledger because of a problem. Any problem makes the view print `ledger damaged: <n> unreadable lines in <path>` as its first line.
- **Recovery.** Nothing rewrites or deletes a damaged line automatically. `superclaude decisions doctor <path>` lists problems with line numbers and the byte offset; the documented manual recovery copies the file to `<name>.jsonl.invalid-<UTC time>`, then appends a `flagged` `invalid_close` line per affected id, the same keep-the-bytes approach as the watcher (`coord_watch/state.py:1-10`). A mirror whose bytes are not a prefix of its source (source shortened or edited) is not overwritten; the mirror keeps its bytes and the module records `mirror_diverged` in the engine reason tokens.
- **Rebuild.** All views are folds over files; there is no stored projection to go stale. `asks.json` `ledger` keys can be rebuilt by scanning `asked` lines.

## 5. Write paths and closing authority

### 5.1 Who appends each event

| Event | Writer | Trigger |
|---|---|---|
| `asked` | `asks` engine module, in `relay._scan` right after `store.observe` (`src/superclaude/cli/asks/relay.py:379-400`) | Each id in the scan's own-project asks (`own_project_asks`, `relay.py:166-183`) with no `asked` line yet in its file (checked under the lock, so a lost `asks.json` cannot duplicate it) |
| `asked` (late) | same | An id that appears only in the sweep's new `answers` list (answered before any tick saw it open): `asked` and `answered` are written back to back |
| `answered` (`session`) | same | An item in the sweep's new `answers` list that passes section 6 |
| `answered` (`chat`) | coordinator session through `superclaude decisions answer <id> --channel chat --record <uuid> --words "<verbatim>"` | The owner answered in the coordinator's chat |
| `answered` (`dashboard`) | the dashboard answer path (issue 727) through the same CLI with `--channel dashboard --row <row id> --person <id>` | Refused with exit 3 until `DASHBOARD_ANSWERS_RELEASED` in `decisions/policy.py` is `True` (WC-3 timing, `WORKER-CONTRACT.md:63`) |
| `withdrawn` | coordinator CLI `superclaude decisions withdraw <id> --channel chat --record <uuid> --words "..."` | The owner says in chat that the question no longer needs an answer |
| `flagged` | `asks` module only (matching, `payload_conflict`, `unresolved_worktree`, `seen_after_answer`, `untracked`); `invalid_close` is computed by the fold at read time and never written | Sections 6 and 12 |
| `decided` | Decide (issue 917) through `superclaude decisions record-decide <id> --result <path>` | Each finished pipeline |

New sweep output: `detect_asks` additionally returns settled marker and selection asks found in the tail as `AnswerEvidence(ask_id, record_uuid, words, said_at, cands)`; the sweep JSON gains a top-level `answers` list beside `asks`. `asks.json` itself is unchanged except the optional `ledger` key.

### 5.2 Closing authority table

| Channel | WC-3 clause | Evidence required in the event | Only recorder | Check in code |
|---|---|---|---|---|
| `session` | (a), the person's own message in that session (`WORKER-CONTRACT.md:61`, "The person's own chat message in that session still counts under clause (a)") | `ref` = `rec:<uuid>` of a user record after the ask record, or `tu:<id>` whose `tool_result` answers that selection | `asks-module` | `is_owner_record` on the record; section 6 match; `qh` equal to the `asked` value |
| `chat` | (a), the person's message in the coordinator's own conversation | `ref` = `rec:<uuid>` in the coordinator's transcript; `words` a verbatim substring of that record's text | `coordinator-cli` | CLI reads the record from the coordinator root's Claude project folder, runs `is_owner_record`, checks the substring; refuses with exit 2 otherwise |
| `dashboard` | (b), an answer row under the person's authenticated login | `ref` = `row:<id>`, `who` = person id | `dashboard` | Gate flag; `who` must be a person id, never an agent login (`WORKER-CONTRACT.md:62`) |
| `relay` | (c) | not written in v1 | none | The coordinator that holds the person's words records them as `chat` itself; a relay is a worker-side Ruling record, out of scope. The CLI refuses `--channel relay` with exit 2 |

Never closes, enforced by the fold whatever is in the file: a `decided` line; a coordinator `reply` to a Dispatch `orchestration ask` (the `tool_result` of a `dispatch` ask is recorded nowhere in v1); `worker_done`; `reply_observed` or `coverage_excluded` in `asks.json`; elapsed time; nudges (`sweep/asks.py:44`); any record whose text starts with an envelope in the deny-list; an `answered` line whose `ch` and `by` pair is not a row of this table.

## 6. Matching and ambiguity rules

Definitions for one session S: a human record H is a user record for which `is_owner_record(H)` is true. The candidate set C(H) is every ask of S whose ask record lies after the previous human record of S and before H, and whose ledger status is `open` (or that has no `asked` line yet). This is exactly the set the current settle rule (`sweep/asks.py:118-121`) would drop at once.

| # | Situation | Result |
|---|---|---|
| M1 | Selection ask, its own `tool_result` present | `answered`, `match` `pointer`, `ref` `tu:<id>`, `words` = the result text (the chosen labels) |
| M2 | Marker ask, \|C(H)\| = 1 | `answered`, `match` `sole`, `ref` `rec:<H uuid>` |
| M3 | \|C(H)\| > 1, H's text contains the alias (`[ask_id=x]` value) or the full ask id of exactly one candidate | That candidate `answered`, `match` `pointer`; every other candidate gets `flagged` `ambiguous_reply` with `cands` = C(H) and `words` = H's text |
| M4 | \|C(H)\| > 1, no pointer or pointers to more than one candidate | Every candidate gets `flagged` `ambiguous_reply`; none closes; H's text is kept in `words` |
| M5 | Dispatch ask (`orchestration ask`), coordinator reply arrives | Nothing written: a coordinator reply never closes. The coordinator records the owner's words with `decisions answer --channel chat` before it replies |
| M6 | H is a nudge, injected record, tool result, or starts with a deny-listed envelope | Not a human record; C(H) is not formed; nothing written |
| M7 | The `asked` line's `qh` differs from the payload hash of the ask the answer points at | `flagged` `qh_mismatch`; nothing closes (stop, not improvise; research section 4) |

**Resolving a flag.** Only the owner resolves it: in the coordinator's chat the owner names the question, and the coordinator runs `decisions answer <id> --channel chat --record <uuid> --words "..."` with `match` `confirmed`. The owner's new message is the evidence; the earlier ambiguous reply stays in the `flagged` line as context, never as the closing evidence. A flagged ask stays in the outstanding view with its reason and the candidate reply words.

**One reply after several open asks across sessions.** Matching never crosses sessions: C(H) only holds asks of the session H is in. A chat reply in the coordinator session closes nothing by itself; only the CLI with an explicit ask id does.

**Two asks with the same text.** Identity is the ask id, never the text; both stay separate entries, and a reply with no pointer to two same-text candidates is M4.

## 7. Change-only presentation

- **Outstanding set.** All ids whose status is `open`, across `Coordinator.jsonl`, the mirrors in the `Coordinator` checkout and every live source file listed in `asks.json` `ledger` keys (a live source wins over its mirror when it has the higher last `seq`).
- **Fingerprint.** `sha256` of the sorted list of `"<id>|<status>|<flag reason or ->"` for the outstanding set plus ids closed since the baseline. Order-free, so a re-read in another order never looks like a change (the same idea as the watcher's order-free quiet fingerprint, PR 1380 per the accuracy check).
- **Feeding `coord_watch`.** `coord_watch` gets a ledger reader in `observation.py` that turns each outstanding id into a row keyed `decision:<ask id>` with watched fields `status` and `flag`. The detector reports `decision_closed` (an id left `open`) and `decision_flagged` (a flag reason appeared or changed) under its existing rules: immediate for a closure (it is a fact written once, no hysteresis needed), hysteresis for a flag change. No kind is added for a new ask: `[ASK-RELAY]` already delivered it, so a second announcement would be the double notice the issue forbids. Both kinds are added to `KIND_ORDER` (`coord_watch/changes.py:42-51`).
- **Last-shown state.** The watcher's baseline in `watch.json` (`coord_watch/state.py:24`), advanced only after an accepted send (the pending-slot rule in `coord_watch/pending.py`), so a lost send is retried and a restart does not resend (research section 5, Alertmanager notification log).
- **Request path.** `superclaude decisions outstanding [--json] [--with-decide]` prints the outstanding list on request at any time, with no state read or written. It prints, per id: worktree, age, kind, the question (first 200 characters), options, flag reason and the candidate reply words. With no outstanding decision it prints nothing and exits 0 (no empty-decision notice).
- **Coordinator behaviour.** On a validated `[SWEEP-CHANGE]` wake that holds a `decision_*` change, and on an owner request, the coordinator runs `superclaude decisions outstanding` and shows its output. On a wait timeout, a wake with no `decision_*` change, or an `[ASK-RELAY]` (which already shows the new ask word for word), it does not print the list.

## 8. Output-style change

Edit `src/superclaude/output-styles/pragmatic.md` line 41 and add one sub-bullet after line 45. Line 41 becomes:

> - EVERY response includes a DONE / NEXT table. The only exceptions are the two chat-presentation exceptions defined in the sub-bullets below (the sweep chat-summary exception and the decision-view exception). In a wrap-up or a multi-point reply it leads the response; in any other response it closes the response.

New sub-bullet, inserted after the `Scope.` sub-bullet:

> - Decision-view exception. The ordinary DONE / NEXT table is omitted only when ALL of these hold: (1) the current top-level session has a coordinator assignment that meets "What establishes the assignment" above; (2) the reply answers a validated `[SWEEP-CHANGE]` wake that lists a `decision_closed` or `decision_flagged` change, or a direct request from the person to see outstanding decisions; (3) the session ran `superclaude decisions outstanding` for it and the command exited 0. That one reply then contains only the command's output, without a DONE / NEXT table and without the WHAT / WHY / RECOMMENDED ACTION wrapper. When the output is empty, the session writes no "no decisions" notice. Every other part of "What stays ordinary" and "Scope" applies to this exception as written for the sweep exception; failures, a non-zero exit and any reply that adds advice or other content use ordinary formatting. There is still no general exemption for coordinators.

The six `Except for the sweep chat-summary exception above,` qualifiers (`pragmatic.md:123,128,130,139,150,167` per a grep on 2026-12-17) become `Except for the chat-presentation exceptions above,`, and `_QUALIFIER` in `tests/commands/test_sweep_command.py:38` changes with them.

**Pinning test.** New `tests/commands/test_decision_view_exception.py`: (1) the rule block between `_STYLE_RULE_START` and `_STYLE_RULE_END` (`test_sweep_command.py:40-41`) holds exactly two sub-bullets whose lead ends in `exception. ` (a third exception fails the test); (2) the decision-view sub-bullet contains the literal strings `superclaude decisions outstanding`, `decision_closed`, `decision_flagged`, `exited 0` and `There is still no general exemption for coordinators.`; (3) the `There is no general exemption for coordinators` sentence of the sweep sub-bullet is still present; (4) no other line of `pragmatic.md` contains `exemption for coordinators` except those two. The existing drift guards in `test_sweep_command.py` keep passing with the new qualifier constant.

## 9. Interfaces to the dashboard and to Decide

**Shared read format `decisions-view/1`** (`superclaude decisions outstanding --json` and `superclaude decisions show --json [--all]`): `{"schema":"decisions-view/1","generated_at":..,"problems":[{path,line,reason}],"skipped_newer":int,"items":[...]}`. Each item: `id`, `wt`, `session`, `dispatch`, `kind`, `q`, `opts`, `asked_at`, `age_s`, `status`, `flag`, `flag_words`, `cat`, `cx`, `answer` (null or `{ch, words, said_at, who, ref, match, tta_s}`), `decide` (list of `{pipeline, answer, tokens, secs, ref}`, empty unless `--with-decide` or the status is closed). The coordinator text view, the dashboard and Decide's scoring all call this one function (`decisions.view.build`); none folds the files itself.

**Dashboard (issues 727, 726).**
- Shown fields: outstanding list (`q`, `opts`, `wt`, `age_s`, `flag`, `flag_words`), resolved history (`answer.words`, `answer.ch`, `answer.said_at`, `answer.tta_s`), and the problems header. The observer (`src/superclaude/cli/observe/`) adds a `--decisions` reader that calls `decisions.view.build`; it does not parse JSONL itself.
- Answer path written back: the dashboard backend runs `superclaude decisions answer <id> --channel dashboard --row <row id> --person <person id> --words "<verbatim>"`. The question id the dashboard shows is the ask id; the CLI refuses an id not in the view and refuses while `DASHBOARD_ANSWERS_RELEASED` is `False`. A vote (726) is not an answer and has no event in v1.

**Decide (issue 917).**
- Input: Decide reads `decisions-view/1` items with `status` `open` to pick asks for its deployment week; it writes `decided` through `superclaude decisions record-decide <id> --result <decide-result/1 path>`, which copies `pipeline`, `answer`, `tokens` and `secs` from the result file and stores its path in `ref`.
- Scoring-table inputs, one row per ask: `id`, `cat`, `cx`, human `answer.words` and `answer.tta_s`, and per pipeline `answer`, `secs`, `tokens`. Agreement between a pipeline and the human is computed by the scorer, never stored (an eval scorer is frozen before scoring; storing a score in the ledger would let a later scorer change silently overwrite history).
- Decide results are hidden from the outstanding view while an ask is open unless `--with-decide` is given, so the deployment-week comparison of human time is not biased by showing the owner the recommendation by default. Whether the owner wants to see them is open item O-3.

## 10. Requirements

| ID | Requirement (falsifiable) | Ties to |
|---|---|---|
| FR-001 | Every own-project ask in a scan has exactly one `asked` line in exactly one ledger file after the tick that first sees it | REQ-989001, 989002 |
| FR-002 | A second, third or Nth scan of the same ask id appends no line and sends no second relay; `asks.json` delivery is unchanged by this feature | REQ-989002 |
| FR-003 | After a process restart or host reboot, `decisions outstanding` lists the same open ids as before | REQ-989001 |
| FR-004 | Asks from sweep transcripts (marker, selection) and Orca Dispatch asks (`kind` `dispatch`) all create entries through the same `asked` writer | REQ-989002 |
| FR-005 | A matched worker-session reply (M1-M3) appends one `answered` line with `ch` `session`, verbatim `words`, `said_at`, `ref` and `match` | REQ-989003 |
| FR-006 | `decisions answer --channel chat` appends `answered` only when the cited record passes `is_owner_record` and contains `words` verbatim; else exit 2 and no line | REQ-989003, 989004 |
| FR-007 | `--channel dashboard` exits 3 and writes nothing while `DASHBOARD_ANSWERS_RELEASED` is `False`; when `True` it requires `--row` and `--person` | REQ-989003, 989006 |
| FR-008 | Resolved history (answered and withdrawn ids with their answer fields) is returned by `show --all` and never by `outstanding` | REQ-989003 |
| FR-009 | The fold never changes status for `decided`, `flagged`, an unknown event, or a closing event whose `ch`/`by` pair is outside table 5.2 | REQ-989004 |
| FR-010 | M4 and M7 leave every candidate `open` and write `flagged` with the reply words | REQ-989006 |
| FR-011 | `coord_watch` sends a `[SWEEP-CHANGE]` with `decision_closed` or `decision_flagged` once per change and never for a new ask | REQ-989005 |
| FR-012 | `decisions outstanding` prints nothing and exits 0 when no decision is open | REQ-989005 |
| FR-013 | `pragmatic.md` holds exactly the two chat-presentation exceptions of section 8 | REQ-989005 |
| FR-014 | The `Coordinator` checkout holds a mirror of every worktree file within one tick of a source change, and `/sc:closeout` refreshes it before retire | REQ-989001 |
| FR-015 | `answered.said_at - answered.asked_at` equals the human time to answer for every `answered` line | REQ-989003 |
| FR-016 | `record-decide` appends one `decided` line per pipeline result and never changes status | REQ-989004 |
| FR-017 | Section 5.2 and section 6 are written into `WORKER-CONTRACT.md` under S14 as the ledger's closing rule before any code lands | REQ-989006 |
| NFR-001 | One append (lock, write, fsync) takes under 50 ms at p95 on a local disk with a 10,000-line file | REQ-989001 |
| NFR-002 | No reader returns an empty result because of a damaged line; damaged lines are counted and named | REQ-989001 |
| NFR-003 | Concurrent appends from 4 processes, 500 lines each, produce 2,000 parseable lines with `seq` 1-2000 and no duplicate | REQ-989001, 989002 |
| NFR-004 | The asks module's added work stays under 5 s per tick for 50 worktrees, inside its existing engine timeout | REQ-989002 |
| NFR-005 | Adding a new annotation event needs edits in one registry dict and one test file only, with no fold change | REQ-989006 |
| NFR-006 | No file under `.claude/` is created or staged by this feature | REQ-989006 |

## 11. Risks

| # | Risk | Probability | Impact | Mitigation | Detection |
|---|---|---|---|---|---|
| R1 | An agent types into a worker terminal (Orca terminal send) and the transcript records it as a user record, so `is_owner_record` passes and a non-owner text closes an ask | Medium | High (executor-invented approval) | Envelope deny-list; WC-3 already forbids relays typed into terminals; the `answered` line keeps `ref` so any closure is auditable; whether Claude Code transcripts mark a typed prompt differently from a pasted or sent one is UNVERIFIED and is open item O-1 | `decisions doctor --audit` lists every `session` closure with its record text for the owner's spot check |
| R2 | A feature branch stages its own `.dev/decisions/<name>.jsonl` and the PR carries it into `integration`, colliding with the Coordinator mirror | Medium | Low (duplicate data, no conflict thanks to unique names) | Rule in `/sc:closeout` and the worker contract: feature branches do not stage their source ledger | A pre-commit check: `.dev/decisions/*.jsonl` staged on a branch other than `Coordinator` warns |
| R3 | `asks.json` is lost or reset (empty-on-corrupt), every ask looks new | Low | Medium (relay may repeat; ledger does not) | `asked` dedupe reads the ledger under lock, not `asks.json`; `ledger` keys rebuilt from `asked` lines | `asks` module reason `ledger_relinked` when it re-adds more than 5 `ledger` keys in one tick |
| R4 | Transcript tail cut (4 MiB cap) hides the human reply, so an answered ask never gets an `answered` line | Medium | Medium (entry stays outstanding) | The owner or coordinator closes it with `answer --channel chat`; a `flagged` `untracked` is written when `asks.json` marks the row `coverage_excluded` | `doctor` lists outstanding `marker` items older than 24 h whose `asks.json` row is no longer `pending` |
| R5 | Ambiguity flags pile up because owners reply to batches of questions | Medium | Medium (owner re-asked) | M3 pointer: the relay body already carries the ask id (`[ASK-RELAY] <ask id>`), so quoting it is one copy; the view shows `flag_words` so one chat line resolves it | Count of open `ambiguous_reply` flags in `decisions-view/1` |
| R6 | Mirror copy races a source append and copies a half line | Low | Low | Copy only up to the last `\n` of the source, under the source's lock | Mirror bytes are always a prefix of the source; `doctor` checks it |
| R7 | The second style exception is read as a general coordinator exemption and grows | Low | Medium | Test counts exactly two exceptions and pins the "no general exemption" sentence | `tests/commands/test_decision_view_exception.py` fails |
| R8 | Decide's `decide-result/1` changes before 917 merges | High | Low | Only `ref` plus four scalar copies are stored; `schema` names the version | `record-decide` refuses a result whose `schema` it does not know (exit 2) |

## 12. Edge cases and invariants

**Invariants (each is a test assertion).**
- I1: Per file, `seq` values are 1..N with no gap and no repeat among readable lines.
- I2: Per id, at most one `asked` line across all source files; mirrors repeat it byte for byte only.
- I3: Per id, status changes at most once (open to answered, or open to withdrawn).
- I4: No line is ever modified or removed by code; file length only grows.
- I5: The outstanding view equals the set of ids whose fold status is `open`, nothing else.
- I6: An `answered` line's `ch`/`by` pair is a row of table 5.2, or the fold ignores it.

**Edge cases.**

| Case | Expected behaviour |
|---|---|
| Empty ledger (no file, or zero lines) | `outstanding` prints nothing, exit 0; `--json` gives `items: []`; no file is created by a read |
| Single ask | One `asked`; view shows one item; count "1" in any header, not "0" or "2" |
| Max size: 21 outstanding asks | Text view lists 20 and the line `and 1 more` (same cap as `BOOTSTRAP_LINES`); `--json` lists all 21 |
| Count after one closes of three | Outstanding count 2; closed id appears only in `show --all` |
| Duplicate observation (same id in 12 ticks) | One `asked` line; I2 holds |
| Same id, changed payload (`asks.json` `conflict`) | No second `asked`; one `flagged` `payload_conflict`; status unchanged |
| Restart mid-append (process killed after `write`, before `fsync`) | Either the full line or a torn tail; next append writes `\n` first; reader counts the torn line as a problem |
| Concurrent writers (asks module and coordinator CLI) | Both take `decisions.lock`; second waits up to 10 s, then `LockTimeout`: CLI exits 4 and prints "retry", module ends `degraded` with reason `lock_timeout` |
| Two asks with the same text in one session, one reply without pointer | M4: both flagged, none closed |
| Decide result arrives before the human answer | `decided` appended; status stays `open`; view hides it unless `--with-decide`; scorer later pairs it with the `answered` line |
| Human answer arrives before any tick saw the ask open | `asked` (late) and `answered` written back to back in the same lock hold |
| Answered ask seen open again by a later scan | Status stays `answered`; one `flagged` `seen_after_answer` per id (not per tick) |
| Worktree retired without closeout | Mirror holds all events up to the last tick; source gone; view reads the mirror |
| Reply in a session whose ask is in `Coordinator.jsonl` (unresolved worktree) | Matching uses the session id, not the file, so it still matches |

## 13. Test plan and acceptance checks

**New test files.**
- `tests/decisions/test_record.py`: every event validates; unknown event kept and ignored; higher `v` skipped and counted; versioning rule of 3.5; I3, I6.
- `tests/decisions/test_store.py`: append under lock; torn tail repair by leading `\n`; 64 KiB line cap and `…[cut N bytes]`; reader never empty on damage; NFR-003 concurrency (4 processes x 500 lines); I1, I4.
- `tests/decisions/test_match.py`: M1-M7 one test each; `is_owner_record` against `_INJECTED_PREFIXES`, nudges and the envelope deny-list; same-text asks.
- `tests/decisions/test_view.py`: fingerprint order-free; empty ledger; single ask; 21 asks cap; off-by-one counts; `--with-decide` hiding; `decisions-view/1` keys.
- `tests/decisions/test_commands.py`: `answer --channel chat` refusal paths (exit 2), dashboard gate (exit 3), relay refusal, `LockTimeout` exit 4, `record-decide` unknown schema.
- `tests/decisions/test_rollup.py`: mirror prefix rule, divergence kept, closeout refresh, unique file names per worktree.
- `tests/commands/test_decision_view_exception.py`: section 8 pins.

**Extended files.**
- `tests/sweep/test_asks.py`: `AnswerEvidence` for settled marker and selection asks; candidate set equals the set the settle rule drops.
- `tests/asks/test_module_relay.py`: `asked` written once over repeated ticks; late `asked` plus `answered`; `ledger` key set; `asks.json` delivery fields byte-identical to today for the same scans.
- `tests/coord_watch/test_changes.py` and `test_pending.py`: `decision_closed` and `decision_flagged` once each; no change kind on a new ask; baseline advanced only after an accepted send.
- `tests/commands/test_sweep_command.py`: `_QUALIFIER` updated; all existing guards pass.

**Acceptance checks (run by `/sc:implement` QA).**
1. `uv run pytest tests/decisions tests/asks tests/sweep tests/coord_watch tests/commands -q` passes.
2. Fixture run: three ticks over a transcript fixture with one marker ask yield exactly one `asked` line and one relay record in `asks.json` (REQ-989002).
3. Fixture: a human reply after two marker asks in one record yields two `flagged` lines and zero `answered` lines (REQ-989006).
4. Fixture: a `decided` line plus a `worker_done`-style assistant record leave the id `open` (REQ-989004).
5. `superclaude decisions outstanding` on an empty folder prints zero bytes and exits 0 (REQ-989005).
6. The rule block of `pragmatic.md` (from `- EVERY response includes a DONE / NEXT table.` to `- When no decision genuinely belongs to the user`) holds exactly 2 sub-bullets whose lead ends in `exception.` (REQ-989005).
7. `make verify-sync` passes and `git status --porcelain .claude/` shows no staged path (NFR-006).

## 14. Out of scope and open items

**Out of scope.** Detecting questions written only into files (issue 917 Track C); subagent transcripts and the strict marker match (survey gaps 2 and 3); the dashboard UI and votes (727, 726); the Decide pipelines and the scorer (917); the ask template and category list (1298); any change to `asks.json` delivery or relay-once behaviour; CSV export; migrating old `asks.json` rows into ledger files (old pending rows enter on their next scan; already resolved rows have no answer text to migrate).

**Open items (each blocks only the part named).**
- O-1 (blocks M2 for `session` closures, not the rest): whether a Claude Code transcript distinguishes a prompt typed by a person from text sent into the terminal by Orca. Research step: capture one typed and one `orca terminal send` prompt in a scratch session and diff the two user records' keys. If they cannot be told apart, `session` closures are written with `match` as today plus `flagged` `unverified_source`, and the owner decides whether they close.
- O-2 (blocks worktree resolution): the exact sweep field that maps an ask's `row_id` to a worktree path; the sweep JSON `worktrees` list exists (`report.py`, near line 1031) but the join from a transcript row to it was not read for this variant.
- O-3 (owner decision): show Decide results beside an open ask by default, or only after the human answer (this variant defaults to hidden).
- O-4 (owner decision): whether withdrawing an ask needs the owner's words (this variant: yes, `chat` only) or may also follow a worker's own retraction.
- O-5: the dashboard release gate named by WC-3 timing (`WORKER-CONTRACT.md:63`, "the release 1.8 gates") has no code flag today; `DASHBOARD_ANSWERS_RELEASED` is a new constant, and who flips it is the owner's call.

**Extension scaffolding (for the next consumer).** One registry `EVENTS: dict[str, EventSpec]` in `decisions/record.py` (name, required keys and types, `closes: bool`); the fold reads `closes` and table 5.2 only. A new annotation is one registry entry plus one test; a new closing channel is one row of table 5.2, one WC-3 clause and a `v` bump. Consumers never parse JSONL; they call `decisions.view.build`.
