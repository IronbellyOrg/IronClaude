---
issue: 989
source: .dev/brainstorms/20261217-190230-outstanding-decision-ledger/seed-brief.md
checked_at: aa218cd15 (worktree HEAD, issue-989)
status: proposed
---

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant C (backend persona) -->
<!-- Donors: Variant A (architect persona), Variant B (analyzer persona) -->
<!-- Merge date: 2026-12-17T20:40:41Z -->
<!-- Plan: adversarial/adversarial/refactor-plan.md (Changes 1 to 34) -->

# Outstanding-decision ledger: merged specification

<!-- Source: new (criterion STR-4), merged per Change 1 -->
## Table of contents

1. [Summary and scope](#1-summary-and-scope): [1.1 Built](#11-built), [1.2 Not built](#12-not-built), [1.3 Seed constraints](#13-seed-constraints), [1.4 Verified integration points](#14-verified-integration-points)
2. [Terms and abbreviations](#2-terms-and-abbreviations)
3. [Root-cause trace](#3-root-cause-trace)
4. [Decisions D1 to D8](#4-decisions-d1-to-d8): [4.1 D1](#41-d1-source-of-truth), [4.2 D2](#42-d2-file-format), [4.3 D3](#43-d3-reaching-the-coordinator-branch), [4.4 D4](#44-d4-worker-session-matching-and-ambiguity), [4.5 D5](#45-d5-authorized-closers-and-human-origin), [4.6 D6](#46-d6-change-only-view-location), [4.7 D7](#47-d7-done--next-exemption), [4.8 D8](#48-d8-version-1-decide-and-dashboard-fields)
5. [Record format v1](#5-record-format-v1): [5.1 Envelope](#51-envelope), [5.2 Events](#52-events), [5.3 Per-event fields](#53-per-event-fields), [5.4 Flag reasons](#54-flag-reasons), [5.5 `event_id` rules](#55-event_id-rules), [5.6 Examples](#56-examples), [5.7 Fold](#57-fold), [5.8 Versioning rule](#58-versioning-rule)
6. [Storage, placement, locking and recovery](#6-storage-placement-locking-and-recovery): [6.1 Placement and names](#61-placement-and-names), [6.2 Coordinator checkout lookup](#62-coordinator-checkout-lookup), [6.3 Append](#63-append), [6.4 Size limits](#64-size-limits), [6.5 Reading and damage](#65-reading-and-damage), [6.6 Torn tail](#66-torn-tail), [6.7 Mirror copy each tick and at retire](#67-mirror-copy-each-tick-and-at-retire), [6.8 Repair](#68-repair), [6.9 Privacy and git](#69-privacy-and-git), [6.10 Damaged `asks.json`](#610-damaged-asksjson), [6.11 Forward transcript reader and cursor](#611-forward-transcript-reader-and-cursor)
7. [Closing authority and matching](#7-closing-authority-and-matching): [7.1 Authority table](#71-authority-table), [7.2 Never closes](#72-never-closes), [7.3 Machine-marker constant](#73-machine-marker-constant), [7.4 Selection answers](#74-selection-answers), [7.5 Short code and binding](#75-short-code-and-binding), [7.6 Worker-session free text and owner confirmation](#76-worker-session-free-text-and-owner-confirmation), [7.7 Dispatch asks](#77-dispatch-asks), [7.8 Competing closers and corrections](#78-competing-closers-and-corrections), [7.9 Withdrawal](#79-withdrawal)
8. [Change-only presentation](#8-change-only-presentation): [8.1 Command and exit codes](#81-command-and-exit-codes), [8.2 Fingerprint](#82-fingerprint), [8.3 Last-shown state](#83-last-shown-state), [8.4 Output format](#84-output-format), [8.5 Request path](#85-request-path), [8.6 Check moments and worker-contract changes](#86-check-moments-and-worker-contract-changes), [8.7 `coord_watch` decision kinds muted](#87-coord_watch-decision-kinds-muted), [8.8 Freshness bound](#88-freshness-bound)
9. [Output-style change](#9-output-style-change): [9.1 Line 41](#91-line-41), [9.2 Fifth sub-bullet](#92-fifth-sub-bullet), [9.3 Qualifier renames](#93-qualifier-renames), [9.4 Pinning test](#94-pinning-test), [9.5 Live check and relay wakes](#95-live-check-and-relay-wakes)
10. [Interfaces: shared view, dashboard, Decide](#10-interfaces-shared-view-dashboard-decide): [10.1 Commands](#101-commands), [10.2 Shared read model `decisions-view/1`](#102-shared-read-model-decisions-view1), [10.3 Dashboard](#103-dashboard), [10.4 Decide](#104-decide)
11. [Requirements](#11-requirements): [11.1 Requirement table](#111-requirement-table), [11.2 HIGH invariant rules](#112-high-invariant-rules)
12. [Risks](#12-risks)
13. [Invariants and edge cases](#13-invariants-and-edge-cases): [13.1 Invariants](#131-invariants), [13.2 Edge cases](#132-edge-cases)
14. [Test plan and acceptance checks](#14-test-plan-and-acceptance-checks): [14.1 Test files](#141-test-files), [14.2 Proof that automated events never close](#142-proof-that-automated-events-never-close), [14.3 Acceptance checks](#143-acceptance-checks), [14.4 Live checks needing the owner's go](#144-live-checks-needing-the-owners-go)
15. [Out of scope, deferred items and open items](#15-out-of-scope-deferred-items-and-open-items): [15.1 Out of scope](#151-out-of-scope), [15.2 Deferred items](#152-deferred-items), [15.3 Open items](#153-open-items), [15.4 Negative evidence and what was not checked](#154-negative-evidence-and-what-was-not-checked)

<!-- Source: Base (original, modified) — restructured per Change 1 (citation sentence and frontmatter from Variant B; Built / Not built split from Variant A "1. Summary and scope"); source-of-truth sentence rewritten per Change 5 -->
## 1. Summary and scope

Every `file:line` below was read in this worktree at aa218cd15. A claim that could not be checked is marked UNVERIFIED and no decision rests on it. "Verified" after a citation means the line was re-read for this specification on 2026-12-17.

This is a proposed contract, not a description of a shipped feature. It builds durable questions, exact human answers, and one change-only outstanding view for issue 989 (https://github.com/IronbellyOrg/IronClaude/issues/989). JSONL means one JSON object per physical line (section 2). Each registered worktree owns one JSONL source file; the Coordinator checkout owns `Coordinator.jsonl` and holds a byte mirror of every worktree source.

The coordinator view, the dashboard and the Decide scoring reader use the same event reader and the same derived question rows (the `decisions-view/1` read model, section 10.2). A derived row is rebuilt from events, never edited on its own. The existing ask delivery store, `asks.json`, stays responsible for relay attempts and receipts. Delivery, answer recording and permission to act remain separate facts.

### 1.1 Built

- One append-only JSONL source file per registered worktree, `<worktree root>/.dev/decisions/<worktree-name>.jsonl`, plus the Coordinator checkout's own source, `<Coordinator root>/.dev/decisions/Coordinator.jsonl` (section 6.1).
- A roll-up on the `Coordinator` branch: the folder `<Coordinator root>/.dev/decisions/`, holding one byte mirror per worktree source, refreshed by the existing asks engine module every tick and once more by `/sc:worktrees retire` (section 6.7).
- Writers: the existing asks engine module (it already runs every 300 seconds) appends `asked` events, selection answers and flags; a ledger-only forward transcript reader inside that module finds asks that were asked and answered between two ticks (section 6.11); the new command `superclaude asks answer` records the owner's chat words, reading them from the transcript record itself (section 7.1).
- One read command, `superclaude asks outstanding [--if-changed] [--json] [--all] [--with-decide]`, that folds the sources into the outstanding list and, with `--if-changed`, prints it only when the list changed (section 8).
- One new fifth sub-bullet in the output style `pragmatic.md`, the decision-view exception, that drops the DONE / NEXT table only for an automated check turn (section 9).
- Two fixes found by the root-cause trace (section 3): a damaged `asks.json` is renamed instead of overwritten (section 6.10), and the worker-contract rule "A pending ask is re-reported every 15 minutes." is replaced by the change-only rule, with the owner's go (section 8.6).

### 1.2 Not built

- No new detector: file-only questions are issue 917 Track C. The relay detector in `src/superclaude/cli/sweep/asks.py` stays unchanged.
- No scheduler, no new engine module, no new wake, no database, no dashboard screens, no Decide runner and no new approval route.
- No dashboard answer path in v1: the contract `ledger-answer/1` is specified and refused until released (section 10.3).
- No worker-session free-text closure and no relay-channel closure in v1 (sections 7.1 and 7.6).
- No log rotation, compaction or expiry (section 6.4).

### 1.3 Seed constraints

These constraints from the seed brief hold everywhere in this specification:

- Minimal frontmatter and syntax in the data files: a flat envelope of six keys on every line, no header block, no nested `data` object (section 5.1).
- No second store: no Decide store, no dashboard store, no global answer store. `asks.json` gains no key.
- Only the owner's own answer (a WC-3 channel, section 2) closes an owner decision. Automated messages, worker completion and Decide output never close or count as consent.
- Decide and dashboard fields are optional and versioned until issues 917 and 727 land.
- No push to `master` or `main`; `.claude/` mirrors are never staged.
- The closers and the worker-session matching rule are settled here before any implementation (REQ-989006).

### 1.4 Verified integration points

- `src/superclaude/cli/asks/relay.py` passes scoped discoveries into the existing delivery store, and line 333 (verified) puts `[ASK-RELAY] <ask id>` on line 1 of the relay body.
- `src/superclaude/cli/asks/store.py:48-60` (verified) returns an empty delivery store on unreadable or malformed input; the answer ledger must not copy that behavior. `store.py:63-70` (verified) defines `payload_hash` as SHA-256 over sorted JSON of kind, question and options.
- `src/superclaude/cli/engine/state.py` (verified) supplies `locked` (a sidecar `flock` with a 10-second wait, line 33), `write_atomic` (line 65), `private_umask` (line 109), `root_key` (line 124), `state_base` (line 129) and `engine_dir` (line 139). It does not supply a durable JSONL append transaction; this specification adds one.

All new paths, fields and operations below are proposed. No implementation, migration, tests, staging or deployment is performed by this specification.

<!-- Source: new (criterion CLR-4), merged per Change 2 -->
## 2. Terms and abbreviations

| Term | Meaning in this specification |
|---|---|
| owner | The person whose decisions are recorded (the user who runs the coordinator and workers). Only the owner's own words close a decision. |
| coordinator | The Claude Code session that supervises worker sessions for a project and talks to the owner. Its checkout is the Coordinator checkout. |
| worker session | A Claude Code session working inside one worktree on one task. |
| worktree, registered worktree | A git checkout of this repository. A registered worktree is one listed by `git worktree list` for the same canonical origin repository. |
| Coordinator checkout | The one registered checkout whose branch is exactly `Coordinator`, found by the rule in section 6.2. |
| transcript, record | A Claude Code session log file (JSONL). Each line is a record with a `type` (`user` or `assistant`), a `uuid` and a `timestamp`. |
| uuid | The unique id Claude Code gives each transcript record. The ledger envelope holds no uuid of its own. |
| tool use, `tool_result` | An assistant record block that calls a tool (with a tool use id), and the user record block that carries that tool's result for the same id. |
| ask | A question a session puts to the owner. Three kinds exist today: a marker ask (a line starting `DECISION NEEDED:`), a selection ask (an `AskUserQuestion` tool use) and a Dispatch ask (a Bash `orchestration ask` from a worker). |
| ask id | The detector's identity for an ask: `ask1:<session>:rec:<record uuid>#<n>` for a marker ask, `ask1:<session>:tu:<tool use id>` for a selection or Dispatch ask (`sweep/asks.py:140` and `:198`, verified). |
| short code | A typable pointer to one ask: `q-` plus the first 6 hexadecimal characters of the SHA-256 of the ask id, lengthened to 8 on a collision (section 7.5). |
| `payload_hash` | The existing delivery store's SHA-256 over the ask's kind, question and options (`store.py:63-70`, verified). |
| Run | An Orca orchestration run that owns tasks and workers. Orca is the tool that creates worktrees and terminals and carries messages between sessions. |
| Dispatch | A task sent to a worker inside a Run. A Dispatch ask is a Bash `orchestration ask` from that worker; its `tool_result` carries the coordinator's reply. |
| WC-3 | The worker-contract rule (`src/superclaude/core/WORKER-CONTRACT.md`) listing what counts as the owner's confirmation: (a) the person's own chat message, (b) a dashboard answer row under the person's login, (c) a coordinator relay quoting the person's words; and what never counts. |
| S14 | The worker-contract rule that only the person's own answer settles a terminal ask. |
| Ruling | A worker-contract record of an owner decision that unblocks gated work. A ledger answer never satisfies a Ruling or plan-approval gate by itself (section 7.1). |
| sweep | The read-only scan (`superclaude sweep`, `/sc:sweep`) that reads Orca Runs, worktrees and transcripts and publishes a report of sessions and open asks. |
| tick | One cycle of the engine, run every 300 seconds by the host's cron line; each engine module has its own time budget inside the tick. |
| asks engine module | The existing engine module (`src/superclaude/cli/asks/module.py`) that scans for asks and relays each one once. All ledger writing done by the tick runs inside it. |
| `asks.json` | The existing delivery store (`$XDG_STATE_HOME/superclaude/asks.json`): one row per ask id with delivery and resolution fields. It records relays, never answers. |
| `coord_watch` | The existing change watcher module (`src/superclaude/cli/coord_watch/`) that wakes the coordinator when sweep rows change. |
| `net-status` | The existing command `superclaude asks net-status`, which the coordinator runs at every start, wake and wait timeout (`WORKER-CONTRACT.md:165`, verified to mention `net-status`). |
| `[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]` | Machine markers: the first starts every relay body, the second starts every `coord_watch` wake, the third (proposed, section 8.6) starts every text the coordinator types into a worker terminal. None of them proves who typed a record (section 7.3). |
| source, source file | A JSONL file that a writer appends to and that is authoritative for the events in it: each registered worktree's `<worktree-name>.jsonl` and the Coordinator checkout's `Coordinator.jsonl`. A registered source is a source of a registered worktree, or `Coordinator.jsonl`. |
| mirror | A byte-for-byte copy of a worktree source kept in the Coordinator checkout's `.dev/decisions/` folder. A mirror is never authoritative. |
| byte prefix | File X is a byte prefix of file Y when Y starts with exactly the bytes of X. |
| roll-up | The Coordinator checkout's `.dev/decisions/` folder: all mirrors plus `Coordinator.jsonl`. |
| event | One JSONL line in a source. Status-changing events (closed set) and annotations (open set) are listed in section 5.2. |
| annotation | An event that never changes an ask's status: `flagged`, `classified`, `decided`, `repaired`, `source_retired`. |
| flag | A warning attached to an ask, either written as a `flagged` annotation or computed by the fold (section 5.4). A flag never closes an ask. |
| fold | Rebuilding each ask's status by reading all events in the fixed order of section 5.7. The fold is a pure function of the file bytes. |
| status | `open`, `answered` or `withdrawn`, as set by the fold. |
| `evidence_at` | The time of the owner record (or selection result) that a closing event cites. |
| fingerprint | A SHA-256 over the outstanding list's identity-bearing fields (section 8.2), used to decide whether the list changed. |
| sentinel line | The one-line output `outstanding: unchanged <8 hex>` or `outstanding: empty <8 hex>` that tells the coordinator the list did not need showing (section 8.1). |
| cursor | The stored position `(path, inode, byte offset)` up to which the forward transcript reader has read a transcript (section 6.11). An inode is the file-system number that identifies a file independent of its name. |
| release constant | A Python constant that keeps a deferred route switched off: `DASHBOARD_ANSWERS_RELEASED` and `WORKER_SESSION_CLOSURE_RELEASED`, both False in v1. |
| Decide | Issue 917's recommendation pipelines (quick, standard, deep), which run beside the owner during a deployment week and are scored against the owner's answers. |
| `decisions-view/1` | The one versioned read model that every consumer reads (section 10.2). |
| JSONL | JSON Lines: one JSON object per physical line. |
| LF | The line-feed character `\n`; every committed line ends with one. |
| UTF-8 | The byte encoding of every ledger file. |
| UTC | Coordinated Universal Time; every time is written `YYYY-MM-DDTHH:MM:SSZ`. |
| SHA-256, hex | A cryptographic hash with a 256-bit result, written as 64 lowercase hexadecimal (hex, base-16) characters. |
| fsync | Forcing written bytes to disk before reporting success. |
| flock | An operating-system advisory file lock, taken on a sidecar lock file. |
| KiB, MiB | 1,024 bytes and 1,048,576 bytes. |
| CLI | Command-line interface; here the `superclaude` command. |
| v1 | Version 1 of the record format and of this feature. |
| REQ, FR, NFR | Issue requirement (REQ-989001 to REQ-989006, defined in section 11), functional requirement, non-functional requirement. |
| D-, R-, I-, O- ids | Decision (section 4), risk (section 12), invariant (section 13.1) and open item (section 15.3) numbers. |
| INV- ids | Findings of the debate's invariant probe, cited where a rule closes one; each one cited is resolved by a requirement in section 11 or a risk in section 12. |
| X- ids (debate points) | Points of the adversarial debate that produced this specification (X-006: typed terminal text is recorded like keystrokes; X-008: `coord_watch` never seeded on this host; X-019: a prefix cannot prove origin). They are cited only as provenance; the rule each supports is stated where it is cited. |
| UNVERIFIED | A claim about code or host behavior that was not checked; no decision rests on it alone. |

<!-- Source: Variant B, "2. Root-cause analysis" — merged per Change 3 (RC-8 marked confirmed; prefix sentence dropped) -->
## 3. Root-cause trace

The flow today, end to end, with the link that breaks at each step. Citations in this table were read by Variant B's author at aa218cd15; the ones re-read for this specification are marked verified.

| Step | What happens | Evidence | Broken link |
|---|---|---|---|
| 1 Detect | `detect_asks` returns only open asks from the transcript tail | `src/superclaude/cli/sweep/asks.py:338-373` | none for detection |
| 2 Settle | a marker ask is dropped as soon as any later human record exists; the settling record is not returned | `sweep/asks.py:115-121` (verified) | RC-1: the answer's evidence (record uuid, time, text) is thrown away at the moment it is seen |
| 3 Publish | the sweep JSON lists open asks; text goes through `sanitize`, which folds newlines and neutralises `\|`, HTML tags and links | `src/superclaude/cli/sweep/report.py:1037-1063`, `:796-811` | RC-2: the published question is not verbatim |
| 4 Record | `store.observe` creates a row per new ask id; a pending row missing from a complete scan becomes `reply_observed` | `src/superclaude/cli/asks/store.py:132-192`, `:170-191` | RC-3: "answered" is inferred from disappearance; no answer text, channel, answerer or time is stored (`store.py:12-16`) |
| 5 Record (damage) | `read_store` returns an empty ledger when the file is unreadable; `observe` then writes that empty ledger plus the current asks over the damaged file | `store.py:48-60` (verified), `:132-133`, `:192` | RC-4: one damaged file erases every past row, and every open ask is new again, so it is relayed a second time (`store.py:78-85`) |
| 6 Relay | each pending, undelivered ask is sent once as `[ASK-RELAY] <ask id>` | `src/superclaude/cli/asks/relay.py:330-343` (line 333 verified), `:462-483`; `store.py:209-228` | none; one send per id works |
| 7 Re-report | the contract orders a pending ask to be re-reported every 15 minutes | `src/superclaude/core/WORKER-CONTRACT.md:157` (verified), `:183` | RC-5: repetition is a written rule, not a bug |
| 8 Show | the coordinator's outstanding list has no producer in code: a search for `outstanding decision` in `src/superclaude` finds only `coord_watch/changes.py:17,161`, which is about sweep rows; `coord_watch` excludes terminal asks from its decision set | `src/superclaude/cli/coord_watch/observation.py:80-83` | RC-6: the list the owner sees is rebuilt from the model's memory, so it goes stale and keeps answered items |
| 9 Format | every reply carries a DONE / NEXT table; the only exemption is the `/sc:sweep` summary | `src/superclaude/output-styles/pragmatic.md:41-45` (verified) | RC-7: an automated check that finds nothing still produces a full reply with a table |
| 10 Close (who) | `_is_human_reply` filters six injected prefixes and five nudges; the coordinator types copies of its replies into worker terminals with `orca terminal send --text` | `sweep/asks.py:35-44` (verified), `:76-85` (verified); `WORKER-CONTRACT.md:190`, `:192` | RC-8: text the coordinator typed is a user record with no injected prefix, so it can settle a marker ask; the contract says a relay typed into a terminal does not count (`WORKER-CONTRACT.md:61`). Confirmed: Round 2 of the debate found 214 Orca notices recorded with `origin.kind: human`, `promptSource: typed` (debate point X-006), so text typed into a terminal cannot be told from the owner's keystrokes by record fields. |
| 11 Close (which) | one human reply settles every earlier marker ask of the session | `sweep/asks.py:120` (verified) | RC-9: a reply to question B also closes question A |
| 12 Close (dispatch) | a Dispatch ask is settled by its own `tool_result`, which carries the coordinator's reply, not the person's | `sweep/asks.py:275-291` | RC-10: the coordinator's own word can make an ask `reply_observed`; WC-3 says a coordinator's own word never counts (`WORKER-CONTRACT.md:62`) |

Two facts limit the design:

- Tick budget: the asks module has 45 seconds of a 240-second tick budget (`src/superclaude/cli/asks/module.py:225` per Variant B; UNVERIFIED for this specification). A new module has no room, so the ledger writer runs inside the asks module.
- `coord_watch` has never seeded or sent a wake on this host (`docs/developer-guide/sweep-engine.md:9`, debate point X-008), keys rows by sweep row id, not ask id, and excludes terminal asks on purpose (`observation.py:80-83`). Building the change-only view on it would rest on an unproven path.

Root causes outside this issue: file-only questions and subagent transcripts are never scanned; the 4 MiB tail cap can push an ask out of view before its reply is seen (addressed for the ledger by the forward reader, section 6.11).

<!-- Source: Base (original, modified) — Variant C "Decisions" restructured per Change 4 (D-numbering from Variant A "2. Decisions"; "Falsified by" lines from Variant B "3. Decisions"); individual choices rewritten per Changes 5, 7, 11, 19, 22, 26, 31 -->
## 4. Decisions D1 to D8

One subsection per open question of the seed brief. Each gives the choice, why, what was rejected, and the observation that would prove the choice wrong ("Falsified by").

### 4.1 D1 Source of truth

- Choice: each event has exactly one authoritative copy: the source file its writer appended to. Sources are every registered worktree's `.dev/decisions/<worktree-name>.jsonl` and the Coordinator checkout's `.dev/decisions/Coordinator.jsonl`. A mirror in the Coordinator folder is never authoritative. `Coordinator.jsonl` is a registered source like any other, with one rule for its absence: a `Coordinator.jsonl` that was never created reads as an empty ledger (exit 0), and workspace setup creates it once with `asks create-ledger`, which also writes the creation marker; one that existed (the marker says so) and is now missing, or that cannot be read, is missing evidence and exits 3 `missing_source`, never an empty list. `asks.json` remains the delivery index (relay attempts and receipts) and is not a store of answers.
- Why: the owner requested files in worktrees and a Coordinator roll-up; moving answer truth into user-global state would make those files dependent exports. Recording never depends on the Coordinator checkout being reachable: a worktree writer appends to its own source, and the chat closer appends to `Coordinator.jsonl`, which is the checkout it runs in.
- Reuse the detector's question identity and existing content hash. Never convert delivery disappearance, cancellation or coverage loss into an answer.
- Rejected: two editable stores of answer state; treating the delivery file's resolution field as human consent; a single merged roll-up file as the truth (Variant B's `rollup.jsonl`, withdrawn by its author in Round 2).
- Falsified by: an `answered` event that exists only in a mirror, or a fold that returns a shorter list without exit 3 after a registered source was deleted.

### 4.2 D2 File format

- Choice: append-only JSONL events with a format version on every line and no frontmatter. Every line carries the flat envelope `v`, `event`, `event_id`, `ask_id`, `at`, `by` (section 5.1), then the event's own flat fields; status is a fold of the events (section 5.7).
- Why: exact multiline answers and ordered option objects fit without CSV quoting rules or whole-file rewrites; time to answer needs the ask time and the answer time as separate facts, which an event per fact gives without rewriting a row.
- Rejected: CSV, Markdown status tables and a mutable object per question; each either flattens evidence or hides competing writes.
- Falsified by: a consumer field per ask that cannot be computed by folding its events.

### 4.3 D3 Reaching the Coordinator branch

- Choice: local append first; the asks engine module copies each grown source over its byte mirror in the Coordinator folder every tick; `/sc:worktrees retire` makes the final copy and refuses to retire while they differ (section 6.7).
- Why: workers need not wait for retirement, make commits or update two files together; the tick can retry a copy after any interruption, and a worktree removed without retire loses at most the events of one tick.
- Rejected: copy only at closeout (`/sc:closeout` does not touch worktrees, `src/superclaude/commands/worktrees.md:93`, verified); a read-time-only roll-up that leaves nothing on the Coordinator branch; distributed dual writes pretending to be atomic; Variant B's roll-up-first double write (it fails because the tick runs on the master checkout, not the Coordinator checkout).
- Falsified by: a worktree retired with source and mirror unequal, or an event in a source that never reaches the Coordinator folder within two ticks while the Coordinator checkout is healthy.

### 4.4 D4 Worker-session matching and ambiguity

- Choice: a bound short code or the chat closer's explicit ask id, verified against the saved question hash; selection results by their own tool use id; worker-session free text only flags (sections 7.4 to 7.6).
- Why: one later message can follow several questions, and equal text is not identity.
- Rejected: close every prior question, newest-question wins, text similarity and a model's confidence as a closing rule.
- Falsified by: a fixture with two open asks and one reply naming no bound code that closes an ask that the coordinator's relay window (section 7.5) does not name, or whose words fit both relayed asks and still closes either.

### 4.5 D5 Authorized closers and human origin

- Choice: in v1 only two routes close an ask: the asks engine module for a selection ask's own successful result, and the coordinator's `superclaude asks answer --channel chat`, which reads the owner's record itself, refuses machine records and requires a bound code, the only open entry, or a relay window that names the ask together with a fit of the owner's words to its ledger row (section 7.5). The relay and dashboard channels are defined but refused until their evidence has a producer, and worker-session free text only writes flags (section 7.1).
- Why: the writer's identity is not the answerer's identity. The existing injected-prefix filter is a rejection filter, not proof of a human sender.
- Rejected: a caller-supplied human boolean, a user-role transcript record alone, worker completion, arbitrary file edits and recommendations as consent; a prefix list as proof of human origin (debate points X-006 and X-019).
- Falsified by: any `answered` event whose answer text differs from the text of its cited record, or any closure from a record starting with or containing a machine marker.

### 4.6 D6 Change-only view location

- Choice: the coordinator's own check: `superclaude asks outstanding --if-changed`, run at the moments the coordinator already runs `superclaude asks net-status` (start, wake, wait timeout; `WORKER-CONTRACT.md:165`, verified to mention `net-status`). No new wake, timer or engine module.
- Why: no tick budget remains for a new module (section 3); `coord_watch` has never seeded on this host and excludes terminal asks; the coordinator already runs `net-status` at those moments, so one more command adds no new trigger.
- Rejected: inside `coord_watch` (never seeded on this host, excludes terminal asks); a new engine module (no tick budget); a coordinator-memory comparison.
- Falsified by: a check where the list changed and the command printed only a sentinel, or an unchanged list that printed the list.

### 4.7 D7 DONE / NEXT exemption

- Choice: add a fifth sub-bullet, the decision-view exception, beside the existing sweep chat-summary exception in `pragmatic.md`; it applies only to an automated check turn of a coordinator whose `--if-changed` check exited 0, and it is pinned by the existing test file (section 9).
- Why: the current style only exempts a narrowly defined sweep reply and otherwise requires a table. Normal formatting stays for human conversation, failed checks, worker replies and other coordinator updates.
- Rejected: exempt all coordinators or all automated outputs; both hide unrelated failures and ordinary work reports.
- Falsified by: a reply to the person's own message that omits the table under the decision-view exception.

### 4.8 D8 Version-1 Decide and dashboard fields

- Choice: Decide writes optional `decided` annotations whose fields are provisional until issue 917 merges; Decide results are hidden from `asks outstanding` while an ask is open unless `--with-decide` is given. The dashboard reads `decisions-view/1`; its answer contract `ledger-answer/1` is specified and refused until released. Category and complexity live in a separate `classified` annotation with a named taxonomy version (section 5.3).
- Why: the dashboard needs exact source and answer evidence; Decide needs separate human latency and per-pipeline measurements. The deployment trial's two pipeline results are separate `decided` events; neither is a prerequisite for accepting a human answer.
- Rejected: a second decision store, embedding unbounded pipeline artifacts, and using a dashboard necessity vote as an answer.
- Issue 1298 (https://github.com/IronbellyOrg/IronClaude/issues/1298) was read: it addresses plain-language documents, not category or complexity values. Keep those values out of `asked` and write them only in `classified` once a real taxonomy contract is supplied; do not invent an enum (open item O-4).
- Falsified by: issue 917 merging a result field that cannot be held in a `decided` event without changing `v`.

<!-- Source: Variant B, "4. Record format v1" (envelope, plain-word names, event_id patterns) with Variant A "3.2 Events" and "3.5 Versioning rule" and Base (Variant C) time and conflict rules — merged per Changes 9, 10, 11, 12, 13, 24 -->
## 5. Record format v1

One JSON object per line, UTF-8, ending in LF. Times are UTC `YYYY-MM-DDTHH:MM:SSZ`. Text fields hold the raw text, JSON-escaped; display code sanitizes, the file never does. All hash fields hold 64 lowercase hexadecimal characters on disk. There is no header block and no frontmatter: the `v` key on each line is the whole version marker.

### 5.1 Envelope

Every line carries these six keys and no others at the envelope level; there is no `seq`, no worktree UUID and no nested `data` object.

| Key | Type | Meaning |
|---|---|---|
| `v` | int, always `1` | record format version (section 5.8) |
| `event` | str | event name (section 5.2) |
| `event_id` | str | deterministic id built by the patterns of section 5.5 |
| `ask_id` | str, or null | the detector's ask id; for `flagged` the first candidate; null only on `repaired` lines and on `flagged torn_tail` lines whose fragment names no readable ask, because those concern a file rather than one ask |
| `at` | str, UTC time | when the line was written |
| `by` | str | the writer: `engine:asks` (the asks engine module), `coordinator:<name>` (the `superclaude asks answer` command run by that coordinator), `dashboard:<login>` (reserved, refused in v1), `decide:<config>` (the `superclaude asks decided` command), `retire` (the `/sc:worktrees retire` step), `repair` (the operator repair of section 6.8) |

### 5.2 Events

- Status-changing events (closed set; adding or changing one bumps `v` and needs a fold change plus a test): `asked`, `answered`, `withdrawn`, `corrected`.
- Annotations (open set; never change status; unknown names are kept and ignored by the fold): `flagged`, `classified`, `decided`, `repaired`, `source_retired`.

### 5.3 Per-event fields

All fields are flat and use plain words. "Optional" means the key may be absent; every other listed key is required and may be null only where the type says so.

| Event | Fields after the envelope |
|---|---|
| `asked` | `code` (str, short code, section 7.5); `worktree` (str or null, registered worktree name); `session` (str, session id); `run` (str or null, Run id); `dispatch` (str or null, Dispatch id); `kind` (`marker` \| `selection` \| `dispatch`; `file` reserved for issue 917 Track C); `question` (str, verbatim); `options` (ordered list of `{label, description}`, verbatim); `payload_hash` (str, computed exactly as `store.payload_hash`, `asks/store.py:63-70`, verified; do not add another normalization rule); `asked_at` (str or null: the time of the ask record, never scan time) |
| `answered` | `answer` (str, the verbatim bound span, or the selected labels); `channel` (`selection` \| `chat`; `worker_session`, `relay` and `dashboard` reserved and refused in v1); `evidence_at` (str or null, time of the cited record); `match` (`tool_result` \| `bound_code` \| `named_by_cli` \| `confirmed`); `payload_hash` (str, must equal the `asked` value); `evidence` (`{record_uuid, transcript}` or `{tool_use_id, transcript}`); optional `selected_options` (list of zero-based option indices, each satisfying 0 <= index < option count); optional `shared_span` (true when one span answered several bound codes) |
| `withdrawn` | the `answered` fields except that `channel` is always `chat` and `match` is never `tool_result`, plus `reason` (str, the owner's verbatim record text) |
| `corrected` | `corrects` (str, the `event_id` being corrected); `status` (`open` \| `answered` \| `withdrawn`); `answer` (str or null, verbatim owner words); `channel` (always `chat`); `match` (`bound_code` \| `named_by_cli`); `evidence_at`; `payload_hash`; `evidence` |
| `flagged` | `reason` (section 5.4); `candidates` (list of ask ids, may be empty); `words` (str or null, verbatim candidate text); `evidence` (object or null); optional `offset` (int, byte offset, for `torn_tail`); optional `refused` (object, the refused event body, for `event_conflict` and `payload_conflict`) |
| `classified` | `category` (str); `complexity` (str); `taxonomy_version` (str). It changes neither question text nor closing authority. |
| `decided` | `pipeline` (`quick` \| `standard` \| `deep`); `config` (str); `attempt` (str); `answer` (str or null); optional `status` (`succeeded` \| `failed` \| `cancelled` \| `timed_out`); `tokens` (int or null); `seconds` (number or null); `result_ref` (str or null, path of the `decide-result/1` file). All `decided` fields are provisional until issue 917 merges. Missing is null, never zero. |
| `repaired` | `source` (str, source file name); `evidence_copy` (str, path of the preserved original); `valid_bytes` (int, length of the validated prefix kept) |
| `source_retired` | `source` (str, source file name); `retired_at` (str, UTC time of the retire step) |

### 5.4 Flag reasons

Written flag reasons (each is a `flagged` line):

| Reason | Written by | Meaning |
|---|---|---|
| `ambiguous_reply` | none in v1; worker-session matching after `WORKER_SESSION_CLOSURE_RELEASED` becomes True | a reply with more than one candidate and no bound code |
| `unverified_source` | asks engine module | worker-session free text that might answer the candidates; closes nothing (section 7.6) |
| `hash_mismatch` | asks engine module, or `superclaude asks answer` (which also exits 2) | the answer points at a `payload_hash` that differs from the `asked` value (section 7.5) |
| `selection_not_answered` | asks engine module | a selection result that is an error, a rejection, an interrupt, names no listed label, or repeats a label ambiguously (section 7.4) |
| `machine_record` | asks engine module (`superclaude asks answer` exits 2 and writes nothing) | a cited record refused by the machine-marker constant (section 7.3) |
| `context_request` | the closer that met it (`superclaude asks answer` also exits 2) | a bound span that is empty, a nudge, or ends with `?` (section 7.5) |
| `unresolved_worktree` | asks engine module | no registered worktree resolves for the ask; its events go to `Coordinator.jsonl` (section 6.1) |
| `torn_tail` | any writer, during append | the source did not end with LF; `offset` names the torn fragment's byte offset (section 6.6) |
| `event_conflict` | any writer (`superclaude asks answer` and `superclaude asks decided` also exit 2) | same `event_id`, different body; `refused` holds the refused body (section 5.5) |
| `payload_conflict` | asks engine module | the detector reports a changed `payload_hash` under an ask id that already has `asked`; `refused` holds the refused `asked` body (section 5.5) |
| `ambiguous_code` | the closer that met it (`superclaude asks answer` also exits 2) | a code that matches two open asks (section 7.5) |

Computed flags (produced by the fold, never written): `missing_evidence` (a closing event with no `asked` line in any source, or a registered source unreadable), `double_close` (section 5.7), `invalid_close` (section 7.1), `possible_duplicate` (section 5.7), `no_evidence_time` (section 5.7).

### 5.5 `event_id` rules

| Event | `event_id` pattern |
|---|---|
| `asked` | `asked:<ask_id>` |
| `answered` | `answered:<ask_id>:<evidence ref>`, where evidence ref is the cited record uuid, or `tu:<tool use id>` for a selection result |
| `withdrawn` | `withdrawn:<ask_id>:<record uuid>` |
| `corrected` | `corrected:<ask_id>:<record uuid>` |
| `flagged` | `flagged:<reason>:<ask_id>:<evidence ref or byte offset>`; when `ask_id` is null, the source file name stands in its place; for `payload_conflict` the last part is the refused `payload_hash` |
| `classified` | `classified:<ask_id>:<taxonomy_version>` |
| `decided` | `decided:<ask_id>:<pipeline>:<config>:<attempt>` |
| `repaired` | `repaired:<source name>:<UTC time>` |
| `source_retired` | `source_retired:<ask_id>:<source name>` |

Under the lock the writer looks for the `event_id` in the file. The same `event_id` with the same body, ignoring `at`, is a no-op that returns the original line. The same `event_id` with a different body is refused (exit 2 `event_conflict` for a CLI writer) and recorded as `flagged event_conflict` whose `refused` field holds the refused body; history is never overwritten. For an `asked` event the refusal is recorded as `flagged payload_conflict` instead, because a changed question under one ask id is a conflict, never an overwrite: a revised question needs a new detector identity. Repeated scans, mirror copies and retries reuse the same `event_id`; observation time never participates.

### 5.6 Examples

One complete single-line example per event and per written flag reason. Each line is a standalone example; the lines are not one consistent history. Hashes and short codes are real: `payload_hash` was computed on 2026-12-17 with `superclaude.cli.asks.store.payload_hash` over each example's kind, question and options, and each code is `q-` plus the first 6 hex of the SHA-256 of its ask id. The example asks are:

| Ask | `ask_id` | `code` | `payload_hash` |
|---|---|---|---|
| marker ask 1 | `ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0` | `q-ff6c8d` | `51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd` |
| selection ask 2 | `ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC` | `q-64835c` | `6e38f83b7bb7784ed76e2e3eed8bc0747a61e6ed046581011278a57f8ed3ad46` |
| marker ask 3 | `ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0` | `q-045c5a` | `5b3dc59c880234758e5b459199fce8bfc79b8666ec82120309f42c27c254d882` |
| marker ask 4 | `ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1` | `q-3ed68e` | `60679489f28e03f6e11c7183bd15a956de68f505a18639842f6594f44ec52bde` |

The shape of a successful selection `tool_result` is UNVERIFIED until captured from a live transcript (section 7.4, open item O-2); the selection examples show only the ledger lines, and the `words` of the `selection_not_answered` example is an illustrative result text, not a captured one.

Events:

```jsonl
{"v":1,"event":"asked","event_id":"asked:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:10:05Z","by":"engine:asks","code":"q-ff6c8d","worktree":"issue-989","session":"6f1c2d40","run":null,"dispatch":null,"kind":"marker","question":"Approve the plan at .dev/tasks/to-do/x/x.md?","options":[],"payload_hash":"51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd","asked_at":"2026-12-17T19:06:41Z"}
{"v":1,"event":"asked","event_id":"asked:ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","ask_id":"ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","at":"2026-12-17T19:10:05Z","by":"engine:asks","code":"q-64835c","worktree":"issue-989","session":"6f1c2d40","run":null,"dispatch":null,"kind":"selection","question":"Which branch should the fix target?","options":[{"label":"integration","description":"the testing branch"},{"label":"master","description":"the production branch"}],"payload_hash":"6e38f83b7bb7784ed76e2e3eed8bc0747a61e6ed046581011278a57f8ed3ad46","asked_at":"2026-12-17T19:07:30Z"}
{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC:tu:toolu_01Hk8vQm2xYzA3bC","ask_id":"ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","at":"2026-12-17T19:10:05Z","by":"engine:asks","answer":"integration","channel":"selection","evidence_at":"2026-12-17T19:08:02Z","match":"tool_result","payload_hash":"6e38f83b7bb7784ed76e2e3eed8bc0747a61e6ed046581011278a57f8ed3ad46","evidence":{"tool_use_id":"toolu_01Hk8vQm2xYzA3bC","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"},"selected_options":[0]}
{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:21:03Z","by":"coordinator:COORD-IronClaude","answer":"approved","channel":"chat","evidence_at":"2026-12-17T19:20:41Z","match":"bound_code","payload_hash":"51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd","evidence":{"record_uuid":"d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:e1f2a3b4-c5d6-4e7f-8a9b-0c1d2e3f4a5b","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:05:30Z","by":"coordinator:COORD-IronClaude","answer":"approved","channel":"chat","evidence_at":"2026-12-17T20:05:12Z","match":"bound_code","payload_hash":"5b3dc59c880234758e5b459199fce8bfc79b8666ec82120309f42c27c254d882","evidence":{"record_uuid":"e1f2a3b4-c5d6-4e7f-8a9b-0c1d2e3f4a5b","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"},"shared_span":true}
{"v":1,"event":"withdrawn","event_id":"withdrawn:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1:f0e1d2c3-b4a5-4968-8776-5a4b3c2d1e0f","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1","at":"2026-12-17T20:30:22Z","by":"coordinator:COORD-IronClaude","answer":"drop it, not needed now","channel":"chat","evidence_at":"2026-12-17T20:30:00Z","match":"bound_code","payload_hash":"60679489f28e03f6e11c7183bd15a956de68f505a18639842f6594f44ec52bde","evidence":{"record_uuid":"f0e1d2c3-b4a5-4968-8776-5a4b3c2d1e0f","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"},"reason":"q-3ed68e: drop it, not needed now"}
{"v":1,"event":"corrected","event_id":"corrected:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:a9b8c7d6-e5f4-4a3b-9c2d-1e0f9a8b7c6d","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:40:19Z","by":"coordinator:COORD-IronClaude","corrects":"answered:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:e1f2a3b4-c5d6-4e7f-8a9b-0c1d2e3f4a5b","status":"answered","answer":"no, keep the branch","channel":"chat","match":"bound_code","evidence_at":"2026-12-17T20:40:00Z","payload_hash":"5b3dc59c880234758e5b459199fce8bfc79b8666ec82120309f42c27c254d882","evidence":{"record_uuid":"a9b8c7d6-e5f4-4a3b-9c2d-1e0f9a8b7c6d","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
{"v":1,"event":"classified","event_id":"classified:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:example-only/1","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:12:00Z","by":"engine:asks","category":"plan-approval","complexity":"small","taxonomy_version":"example-only/1"}
{"v":1,"event":"decided","event_id":"decided:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:quick:q1:a1","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:12:30Z","by":"decide:q1","pipeline":"quick","config":"q1","attempt":"a1","answer":"approve","status":"succeeded","tokens":18234,"seconds":95.2,"result_ref":null}
{"v":1,"event":"repaired","event_id":"repaired:issue-989.jsonl:2026-12-17T21:15:00Z","ask_id":null,"at":"2026-12-17T21:15:00Z","by":"repair","source":"issue-989.jsonl","evidence_copy":"/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/decisions/issue-989.jsonl.evidence-2026-12-17T21:15:00Z","valid_bytes":40960}
{"v":1,"event":"source_retired","event_id":"source_retired:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:issue-989.jsonl","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-18T09:00:00Z","by":"retire","source":"issue-989.jsonl","retired_at":"2026-12-18T09:00:00Z"}
```

Written flag reasons:

```jsonl
{"v":1,"event":"flagged","event_id":"flagged:ambiguous_reply:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:10:05Z","by":"engine:asks","reason":"ambiguous_reply","candidates":["ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1"],"words":"go with the second one","evidence":{"record_uuid":"b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:unverified_source:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:c3d4e5f6-a7b8-4c9d-8e0f-1a2b3c4d5e6f","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","reason":"unverified_source","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"yes, approve it","evidence":{"record_uuid":"c3d4e5f6-a7b8-4c9d-8e0f-1a2b3c4d5e6f","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:hash_mismatch:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:21:03Z","by":"coordinator:COORD-IronClaude","reason":"hash_mismatch","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"approved","evidence":{"record_uuid":"d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:selection_not_answered:ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC:tu:toolu_01Hk8vQm2xYzA3bC","ask_id":"ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","at":"2026-12-17T19:10:05Z","by":"engine:asks","reason":"selection_not_answered","candidates":["ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC"],"words":"The user declined to answer.","evidence":{"tool_use_id":"toolu_01Hk8vQm2xYzA3bC","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:machine_record:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:e5f6a7b8-c9d0-4e1f-8a2b-3c4d5e6f7a8b","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","reason":"machine_record","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"[ASK-RELAY] ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0\nq-ff6c8d\n\nApprove the plan at .dev/tasks/to-do/x/x.md?","evidence":{"record_uuid":"e5f6a7b8-c9d0-4e1f-8a2b-3c4d5e6f7a8b","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:context_request:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:f6a7b8c9-d0e1-4f2a-8b3c-4d5e6f7a8b9c","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:18:44Z","by":"coordinator:COORD-IronClaude","reason":"context_request","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"q-ff6c8d: which plan?","evidence":{"record_uuid":"f6a7b8c9-d0e1-4f2a-8b3c-4d5e6f7a8b9c","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:unresolved_worktree:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:10:05Z","by":"engine:asks","reason":"unresolved_worktree","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":null,"evidence":{"record_uuid":"9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:torn_tail:issue-989.jsonl:40960","ask_id":null,"at":"2026-12-17T21:02:11Z","by":"engine:asks","reason":"torn_tail","candidates":[],"words":null,"evidence":null,"offset":40960}
{"v":1,"event":"flagged","event_id":"flagged:event_conflict:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:25:10Z","by":"coordinator:COORD-IronClaude","reason":"event_conflict","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":null,"evidence":null,"refused":{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:25:10Z","by":"coordinator:COORD-IronClaude","answer":"approved with changes","channel":"chat","evidence_at":"2026-12-17T19:20:41Z","match":"bound_code","payload_hash":"51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd","evidence":{"record_uuid":"d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}}
{"v":1,"event":"flagged","event_id":"flagged:payload_conflict:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:258d6e25fed6e2374ac3632de73c9108e464be2424039c622a8562c3dfbe8a1c","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","reason":"payload_conflict","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":null,"evidence":null,"refused":{"v":1,"event":"asked","event_id":"asked:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","code":"q-ff6c8d","worktree":"issue-989","session":"6f1c2d40","run":null,"dispatch":null,"kind":"marker","question":"Approve the revised plan at .dev/tasks/to-do/x/x.md?","options":[],"payload_hash":"258d6e25fed6e2374ac3632de73c9108e464be2424039c622a8562c3dfbe8a1c","asked_at":"2026-12-17T19:06:41Z"}}
{"v":1,"event":"flagged","event_id":"flagged:ambiguous_code:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:0a1b2c3d-4e5f-4a6b-8c7d-9e0f1a2b3c4d","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:12:40Z","by":"coordinator:COORD-IronClaude","reason":"ambiguous_code","candidates":["ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1"],"words":"q-045c5a: yes","evidence":{"record_uuid":"0a1b2c3d-4e5f-4a6b-8c7d-9e0f1a2b3c4d","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
```

The `ambiguous_code` example's two candidates do not really share a code; the test fixture that exercises this flag forces the collision. The example-parsing test of section 14.1 parses every line in these two blocks, validates it against this section's schema, recomputes each `asked` line's `payload_hash` and `code` and every line's `event_id`, and fails on an ellipsis placeholder.

### 5.7 Fold

1. The fold reads every registered source (per source, the live source when readable, else its mirror; section 8.1) and is a pure function of the bytes: the same files read in any order give byte-identical output.
2. Closing events (`answered`, `withdrawn`, `corrected`) of one ask are ordered by `evidence_at`, then channel rank (`selection`, `chat`, `relay`, `dashboard`), then source file name, then byte offset. A null `evidence_at` sorts last and adds the computed flag `no_evidence_time`. This is a policy order, not a claim about which human action happened first.
3. The first closing event in that order sets status. A later closing event with the same terminal status and identical answer text collapses with no flag. A later closing event with a different terminal state (answer versus withdrawal) or different answer text is kept, and the entry carries a `double_close` flag listing both, until an owner `corrected` event naming the corrected `event_id` settles it.
4. A `corrected` event, valid only with chat-channel owner evidence, sets the status it names, overriding the event it corrects; the corrected event stays in history.
5. A closing event whose `payload_hash` differs from the `asked` value is not written (section 7.5). A closing event with no `asked` line in any source is shown with the flag `missing_evidence`. A closing event whose `channel` and `by` pair is not a released row of the authority table is ignored for status and shown with `invalid_close` (section 7.1).
6. Two open asks with the same `payload_hash` in the same source file get the computed flag `possible_duplicate`, shown as one line naming both codes; one owner answer plus a withdrawal of the other settles it.
7. Time to answer, in seconds: `evidence_at` of the applied closing event minus `asked_at`. It is null plus a reason (`asked_at_missing`, `evidence_at_missing`, `negative`) when either time is absent or the result is negative; it is never clamped and never computed from scan time. It is null while open or withdrawn. Decide time is the `decided` event's own `seconds`.
8. Outstanding rows exclude answered and withdrawn rows; resolved history is a separate reader result (`--json --all`, section 10.1), not a second independently writable history file.
9. Annotations (`flagged`, `classified`, `decided`, `repaired`, `source_retired`) and unknown event names never change status.

### 5.8 Versioning rule

- A reader handles `v` up to the highest it knows. A line with a higher `v` is skipped and counted in `skipped_newer`; it is not counted as damage, but it makes the view incomplete (`complete: false`, section 10.2), makes `asks outstanding` exit 3 with reason `newer_version`, and stops mutation: writers refuse to append to a source holding a higher `v`.
- Adding an annotation event or an optional key does not bump `v`. Adding or changing a status-changing event, or changing the meaning of a key, bumps `v` and needs a fold change plus a test.
- Unknown keys are preserved by every copy (mirrors are byte copies) and ignored by the fold.

<!-- Source: Variant A, "4. Storage, placement, locking, recovery" (labelled sub-rules, placement, mirrors, torn-tail newline, reader) with Base (Variant C) "Storage and write contract" (durability, caps, privacy, repair) and Variant B FR-003 (damaged asks.json) — merged per Changes 6, 7, 8, 14, 15, 16, 17, 18 -->
## 6. Storage, placement, locking and recovery

### 6.1 Placement and names

- Source: `<worktree root>/.dev/decisions/<worktree-name>.jsonl`.
- Coordinator source: `<Coordinator root>/.dev/decisions/Coordinator.jsonl`.
- Mirror: `<Coordinator root>/.dev/decisions/<worktree-name>.jsonl`.
- Lock: `decisions.lock` beside the files in each `.dev/decisions/` folder, taken with `locked(path, lock_name="decisions.lock")` (`engine/state.py:33`, verified; 10-second wait, `LockTimeout` after).
- A mirror is bound to its source by the SHA-256 of the source's first line. When a new source with the same worktree name has a different first line (a worktree name reused after an earlier worktree was retired), its mirror is named `<worktree-name>.<first 8 hex of that hash>.jsonl` and is never treated as `mirror_diverged`.
- Paths are resolved from the registered checkout root, never from a filename in a message.
- Which source a writer appends to: a CLI writer appends to the source of the checkout it runs in, found with `git rev-parse --show-toplevel` (the coordinator therefore writes `Coordinator.jsonl`). The asks engine module appends to the source of the ask's worktree, found through the sweep row that carries the ask and that row's worktree path (the exact join field is UNVERIFIED). When no registered worktree resolves, the event goes to `Coordinator.jsonl` together with a `flagged unresolved_worktree` line.

### 6.2 Coordinator checkout lookup

Find exactly one registered checkout on branch `Coordinator` with the same canonical origin identity, through `git worktree list`, never through the engine's `ctx.root` (the host's tick runs on the master checkout). Zero or two matches: copy nothing, record the reason token `coordinator_checkout_missing` or `coordinator_checkout_ambiguous` in the engine status, and make `asks outstanding` exit 3. Local recording continues.

### 6.3 Append

1. The writer runs on local disk only. It takes the source's `decisions.lock` with a ten-second wait; a lock timeout returns retryable without acknowledgement (the CLI exits 3 `lock_timeout`; the module ends `degraded` with reason `lock_timeout`).
2. Under the lock it scans the file for the `event_id` (section 5.5) and for a missing final LF, and refuses to append to a source holding a line with a `v` higher than it knows (section 5.8).
3. If the file does not end with LF, it writes LF first, then appends a `flagged torn_tail` annotation whose `offset` is the byte offset of the torn fragment, then the event (section 6.6).
4. It opens the file with append semantics, writes one serialized UTF-8 record plus LF, handles short writes under the lock, then flushes and synchronizes the file (fsync) before returning success; it synchronizes the directory on first creation.
5. Steps 3 and 4 never rewrite an existing byte.

Two sessions never edit a source directly; several sessions may append to one source only through this locked writer (the narrow shared-writer exception of section 8.6). The writer appends the `asked` event before updating the delivery index, and never holds a delivery-store lock while holding a decision-file lock; either failed step is retried from source evidence.

### 6.4 Size limits

Per event limit: 262,144 bytes including LF. Per source file limit: 67,108,864 bytes. Each mirror carries the same limit as its source. Equality is allowed; one byte over is refused before append. The writer warns through the existing engine health status at 75 percent of a source cap. The Coordinator folder's total only warns at 75 percent of 268,435,456 bytes and never refuses a mirror copy. No automatic rotation, compaction, deletion or expiry exists in v1. Oversized input stays unacknowledged at its source and is reported with its identity and size (the CLI exits 2 `oversized`), never as a truncated question or answer.

### 6.5 Reading and damage

The reader streams lines and parses each on its own. It returns events plus problems `{source, offset, reason}` and never returns an empty result because of a problem. A problem covered by a `torn_tail` annotation (same offset) or lying inside the byte range a `repaired` event names is acknowledged: it is listed in the view's problems but does not fail the check. Any other problem (a malformed terminated line or a bad type) makes the view's first line `ledger damaged: <n> unreadable lines in <path>` and makes `asks outstanding` exit 3 with reason `damaged_source` until repaired. Appends that do not depend on the fold (the tick's `asked` and `flagged` lines) continue; `superclaude asks answer` exits 3 only when the damage stops it reading the ask's `asked` line or the open set (section 8.1). A line with a higher `v` follows section 5.8. Do not silently truncate a damaged file, skip interior corruption or replace corruption with an empty file.

### 6.6 Torn tail

A trailing fragment without LF is uncommitted. The next append writes LF first, so the fragment becomes one bad line and is never glued to the next event, then appends `flagged torn_tail` naming the fragment's byte offset, then its own event (section 6.3). The deterministic `event_id` makes a retry of the interrupted event add it whole; the fragment stays in the file as evidence.

### 6.7 Mirror copy each tick and at retire

1. Each tick, the existing asks engine module, for each registered source that grew, reads the source up to its last LF under the source lock, releases it, takes the destination folder's lock and replaces the mirror (temporary file plus `os.replace`) only when the current mirror is a byte prefix of the source. No operation holds two locks.
2. A mirror that is not a byte prefix of its source is kept. When the source holds a newer `repaired` event, the old mirror is renamed `<name>.diverged-<UTC time>.jsonl` and a fresh full copy is written; otherwise the mirror is left untouched and the tick reports the reason token `mirror_diverged`.
3. `/sc:worktrees retire` (which runs `scripts/worktree_cleanup.py`, `src/superclaude/commands/worktrees.md:15`, verified) copies once more and refuses to retire while source and mirror differ. This is a change to that script; its internals are UNVERIFIED.
4. After a retire with an equal mirror, the retire step appends a `source_retired` annotation to `Coordinator.jsonl` for each still-open ask of that source. The view shows those asks as one counted line (`N open questions from retired worktrees`), not as rows; only the owner's words close them.
5. A registered source whose file was never created is an empty ledger. A registered source whose mirror exists but whose source file is gone is missing evidence: the view marks it and `asks outstanding` exits 3 with reason `missing_source`. A mirror with no registered source is a retired source and is read as complete history.
6. Sources are discovered from registered worktrees (section 2), never from keys in `asks.json`.

### 6.8 Repair

Recovery from damage is an explicit operator repair, never automatic: preserve the original as a private evidence copy, validate a replacement containing the valid prefix, atomically replace the source under the same lock, replay the original source input with its unchanged `event_id`, then append a `repaired` event (written by `repair`) naming the evidence copy and the valid byte count. A mirror that is no longer a byte prefix after a repair is handled by section 6.7 step 2.

### 6.9 Privacy and git

- Files contain private answers: create them with mode 0600 and new folders with mode 0700 (`private_umask`), and reject symlinks.
- No ledger code stages, commits or pushes anything. The coordinator commits the `.dev/decisions/` folder locally on the `Coordinator` branch with its next ordinary commit.
- Pushing that branch needs the owner's explicit go, because the fork is public and the files hold the owner's words.
- Feature branches never stage their own source file; the mirror on `Coordinator` is the committed copy. Whether `.dev/decisions/*.jsonl` is gitignored on feature branches is open item O-6 (UNVERIFIED whether `.gitignore` covers it; the rule is prose only).

### 6.10 Damaged `asks.json`

A damaged `asks.json` (not JSON, not an object, wrong version) is renamed to `asks.json.invalid-<time>` and never overwritten; rows created after that set `duplicate_possible: true` until the next complete scan, so a repeat relay is labelled. `read_store` today returns an empty ledger on a bad file (`asks/store.py:48-60`, verified); the change makes the relay path rename the bad file before writing. `duplicate_possible` already exists for expired relays (`asks/store.py:213-224`, verified) and is reused. Never rebuild a successful-delivery receipt from memory.

### 6.11 Forward transcript reader and cursor

The asks engine module gains a ledger-only reader; the relay detector stays unchanged.

1. For each registered transcript it reads forward from a stored cursor `(path, inode, byte offset of the last complete LF)`. The first cursor of a transcript is byte 0.
2. Each read is capped (the same 4 MiB cap the sweep uses per read; value UNVERIFIED) and advances through complete records only; a half-written last line is not read until its LF arrives.
3. The reader reports every ask after the cursor, open or already settled, with its settling record, and keeps the question-to-tool-use mapping across reads, so a result on a later read binds to its earlier question.
4. It appends `asked` with the record time and, for a valid selection result (section 7.4), `answered`, in the same lock hold, and saves the cursor only after those events are durable.
5. A changed inode, a shrunk file or lost cursor state rereads from byte 0; deterministic `event_id`s make the reread add nothing.
6. While unread backlog remains, the view carries the coverage label `cursor_behind` (printed, not fingerprinted, section 8.2) and never claims complete-current coverage.
7. The cursor file lives in the asks module's own per-root engine state folder, under `engine_dir(root_key(root))` (verified helpers; the module folder name is UNVERIFIED).

<!-- Source: Base (original, modified) — Variant C "Closing authority and matching rules" with Variant B "5. Closing authority and matching rules" (CLI reads the record, short code) and Variant A "5.2 Closing authority table" and "6. Matching and ambiguity rules" (fold-enforced table, relay not written in v1, flag resolution, Dispatch row M5); Round 3 rules for INV-005, INV-021, INV-022 — merged per Changes 19 to 25 -->
## 7. Closing authority and matching

### 7.1 Authority table

| Channel | WC-3 clause | Writer (`by`) | Evidence | Check in code | v1 status |
|---|---|---|---|---|---|
| `selection` | (a) the person's own choice in that session | asks engine module (`engine:asks`), through the tick and the forward reader | the `tool_result` for the ask's own tool use id, with no true `is_error`, each question's chosen label readable and one of that question's listed options | selection rule of section 7.4, with an `is_error` check like the Dispatch detector's (`sweep/asks.py:283-291`, verified) | closes |
| `worker_session` (free text, coded or not) | (a) | asks engine module (`engine:asks`) | a user record after the ask in the same session | machine-marker constant (section 7.3) and the candidate window of section 7.6 | does not close: writes `flagged unverified_source` with the words and candidates; closable only after acceptance check F passes and `WORKER_SESSION_CLOSURE_RELEASED` becomes True |
| `chat` | (a) the person's message in the coordinator's own conversation | `superclaude asks answer` run by the coordinator (`coordinator:<name>`) | the owner's record in the coordinator's own transcript, read by the CLI itself (the answer text is never passed as an argument), not a machine record, with a bound code equal to the code or ask id argument, or, when the record names no code, the named entry being the only open entry in the fold or the entry that the coordinator's relay window names with the owner's words fitting its ledger row and no other relayed entry (`named_by_cli`, section 7.5), and `payload_hash` equal to the `asked` value | sections 7.3 and 7.5 | closes |
| `relay` | (c) a coordinator relay quoting the person's words | none in v1 | owner-source receipt, owning Run, coordinator identity, date and exact scope | `superclaude asks answer --channel relay` exits 2 `relay_deferred` | deferred; the coordinator that holds the owner's words records them as `chat` |
| `dashboard` | (b) an answer row under the person's authenticated login | none in v1 | `ledger-answer/1` from the released, authenticated answer adapter (section 10.3) | `superclaude asks answer --channel dashboard` exits 2 `dashboard_not_released` while `DASHBOARD_ANSWERS_RELEASED` is False | deferred |

`withdrawn` and `corrected` use the `chat` channel only, with the owner's own words naming the question (and, for `corrected`, the `event_id` being corrected).

The fold, not only the writer, enforces this table: an `answered`, `withdrawn` or `corrected` event whose `channel` and `by` pair is not a row, or whose row is not released, is ignored for status and shown with the computed flag `invalid_close`. An accepted closing event changes ledger status only, never execution permission. WC-3's narrower Ruling and plan-approval routes apply unchanged; a ledger answer never satisfies those gates by itself. The supported trust boundary excludes hostile processes running as the same operating-system user; private files cannot defend against such a process rewriting all local evidence.

### 7.2 Never closes

Whatever is in the file, none of these changes status: a `decided` event; a Dispatch ask's `tool_result`; `worker_done`; the `asks.json` resolutions `reply_observed`, `coverage_excluded`, `cancelled` or `closed_unanswered`; elapsed time; nudges (`sweep/asks.py:44`, verified); any record refused by the machine-marker constant (section 7.3); a `source_retired` annotation; any flag; any worker-session free text (section 7.6); a context request (section 7.5); worker retirement, missing scans and Decide results.

### 7.3 Machine-marker constant

One constant of machine markers, shared by `sweep/asks.py` and every closer, holds the six existing injected prefixes (`sweep/asks.py:35-42`, verified) plus `[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]` and the Orca notice header (`You have N (new) orchestration message(s)`; the exact text is to be copied from a live record, UNVERIFIED). A cited record is refused with `machine_record` (exit 2 for the CLI, a `flagged machine_record` line for the tick) when its stripped text starts with any member, or contains `[ASK-RELAY]` or `[SWEEP-CHANGE]` anywhere (a relay can arrive wrapped inside an Orca notice). A closer also refuses a record that contains the ask's stored question text or full ask id outside a bound code span. An ask id or question hash identifies a question; it never authenticates the speaker. The existing rejection rules for meta records, empty messages and tool-result-only records (`_is_human_reply`, `sweep/asks.py:76-85`, verified) apply as an additional filter.

### 7.4 Selection answers

A selection ask is answered only by the `tool_result` for its own tool use id that has no true `is_error` and from whose text the chosen label for each question can be read, each label being one of that question's listed options. The stored `answer` is those labels (one `answered` per question binding when the selection call holds several questions), read by the code from the record, never the whole result. An error, rejection or interrupt result, a successful result naming no listed label, or an ambiguous repeated label (two questions both offering `Yes` cannot be closed by an unbound `Yes`) writes `flagged selection_not_answered` holding the result text, and the ask stays open. The successful-result shape is UNVERIFIED: the label-reading test must use a fixture copied from a live transcript (open item O-2).

### 7.5 Short code and binding

- Each `asked` event carries `code` = `q-` plus the first 6 hex of the SHA-256 of the ask id. When the relay assigns a code already held by another open ask in the fold, it lengthens the new code to 8 hex.
- The relay body shows the code on its second line (`relay.py:334`; the change is UNVERIFIED in detail). This is the only change to the relay body.
- A closer given a code that matches two open asks refuses with `ambiguous_code`.
- A code closes its ask only when bound: it starts a line or is followed by `:`, `=` or ` -`, and its answer is the text from there to the next bound code or the end of the record.
- A span that is empty, a nudge, or ends with `?` writes `flagged context_request` and closes nothing: a request for context is never an answer, even with valid human origin.
- Codes listed together before one shared span (`q-a and q-b: approved`) each close with that span and carry `shared_span: true`, shown in the view.
- An unbound code, or any code inside a quoted (`>`) line or a code fence, is a mention and changes nothing.
- For the chat closer, the ask id or code argument must equal the record's bound code, else exit 2 `pointer_mismatch`. A record that names an ask by id or code but carries no bound `q-` code closes that ask only in these cases. (1) The named ask is the only outstanding entry in the whole fold. (2) The named ask is open with a code and appears as a candidate in the relay window (the relays between the previous person-typed record and the owner's record), and the owner's words fit the named ask's ledger row (an option label of at least 4 characters that is not an affirmation word, or a number of 3 or more digits that is a whole token in the stored question) while no other candidate in the window fits. (3) The owner's words are a bare affirmation, the named ask is the only candidate, and the coordinator's last text before the record showed the question verbatim. Every other case is refused with exit 2 `ambiguous`, a specific `detail` and a `candidates` list, and nothing is written, so the coordinator reports the refusal, checks it against the original exchange and suggests a clearer reply. A relay line names a candidate question; it never proves who spoke or what they meant. The stored closing line is unchanged (`match: named_by_cli`, `evidence` unchanged). `--corrects` is not gated by this rule. A session-continuation summary record and a sidechain record are never the owner's record (exit 2 `not_owner_record`).
- Every closing also checks the saved `payload_hash` and project identity. When the `payload_hash` the answer points at differs from the `asked` value, no closing event is written; the writer appends `flagged hash_mismatch` holding the answer's verbatim words and evidence, and the CLI exits 2 `hash_mismatch`. A changed question under one ask id is a conflict needing a new identity (section 5.5).

### 7.6 Worker-session free text and owner confirmation

In a worker session no free-text record closes anything in v1, even with one open ask and even when it names a bound code. The candidate set is the open asks of that session whose ask record lies after the previous human record and before this reply. The tick writes one `flagged unverified_source` per candidate holding the reply's verbatim words and the candidate list. A record that ends in `?` or is a nudge is never a candidate. Matching never crosses sessions. The view shows the flag and the words.

The owner closes such an ask with one chat message naming the question's code; the coordinator records it with `superclaude asks answer` (`match: confirmed`); the earlier worker-session words stay in the flag as context, never as the closing evidence. Worker-session closure is released only after acceptance check F proves the host records human input differently from `orca terminal send` text; until then the constant `WORKER_SESSION_CLOSURE_RELEASED` is False. An ordinary user-role JSON record is insufficient: an automated terminal injection can look identical.

### 7.7 Dispatch asks

A Dispatch ask (a Bash `orchestration ask`) keeps the detector's canonical `ask1:<session>:tu:<id>` identity; a marker that copies its question in the same exchange is already suppressed by `is_copy` (`sweep/asks.py:352`, verified). No second correlation step exists. A Dispatch ask's `tool_result` carries the coordinator's reply, never the owner's, and never closes. The coordinator records the owner's chat words with `superclaude asks answer --channel chat` before it sends the Dispatch reply.

### 7.8 Competing closers and corrections

Writers never refuse a closing event because another file might hold one; the fold decides (section 5.7). Two closing events with different terminal states or different answer text give the first in fold order plus a `double_close` flag listing both; identical text collapses with no flag. Only an owner `corrected` event, recorded through the chat channel and naming the corrected `event_id`, settles a `double_close` or changes a recorded answer. A corrected event stays in history. A changed question is never corrected in place: it is a new ask with a new identity that can reference the prior one.

### 7.9 Withdrawal

Withdrawal needs explicit owner direction in chat naming this question (by bound code, as the only open entry, or through the relay window and fit rule of section 7.5, which `--withdraw` follows too) and is checked against its `payload_hash`, like an answer. It is recorded as `withdrawn` and never counted as an answer. Worker completion, retirement, missing scans and Decide results never withdraw questions. An answer after a withdrawal is not refused at write time: the fold shows `double_close` until an owner `corrected` event settles it.

<!-- Source: Variant B, "3.6 Where the change-only view lives" and "6. Change-only presentation" (command, fingerprint, output line, request path) with Base (Variant C) empty-state acceptance and per-root state; Round 3 rules for INV-004 and INV-007; Variant B FR-011 (contract change) — merged per Changes 26 to 30 -->
## 8. Change-only presentation

### 8.1 Command and exit codes

`superclaude asks outstanding --if-changed` exits 0 in three cases only:

1. A changed nonempty list: it prints the list (section 8.4), then stores the new fingerprint (store-on-print).
2. Unchanged: it prints exactly one line `outstanding: unchanged <first 8 hex of fingerprint>`.
3. An empty list that became empty, or an empty list on the first run: it prints exactly one line `outstanding: empty <first 8 hex of fingerprint>` and stores it.

Every other outcome exits 3 and prints one line `outstanding: failed <reason token>`. Reason tokens: `exception` (an exception caught at the command's top), `lock_timeout`, `damaged_source` (damage not covered by a `torn_tail` or `repaired` annotation, section 6.5), `newer_version` (section 5.8), `missing_source` (a registered source missing or unreadable in both source and mirror form, or a `Coordinator.jsonl` that existed, as its creation marker records, and is now missing or unreadable; a `Coordinator.jsonl` that was never created reads as an empty ledger, exit 0, and workspace setup creates it once with `asks create-ledger`), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` (zero or two Coordinator checkouts, section 6.2), and `state_write_failed` (a failed state write, including one after the list was printed). Exit 1 is never produced on purpose; an uncaught exception or a process killed by a signal prints no sentinel, and any exit other than 0 gets an ordinary reply.

The fold reads, per registered source, the live source when readable, else its mirror (a byte prefix of the source, section 6.7), and the view records which one it read (`read_from`, section 10.2). A source file that is gone from a still-registered worktree while its mirror exists is missing evidence and exits 3 `missing_source` (section 6.7 step 5); a source registered but readable in neither form is also a failure. The sentinel is the command's last and only output, printed only after every registered source and `Coordinator.jsonl` were read.

Without `--if-changed`, the command always prints the full current list (or the line `No outstanding decisions.`, allowed only on this request path), never reads or writes the last-shown state, and uses the same exit 3 rule: on damage it prints `ledger damaged: <n> unreadable lines in <path>` as its first line, then the list built from the readable lines, then exits 3; on any other failure it prints `outstanding: failed <reason token>` and exits 3.

`superclaude asks answer` exits 0 (applied, or duplicate no-op), 2 (refused), or 3 (failure: lock timeout; unacknowledged damage that stops it reading the ask's `asked` line or the open set; a missing source; a target source holding a higher `v`). Refusal tokens for exit 2: `machine_record`, `unbound_code` (the record names the code only as a mention), `ambiguous_code`, `ambiguous`, `pointer_mismatch`, `hash_mismatch`, `context_request`, `relay_deferred`, `dashboard_not_released`, `event_conflict`, `oversized`, `unmatched` (no open ask has that code or ask id; nothing is written). `superclaude asks decided` uses the same exit codes with the refusal tokens `event_conflict` and `oversized`.

### 8.2 Fingerprint

The fingerprint is the SHA-256 over canonical JSON of the sorted list of `[ask_id, payload_hash, status, sorted set of flag kinds]` for every open entry. Excluded: age, scan time, coverage labels, flag counts, candidate words, classification and Decide results. A new ask changes it. A second candidate of an existing flag kind does not change it (the owner sees the new words on request), and a `double_close` flag appears in it once. Answered and withdrawn entries are not in it, so answering removes an entry and changes the fingerprint once. A damaged source never advances the fingerprint.

### 8.3 Last-shown state

- One JSON file per Coordinator checkout root: `state_base()/superclaude/decisions-view/<root_key(Coordinator root)>.json` (both helpers exist in `engine/state.py`, verified), written with `write_atomic` inside `private_umask` under `locked(path, "decisions-view.lock")`.
- Not the global `$XDG_STATE_HOME/superclaude/decisions-view.json`, not the engine-owned `watch.json` of `coord_watch` (`coord_watch/state.py:24`), and not the committed `.dev/decisions/` folder.
- Contents: `{"v":1,"root":"<absolute Coordinator root>","fingerprint":"<64 hex>","shown_at":"<UTC time>"}`.
- The state file is versioned; an unreadable or wrong-version state file is renamed `<name>.invalid-<UTC time>` and treated as no state (first run), never as unchanged.
- Behaviour: the first nonempty check shows the list once; an unchanged check emits only the sentinel; when the last question closes, the empty fingerprint is stored with the `outstanding: empty` sentinel; a changed nonempty list shows only the current outstanding list, never resolved history or next-work tables.

### 8.4 Output format

- First line: `scan: <last complete scan time> <coverage labels>` (labels such as `cursor_behind` and incomplete-scan labels; section 8.8).
- Then one line per open entry, oldest `asked_at` first: `<code> | <worktree> | <age> | <question, first 160 characters, sanitized for display> | <flags or ->`, then the entry's options numbered as in the relay body.
- A flagged entry adds its verbatim candidate words on an indented line.
- Two `possible_duplicate` entries share one line naming both codes; `source_retired` asks appear as one counted line, `N open questions from retired worktrees`.
- No header, no table border, no DONE / NEXT table. The file keeps raw text; only display sanitizes.

### 8.5 Request path

`superclaude asks outstanding` (no flag) always prints the current list, or `No outstanding decisions.` when empty, for a person's request. It never reads or writes the last-shown state, and the reply uses ordinary formatting. `--json` prints the `decisions-view/1` read model; `--all` adds answered and withdrawn entries (resolved history); `--with-decide` adds `decided` results for open entries (section 10.4).

### 8.6 Check moments and worker-contract changes

All five edits below are to `src/superclaude/core/WORKER-CONTRACT.md` and need the owner's go before release (open item O-3).

1. Replace the sentence "A pending ask is re-reported every 15 minutes." at `WORKER-CONTRACT.md:157` (verified) with "A pending ask is shown again only when the outstanding list changes or the person asks." The `S4 ... re-reported every 15 minutes` rows at `WORKER-CONTRACT.md:175` and `:213` are about person prompts, not asks, and stay unchanged.
2. Add `superclaude asks outstanding --if-changed` to the moments where the coordinator runs `superclaude asks net-status` (`WORKER-CONTRACT.md:165`): every start, wake and wait timeout.
3. Add one sentence: every text the coordinator types into a worker terminal with `orca terminal send` starts with `[COORD-TYPED]`. This is a member of the machine-marker constant (section 7.3), not proof of origin.
4. Add a narrow shared-writer exception: several sessions may append to one `.dev/decisions/` source only through the locked ledger writer of section 6.3 (the existing contract rule it excepts is UNVERIFIED).
5. Write the closing table (section 7.1) and the binding rules (section 7.5) into the contract under S14 before code lands.

### 8.7 `coord_watch` decision kinds muted

The same change mutes the decision kinds in `coord_watch`'s wake output, so `superclaude asks outstanding --if-changed` is the only change-only decision display. `coord_watch` emits `new_decision` (`coord_watch/changes.py:259` and `:299`, verified) and bootstraps outstanding decisions on first seed (`BOOTSTRAP_LINES = 20`, `coord_watch/changes.py:41`, verified); the exact list of decision kinds beyond `new_decision` is UNVERIFIED. The watcher keeps its non-decision kinds. Test: a seeded watcher fixture with a new decision row emits no decision-kind change. This keeps the seed constraint "no second change-only wake beside `coord_watch`": `asks outstanding` is a command run at existing moments, not a wake.

### 8.8 Freshness bound

A selection result or a worker-session reply is observed within one sweep cadence (300 seconds) after a sweep that ends `success` or `degraded`, plus module work. The proposed acceptance target for a healthy host is 600 seconds from worker input to durable event, to be measured, not assumed. Chat closers commit during their call. Replication to the Coordinator folder lags by at most one further tick. Every view prints the scan time it rests on and labels incomplete coverage; a degraded tick cannot prove coverage. Because worker-session free text only flags in v1, this lag affects flags and selection answers, not chat closures.

<!-- Source: Variant A, "8. Output-style change" (qualifier renames) and Variant B, "7. Output-style change" (line 41 sentence, fifth sub-bullet, existing test file), with Round 3 INV-004 sentinel and INV-017 relay-wake rule; Base (Variant C) lines 172-174 intent kept — merged per Change 31 -->
## 9. Output-style change

Target file: `src/superclaude/output-styles/pragmatic.md`. Today line 41 (verified) says "The only exception is the sweep chat-summary exception defined in the four sub-bullets below.", and the four sub-bullets sit at lines 42 to 45 (verified): "Sweep chat-summary exception.", "What establishes the assignment.", "What stays ordinary." and "Scope.". The edit adds a second exception without deleting or changing the sweep exception's eligibility text.

### 9.1 Line 41

The sentence "The only exception is the sweep chat-summary exception defined in the four sub-bullets below." becomes "The only exceptions are the sweep chat-summary exception defined in the four sub-bullets below and the decision-view exception in the fifth." The rest of line 41 is unchanged.

### 9.2 Fifth sub-bullet

Insert after the "Scope." sub-bullet (line 45), at the same two-space indentation, exactly this text:

```markdown
  - Decision-view exception. The ordinary DONE / NEXT table and the WHAT / WHY / RECOMMENDED ACTION wrapper are omitted only when ALL of these hold: (1) the session has a coordinator assignment as defined in "What establishes the assignment" above; (2) the turn's only trigger is an automated check moment (a wake message, a wait timeout or a scheduled check), not a message the person typed and not an `[ASK-RELAY]` message; (3) in this turn the session ran `superclaude asks outstanding --if-changed`, it exited 0 and wrote nothing to stderr. When its stdout is exactly one line that starts with `outstanding: unchanged ` or `outstanding: empty ` followed by 8 hexadecimal characters, the reply contains no text about decisions and no table. Otherwise the reply is that command's stdout word for word. Any other exit code, any error, a reply to the person's own message and a person's request to see decisions use ordinary formatting. This exception may list several already-recorded outstanding questions; it does not authorize creating or batching new decision requests. "What stays ordinary" and "Scope" apply to it as written for the sweep exception. This exception covers no other coordinator message; there is still no general exemption for coordinators.
```

### 9.3 Qualifier renames

The six qualifiers `Except for the sweep chat-summary exception above,` at `pragmatic.md` lines 123, 128, 130, 139, 150 and 167 (verified) become `Except for the chat-presentation exceptions above,`. Every other style cross-reference keeps its text.

### 9.4 Pinning test

Extend the existing `tests/commands/test_sweep_command.py`; no new test file pins this block.

- `_QUALIFIER` (line 38, verified) becomes `Except for the chat-presentation exceptions above,`, and the count assertion (line 623, verified) stays 6.
- The four-sub-bullet test (`:552-556` per Variant B) becomes one bullet with exactly five sub-bullets.
- Assert the new line-41 sentence.
- Assert the fifth sub-bullet starts with `Decision-view exception.` and contains `superclaude asks outstanding --if-changed`, `outstanding: unchanged `, `outstanding: empty ` and `there is still no general exemption for coordinators`.
- Assert the sweep sentence `There is no general exemption for coordinators, for other skills or for file output.` is still present.
- Assert the sweep exception's eligibility text (the sub-bullet at line 42) is byte-identical to today's.

### 9.5 Live check and relay wakes

- Live check before release (owner's go, section 14.4): a coordinator turn that ends with no text after the sentinel is accepted by Claude Code and not shown as an error (UNVERIFIED). If it fails, the owner picks the one fixed word the reply may hold.
- On a relay wake the coordinator shows the relay word for word in an ordinary reply and then the list once, because the new ask changed it; the exemption applies only to a turn whose sole trigger is the automated check.
- A failure may produce an ordinary error report rather than silence. A successful empty check returns control without manufacturing a wrap-up.
- No presentation rule changes the existing ask-relay body, question text, CLI JSON or saved sweep report, except the code line added to the relay body (section 7.5).

<!-- Source: Base (original, modified) — Variant C "Dashboard and Decide interfaces" (context reads, row and detail fields, ledger-answer/1) with Variant B "8. Dashboard and Decide interfaces" (commands on `superclaude asks`) and Variant A "9. Interfaces to the dashboard and to Decide" (decisions-view/1, one function, Decide hidden by default) — merged per Changes 11 and 32 -->
## 10. Interfaces: shared view, dashboard, Decide

Context read for this section: `.dev/issues/409/issue-body.md` describes observation without operational controls; `.dev/issues/727/issue-body.md` separates future answering from longer conversations; `.dev/issues/726/issue-body.md` describes local intervention feedback, not consent; issue 718 (https://github.com/IronbellyOrg/IronClaude/issues/718) currently says none of its report-entry items are planned. Therefore this design adds a ledger read model and a future answer contract, not a restored report-entry writer, another dashboard or a dashboard database.

### 10.1 Commands

All commands are proposed; none exists today. The `asks` command group exists in `src/superclaude/cli/asks/commands.py` (verified), so no second command group is added.

| Command | Purpose | Exit codes |
|---|---|---|
| `superclaude asks outstanding [--if-changed] [--json] [--all] [--with-decide]` | fold and print the outstanding list (sections 8.1, 8.4, 8.5) | 0, or 3 with a reason token (section 8.1) |
| `superclaude asks answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw \| --corrects <event_id>]` | record the owner's chat words as `answered`, `withdrawn` (`--withdraw`) or `corrected` (`--corrects`); the text is always read from the record | 0 applied or duplicate; 2 refused (token list in section 8.1); 3 failure |
| `superclaude asks decided <ask id> --pipeline quick\|standard\|deep --config <name> --attempt <id> [--answer-file <path>] [--status succeeded\|failed\|cancelled\|timed_out] [--tokens N] [--seconds S] [--result-ref <path>]` | append one `decided` annotation (idempotent by `event_id`) | 0, 2 (`event_conflict`, `oversized`), 3 |

`--channel relay` and `--channel dashboard` are accepted by the parser and always refused in v1 (`relay_deferred`, `dashboard_not_released`).

### 10.2 Shared read model `decisions-view/1`

The read model is built by one function in a new module of the existing package (proposed `src/superclaude/cli/asks/ledger.py`). The coordinator text view, the dashboard observer and Decide's scorer all call it; none folds files itself. `superclaude asks outstanding --json` prints it.

| Field | Meaning |
|---|---|
| `schema` | `decisions-view/1` |
| `generated_at` | UTC time the view was built |
| `scan_at` | time of the last complete scan the view rests on |
| `coverage` | list of coverage labels (for example `cursor_behind`) |
| `sources` | per source: `name`, `path`, `read_from` (`source` \| `mirror`), `status` (`ok` \| `missing` \| `damaged` \| `retired`) |
| `problems` | list of `{source, offset, reason}` (section 6.5) |
| `skipped_newer` | count of lines skipped for a higher `v` (section 5.8) |
| `complete` | bool: true only when every registered source was read, no unacknowledged problem exists, `skipped_newer` is 0 and no coverage label is set |
| `items` | per ask: `code`, `ask_id`, `worktree`, `session`, `dispatch`, `kind`, `question`, `options`, `asked_at`, `age_s`, `status`, `flags`, `flag_words`, `category`, `complexity`, `answer` (null or `{channel, answer, evidence_at, match, evidence, time_to_answer_s}`), `decided` (list; empty unless `--with-decide` is given or the status is closed) |

### 10.3 Dashboard

- The selected dashboard row shows the exact question and ordered options, source worktree, session and Dispatch, asked and discovered times, status, classification, matching warning and source freshness.
- Its detail shows the human answer verbatim, answer channel and location, answer time, and separate per-pipeline recommendations and measurements.
- Expose the existing dashboard question key of Run and message id as a source alias only after an adapter proves its mapping to the detector ask id. Never join by question text. Text shown is sanitized by the dashboard at display time; the file keeps the raw text.
- Future answer input is `ledger-answer/1`: `project_id`, `worktree` (registered worktree name), `ask_id`, `expected_payload_hash`, `response_id`, `answer` and optional `selected_options`. The adapter adds actor, time and verified origin receipt server-side.
- The adapter appends through the shared writer to the source of the checkout that runs it; the tick mirrors that source. The dashboard never appends directly to a mirror or to another checkout's source.
- It returns `applied` with the `event_id` only after the event is durable; a duplicate `response_id` returns that original receipt; `ambiguous`, `stale` (the `hash_mismatch` case), `unauthorized`, `unavailable` and `oversized` are distinct refusal results.
- An unavailable canonical source returns `unavailable` and applies nothing; the client keeps its input for an explicit retry with the same `response_id`. No competing temporary answer store accepts it.
- The released dashboard transport may wrap these results in its own protocol; this specification adds no HTTP server, route, port, login system or direct Orca write from the observer.
- The whole answer path is deferred until `DASHBOARD_ANSWERS_RELEASED` is True and acceptance check G passes (section 15.2). A necessity vote from dashboard voting is never an answer.

### 10.4 Decide

- Decide reads the same question identity, hash, text, options and classification from `decisions-view/1`; its adapter references external request, card and result formats rather than redefining their unverified schemas.
- Decide writes `decided` annotations through `superclaude asks decided`. Two deployment-trial pipelines append independent results, including failures; later results remain attached after the human answered and never reopen or settle a question.
- Decide results are hidden from `asks outstanding` while an ask is open unless `--with-decide` is given; they never enter the fingerprint.
- The scoring reader (`--json --all`) groups by question and pipeline configuration and compares recommendations to the recorded human answer. The scorer computes agreement between a pipeline and the human answer and never stores a score in the ledger. Human time excludes pipeline duration and is never a proxy for model runtime.
- A human answer returns to the worker through its already-authorized reply route after local recording, without waiting for Decide, scoring or the Coordinator mirror copy. Mirror lag is reported as health, not a new approval gate.
- Necessity-vote capture, scoring methods and the dashboard's released authentication proof remain owned by their existing features; absent adapters are shown as unavailable, not simulated as live support.

<!-- Source: Base (original, modified) — Variant C "Requirements" (FR-001 to FR-017, NFR-001 to NFR-008 content) in Variant A "10. Requirements" table form with a "Ties to" column; FR-018 to FR-029 and NFR-009 added from the Round 3 invariant rules — merged per Change 33 -->
## 11. Requirements

Issue requirements: durable unresolved questions (REQ-989001), repeated-input suppression (REQ-989002), exact human answers and history (REQ-989003), no automated consent (REQ-989004), change-only presentation (REQ-989005), and closing and matching contracts settled before implementation (REQ-989006). Each requirement below is a must, not an implementation suggestion. The Acceptance column names the check of section 14.3 or the test file of section 14.1 that proves it.

### 11.1 Requirement table

| ID | Requirement (falsifiable) | Ties to | Acceptance |
|---|---|---|---|
| FR-001 | For every own-project ask the detector or the forward reader (section 6.11) reports, exactly one `asked` event exists across all sources after the tick that first sees it, written before any relay send in that tick and holding the verbatim question and ordered options. | REQ-989001, REQ-989002 | check A, check J |
| FR-002 | After a process restart or host reboot, `superclaude asks outstanding --json` lists the same open ask ids as before; an ask that leaves a scan or is coverage-excluded stays open. | REQ-989001, REQ-989004 | check B |
| FR-003 | A repeated observation reuses the detector ask id and `payload_hash` and writes zero lines and no second relay; a changed payload under one ask id writes one `flagged payload_conflict` and no second `asked`. | REQ-989002 | check A; `tests/asks/test_decision_store.py` |
| FR-004 | Relay receipt ownership stays with `asks.json`, including its uncertain-send behavior; nothing claims exactly-once delivery after a lost receipt. | REQ-989002 | `tests/asks/test_asks.py` |
| FR-005 | A closing event is written only for a released row of the authority table (section 7.1), with a bound code, an argument equal to the record's bound code, or `named_by_cli` on the only open entry or on the ask that the relay window and fit rule of section 7.5 select, and with `payload_hash` equal to the `asked` value; it closes at most the matched ask. | REQ-989003, REQ-989006 | check B, check L |
| FR-006 | Every `answered`, `withdrawn` and `corrected` event holds the verbatim answer text read from the cited record, plus `channel`, `evidence`, `by`, `evidence_at` and `match`; `--json --all` returns them as resolved history and the outstanding list never does. | REQ-989003 | check B |
| FR-007 | A worker-session reply closes zero asks; a chat record naming no bound code closes the named ask only as section 7.5 says (the only open entry, or a relay window that names it with a fit and no other fit) and is otherwise refused with exit 2 `ambiguous`, closing zero asks. | REQ-989003, REQ-989006 | check C, check L |
| FR-008 | Agent messages, nudges, `worker_done`, file edits, missing scans, Decide results, Dispatch `tool_result`s and machine records never produce a closing event (list in section 7.2). | REQ-989004 | check C, check K; section 14.2 |
| FR-009 | Withdrawal is written only by `superclaude asks answer --withdraw` from an owner chat record that names the question and matches its `payload_hash`; it is never counted as an answer. | REQ-989003, REQ-989004 | check B |
| FR-010 | Every registered worktree source has a byte mirror in the Coordinator folder within one tick of growing while the Coordinator checkout is healthy; mirrors retain resolved events. | REQ-989001, REQ-989003 | check O |
| FR-011 | `--if-changed` prints a changed nonempty list once and then stores the fingerprint; unchanged and empty outcomes print only the sentinel line of section 8.1. | REQ-989005 | check D |
| FR-012 | `superclaude asks outstanding` without `--if-changed` prints the current list even when unchanged, and exposes incompleteness (exit 3, coverage labels, `complete: false`) instead of claiming that no questions are open. | REQ-989001, REQ-989005 | check D |
| FR-013 | The change-only display adds no wake, timer or engine module: it runs at the existing `net-status` moments (section 8.6), and no presentation event or pending-view state exists in v1. | REQ-989001, REQ-989005 | check D, check H |
| FR-014 | One function builds `decisions-view/1` for the coordinator, the dashboard and Decide; optional Decide data never delays a human reply. | REQ-989003, REQ-989004, REQ-989006 | `tests/asks/test_decision_view.py`, `tests/asks/test_decision_consumers.py` |
| FR-015 | Time to answer is `evidence_at` minus `asked_at` in seconds, or null with reason `asked_at_missing`, `evidence_at_missing` or `negative`; it is never computed from scan time and never clamped. | REQ-989003 | check N |
| FR-016 | While `DASHBOARD_ANSWERS_RELEASED` is False, `--channel dashboard` exits 2 `dashboard_not_released`; in v1 `--channel relay` exits 2 `relay_deferred`; while `WORKER_SESSION_CLOSURE_RELEASED` is False, worker-session free text writes only `flagged unverified_source`. | REQ-989004, REQ-989006 | check F, check G |
| FR-017 | `pragmatic.md` holds the line-41 sentence, the fifth sub-bullet and the six renamed qualifiers of section 9 word for word, and the sweep exception's eligibility text is byte-identical to today's. | REQ-989005 | `tests/commands/test_sweep_command.py` (section 9.4) |
| FR-018 | Each event's only authoritative copy is the source line its writer appended; `Coordinator.jsonl` is a registered source; a never-created one reads as an empty ledger (exit 0) and workspace setup creates it once with `asks create-ledger` (which writes the creation marker), while one that existed (per the marker) and is now missing, or that is unreadable, makes `asks outstanding` exit 3 `missing_source` (INV-001). | REQ-989001, REQ-989003 | check I |
| FR-019 | `asks outstanding --if-changed` exits 0 only in the three cases of section 8.1 and exits 3 with one line `outstanding: failed <reason token>` for every other planned outcome, including zero or two Coordinator checkouts; exit 1 is never produced on purpose (INV-004, INV-007). | REQ-989005 | check D |
| FR-020 | A selection ask closes only by its own non-error `tool_result` whose chosen label per question is one of that question's listed options; any other result writes `flagged selection_not_answered` and leaves the ask open (INV-005). | REQ-989003, REQ-989004 | check M |
| FR-021 | The fold orders closing events by `evidence_at`, channel rank, source file name and byte offset; different terminal states or answer texts give the first plus `double_close`; identical text collapses; only `corrected` settles it (INV-008). | REQ-989003, REQ-989006 | check N |
| FR-022 | The ledger-only forward reader of section 6.11 records an ask asked and answered between two ticks, starting at byte 0 and saving the cursor only after its events are durable (INV-012). | REQ-989001, REQ-989003 | check J |
| FR-023 | One shared machine-marker constant (section 7.3) refuses any cited record that starts with a member or contains `[ASK-RELAY]` or `[SWEEP-CHANGE]` anywhere, or that contains the ask's stored question text or full ask id outside a bound span (INV-021). | REQ-989004 | check K |
| FR-024 | A code closes its ask only when bound (section 7.5); context requests, mentions, quoted lines and code fences close nothing; a 6-hex collision lengthens the new code to 8 hex and a code matching two open asks refuses with `ambiguous_code` (INV-022, INV-009). | REQ-989003, REQ-989006 | check L |
| FR-025 | The tick copy, the retire copy and refusal, reuse naming, repair re-copy and `source_retired` annotations behave as section 6.7 and section 6.1 state (INV-019, INV-014, INV-020, INV-013). | REQ-989001 | check O |
| FR-026 | The fingerprint holds exactly `[ask_id, payload_hash, status, sorted set of flag kinds]` per open entry, and the last-shown state is one file per Coordinator root at the path of section 8.3 (INV-023). | REQ-989005 | check D |
| FR-027 | `coord_watch` emits no decision-kind change in its wake output, including `new_decision` (INV-018). | REQ-989005 | check P |
| FR-028 | After the owner's go, `WORKER-CONTRACT.md` no longer contains "A pending ask is re-reported every 15 minutes." and contains the replacement sentence and the other edits of section 8.6. | REQ-989005 | contract text check after the owner's go (open item O-3) |
| FR-029 | A damaged `asks.json` is renamed to `asks.json.invalid-<time>` and never overwritten; rows created after that carry `duplicate_possible: true` until the next complete scan. | REQ-989002 | `tests/asks/test_asks.py` |
| NFR-001 | Validation and append run under one sidecar lock; crash injection at each write boundary (append, mirror copy, cursor save, state write) loses no previously acknowledged event. | REQ-989001, REQ-989003 | check E |
| NFR-002 | A repeated `event_id` with the same body writes zero lines; a reused `event_id` with a different body is refused (`event_conflict` or `payload_conflict`) without overwriting history. | REQ-989002, REQ-989003 | `tests/asks/test_decision_append.py` |
| NFR-003 | The byte limits of section 6.4 and the 10-second lock wait hold exactly (cap minus one, cap, cap plus one); rejected input stays retryable at its source. | REQ-989001, REQ-989006 | `tests/asks/test_decision_limits.py` |
| NFR-004 | No reader treats malformed, oversized, unknown-version or previously present but now missing evidence as an empty valid ledger. | REQ-989001, REQ-989004 | check D, check I |
| NFR-005 | Ledger files are created 0600 and folders 0700, symlink targets are refused, and no answer text appears in engine health status or routine logs. | REQ-989003, REQ-989006 | `tests/asks/test_decision_limits.py` |
| NFR-006 | The ledger work inside the asks module finishes within 5 seconds for 2,000 entries, so the 45-second module budget holds (budget figure UNVERIFIED, `asks/module.py:225` per Variant B). | REQ-989001, REQ-989005 | check H |
| NFR-007 | A source holding a line with an unknown higher `v` is not appended to; readers and mirrors preserve unknown fields. | REQ-989003, REQ-989006 | `tests/asks/test_decision_store.py` |
| NFR-008 | No extra timer, process-held wait, model call or dashboard decision database is introduced by this ledger. | REQ-989002, REQ-989005, REQ-989006 | check H |
| NFR-009 | Each mirror's cap equals its source's cap; the Coordinator folder's total only warns at 75 percent of 268,435,456 bytes and never refuses a mirror copy (INV-010). | REQ-989001 | `tests/asks/test_decision_limits.py`, check O |

### 11.2 HIGH invariant rules

The seven HIGH findings of the debate's invariant probe are closed by these requirements. Each rule is stated in the section named and proved by the acceptance check named (section 14.3).

| Invariant | Finding in plain words | Rule | Requirement | Acceptance test |
|---|---|---|---|---|
| INV-001 | The declared truth file never held a chat answer | section 4.1, section 6.1 | FR-018 | check I |
| INV-004 | Exit 1 meant both "unchanged, stay silent" and "crashed" | section 8.1 | FR-019 | check D |
| INV-005 | An error selection result closed the ask | section 7.4 | FR-020 | check M |
| INV-008 | "First closing event wins" had no order across files | section 5.7 | FR-021 | check N |
| INV-012 | An ask asked and answered between two ticks never reached the ledger | section 6.11 | FR-022 | check J |
| INV-021 | Citing the coordinator's own relay record closed the ask with the question as its answer | section 7.3 | FR-023 | check K |
| INV-022 | A record that mentioned or questioned a code closed every named ask | section 7.5 | FR-024 | check L |

The twelve MEDIUM findings are carried as requirements (INV-007 in FR-019; INV-009 in FR-024; INV-010 in NFR-009; INV-013, INV-014, INV-019 and INV-020 in FR-025; INV-018 in FR-027; INV-023 in FR-026) or as documented risks (INV-002 as R9, INV-015 as R10, INV-017 as R14; section 12).

<!-- Source: Base (original, modified) — Variant C "Risks" (eight rows and the "design estimates" label) with Variant A/B row numbering; rows R9 to R16 added for the residual risks accepted in Round 3 and Change 8 — merged per Change 33 -->
## 12. Risks

Probabilities are design estimates for active multi-session use, not measured incident rates; impact names the incorrect result.

| # | Risk | Probability | Impact | Mitigation | Detection |
|---|---|---|---|---|---|
| R1 | Automated terminal input looks like a human reply | High without origin receipts | False consent and unsafe continuation | Machine-marker constant (section 7.3), worker-session free text only flags (section 7.6), chat closer reads the record itself | Adversarial fixture with an unprefixed injected user-role record (check C); property test of section 14.2 |
| R2 | A worktree is removed before its last events reach the mirror | Medium | Question or answer missing from Coordinator history | Tick copy every 300 seconds; `/sc:worktrees retire` copies once more and refuses while source and mirror differ (section 6.7) | `missing_source` exit 3; `mirror_diverged` reason token |
| R3 | A crash tears an append | Medium | A fragment line in the source | fsync before acknowledgement; LF first plus a `torn_tail` flag; the deterministic `event_id` lets the retry add the event whole (section 6.6) | `torn_tail` flag and the problems list |
| R4 | Two closers answer one ask in different files | Medium | Two contradictory closures | Fold order and `double_close` until an owner `corrected` event (section 5.7) | Concurrent-writer test and the `double_close` flag |
| R5 | A printed list is lost before the owner sees it (uncertain visible send) | Medium | The owner misses a changed list | No exactly-once promise where the output surface has no receipt; a person's request always prints the full list | The owner's request shows the current list |
| R6 | A private answer is included in a publication (for example a feature branch that stages its own source) | Low under restricted workflow | Disclosure of owner text | Private files; ledger code stages nothing; feature branches never stage sources; ordinary publication approval (section 6.9) | Permission checks and outbound-diff inspection; open item O-6 |
| R7 | The taxonomy or an external Decide format changes | Medium | Misclassified rows or unusable comparison data | Classification only in `classified` with a taxonomy version; provisional nullable `decided` fields; adapter-owned translation | Unknown-version refusal and contract-fixture failure; issue 917 merge review |
| R8 | A full source reaches the byte ceiling | Low initially, certain without maintenance | Recording stops for that source | Health warning at 75 percent, hard refusal without deletion (section 6.4) | Boundary tests and engine health status |
| R9 | Store-on-print marks a list as shown although the model never displays it (compaction, interrupted turn, crashed wake handler; INV-002) | Medium | A changed list stays unseen until it changes again | A person's request always prints the full list; named upgrade: a transcript-checked view id (section 15.2) | None automatic in v1; the owner's request |
| R10 | A question re-asked after a session continuation gets a second ask id (INV-015; whether continuation changes the session id is UNVERIFIED) | Low | Two entries and a second relay for one question | Computed flag `possible_duplicate`; one owner answer plus a withdrawal of the other settles it (section 5.7) | `possible_duplicate` in the view |
| R11 | Keystrokes sent into a terminal pick a selection option (INV-005 residual) | Low | A non-owner selection closes an ask | Accepted; every such answer keeps `channel: selection` | `--json --all` filtered by `channel: selection` |
| R12 | Same-host clock skew orders two closers wrongly (INV-008 residual) | Low | The wrong closer is shown first | Policy order, stated as not a chronology claim (section 5.7) | `double_close` flag |
| R13 | An unknown future machine-injection shape passes the marker constant (INV-021 residual) | Low | A machine record closes an ask through the chat closer | Shared constant used by detector and closers; worker-session closure stays off until check F | Property test over every member of the constant (section 14.2) |
| R14 | On a relay wake the coordinator shows the new ask twice: the relay word for word, then the changed list (INV-017) | High | One extra display of the new ask | Accepted by design: the relay reply is ordinary, the list shows once because it changed (section 9.5) | None needed |
| R15 | The chat closer has no independent human-origin proof beyond markers and binding (Variant C's dissent on INV-021) | Low | A non-owner record in the coordinator transcript closes an ask | The CLI reads the record itself, the marker constant, the binding rule and the hash check; worker-session closure keeps the stronger proof gate (check F) | Every chat closure keeps its record uuid and transcript path for audit |
| R16 | The Coordinator folder is pushed without the owner's go | Low | Owner words published on the public fork | No ledger code pushes; pushing `Coordinator` needs the owner's explicit go (section 6.9) | Outbound-diff inspection before any push |

<!-- Source: Variant A, "12. Edge cases and invariants" (invariants as test assertions, two-column edge table, two rows) with Base (Variant C) "Edge cases and invariants" rows rewritten for the merged rules — merged per Change 33 -->
## 13. Invariants and edge cases

### 13.1 Invariants

Each invariant is a test assertion in the files of section 14.1.

- I1: Every event's authoritative copy is exactly one source line; mirrors repeat it byte for byte.
- I2: Per ask id, at most one `asked` line exists across all sources.
- I3: Status changes only through `answered`, `withdrawn` or `corrected` from a released row of the authority table (section 7.1).
- I4: No code modifies or removes a ledger byte except the operator repair (section 6.8), which preserves an evidence copy and appends `repaired`.
- I5: The outstanding view equals the set of ask ids whose fold status is `open`, nothing else.
- I6: Folding the same bytes in any file order gives the same list and the same fingerprint.
- I7: No automated event (detector, Decide, flag, watcher, worker completion) changes status.
- I8: Each terminal row preserves its original exact owner evidence (record uuid or tool use id, and transcript path).

### 13.2 Edge cases

| Case | Expected behaviour |
|---|---|
| Empty ledger (no file, or zero lines) | The fold gives zero rows; the first `--if-changed` check prints only `outstanding: empty <8 hex>` and stores the empty fingerprint; the plain request prints `No outstanding decisions.` |
| Single ask | Its first valid observation yields one open row; later observations change neither its `asked_at` nor the fingerprint |
| Maximum size | An event or file exactly at its byte cap is accepted; an append that would exceed the cap is refused without any appended byte (section 6.4) |
| Off-by-one | The marker index remains the detector's zero-based suffix (`#0`, `#1`); selected option indices satisfy 0 <= index < option count |
| Duplicate observation | The same ask seen by polling and by Dispatch has the detector's one `tu:` identity; the same ask seen in many ticks writes one `asked` line |
| Restart | Neither an answered row nor the last-shown fingerprint is lost because a process lost memory; both are on disk |
| Concurrent writers | Both take `decisions.lock`; the second waits up to 10 seconds, then the CLI exits 3 `lock_timeout` and the module ends `degraded`; simultaneous identical writes leave one line |
| Same question text twice | Different ask ids remain two open questions; a reply without a bound code closes neither |
| Multiple asks, one answer | Bound codes may answer several (each with its own span, or `shared_span`); an unqualified "yes" answers zero when more than one candidate exists |
| Answer before mirror copy | A worktree answer reaches the mirror together with its earlier `asked` line, because a mirror is always a byte prefix of its source; a chat answer in `Coordinator.jsonl` whose `asked` line is not yet mirrored shows `missing_evidence` until the next tick |
| Answer after withdrawal | Not refused at write time; the fold shows `double_close` until an owner `corrected` event settles it |
| Human asks for context | The question stays open; the record writes `flagged context_request` |
| Cut transcript or changed coverage | Outstanding rows stay; the view carries a coverage label (for example `cursor_behind`); no answer is inferred |
| Unknown question on answer submission | `superclaude asks answer` exits 2 `unmatched` and writes no closing event |
| Clock skew | Original times are kept; time to answer is null with reason `negative`, never clamped to zero |
| Recommendation after answer | Only a `decided` annotation is appended; human status and human time to answer are unchanged |
| Interrupted mirror copy | The old mirror (still a byte prefix) is kept; the next tick copies again; a retry adds nothing new |
| Answered ask seen open again by a later scan | Status stays answered; `asked` already exists, so nothing is written |
| Reply in a session whose ask is in `Coordinator.jsonl` (unresolved worktree) | Matching uses the session id, not the file, so it still finds the ask |

<!-- Source: Base (original, modified) — Variant C "Test plan and acceptance checks" (test files, checks A to H) with Variant A "13. Test plan and acceptance checks" (runnable checks per requirement) and Variant B "12. Verification plan" (three-layer proof, live checks needing the owner's go); checks I to P from the Round 3 rules — merged per Change 34 -->
## 14. Test plan and acceptance checks

All file names below are proposed test files, not claims that tests already exist. Use temporary worktrees and private temporary state; never exercise real owner approvals.

### 14.1 Test files

- Add `tests/asks/test_decision_store.py`: valid schemas for every event, exact Unicode and newlines, repeated observations, `payload_conflict`, empty files, restart, separate history, refusal to append to a source with a higher `v`.
- Add `tests/asks/test_decision_append.py`: two processes, simultaneous duplicate writes, short writes, lock timeout, file synchronization failure, torn first, interior and final lines (`torn_tail` with byte offset), `event_conflict`.
- Add `tests/asks/test_decision_matching.py`: bound codes, selection results, the worker-session candidate window, two identical texts, several pending questions, stale hashes, unrelated human messages, code binding, code collision and lengthening, context requests.
- Add `tests/asks/test_decision_authority.py`: every row of the authority table, a forged human boolean, an unprefixed injection, meta records, nudges, an agent login, machine-marker fixtures, the relay and dashboard refusals, the computed `invalid_close`.
- Add `tests/asks/test_decision_rollup.py`: mirror copy, reuse naming, repair re-copy, retire refusal, Coordinator checkout lookup (zero, one, two matches; branch mismatch; wrong project), missing source, worktree removal before and after a copy, `source_retired`.
- Add `tests/asks/test_decision_limits.py`: byte caps minus one, exact caps and caps plus one using Unicode; no partial append on refusal; per-mirror caps and the folder warning; symlink refusal; file and folder modes.
- Add `tests/asks/test_decision_view.py`: `decisions-view/1` keys, the fingerprint contents, the sentinel lines, every exit code and reason token of section 8.1, the per-root last-shown state and its invalid-file rename.
- Add `tests/asks/test_decision_cursor.py`: the forward reader and cursor of section 6.11.
- Add `tests/asks/test_spec_examples.py`: parses every JSON line inside the `jsonl` blocks of section 5.6 of this specification, validates it against the schema of section 5, recomputes each `asked` line's `payload_hash` and `code` and every line's `event_id`, and fails on an ellipsis (`...` or `…`) or a placeholder hash value such as `H`.
- Add `tests/asks/test_decision_consumers.py`: two Decide pipelines, a failure and a late result, independent human latency, byte-identical mirrors, Decide results hidden without `--with-decide`.
- Add `tests/observe/test_decision_adapter.py`: shared rows, source alias mapping, missing measurements, no observer-side Orca writes and gated answer-adapter fixtures.
- Extend `tests/asks/test_asks.py`: unchanged successful relay receipts suppress duplicate sends; a damaged `asks.json` is renamed, not overwritten, and later rows carry `duplicate_possible`.
- Extend `tests/coord_watch/test_changes.py`: a seeded watcher fixture with a new decision row emits no decision-kind change.
- Extend `tests/commands/test_sweep_command.py`: the pins of section 9.4.

### 14.2 Proof that automated events never close

Three layers prove REQ-989004:

1. Static: a test reads the ledger writer module and asserts that `answered`, `withdrawn` and `corrected` events are built only in the selection path (section 7.4) and in `superclaude asks answer`, and that neither reads `asks.json` resolutions, `worker_done`, `decided` events or a Dispatch `tool_result`.
2. Property test: generate transcripts of random sequences of assistant asks, tool results, records starting with or containing every member of the machine-marker constant, nudges, `[COORD-TYPED]` copies and coordinator messages, with no owner record; run the tick path; assert the count of closing events is zero. Run it on worker and coordinator fixtures.
3. Fold test: append every annotation kind and events with an unknown name to an open entry; assert it stays open.

### 14.3 Acceptance checks

| Check | Procedure and expected result | Proves |
|---|---|---|
| A | Observe one marker ask twice, one selection ask, and one Dispatch ask whose marker copy is suppressed; expect exactly three rows: one marker, one selection, one Dispatch with its `tu:` id. | FR-001, FR-003 |
| B | Answer the marker row through the chat closer and the selection row through its own result fixture; expect one closure each, exact answer bytes and evidence locations, separate history, and identical results after a restart. Withdraw a third row in chat; expect `withdrawn`, never counted as answered. | FR-002, FR-005, FR-006, FR-009 |
| C | Inject worker completion, a model recommendation and an untrusted user-role record; expect zero closures and one `flagged unverified_source` for the untrusted candidate. | FR-007, FR-008 |
| D | Run successful checks for the empty-first, new, unchanged, answered-last and person-requested states; expect `outstanding: empty <8 hex>`, the list, `outstanding: unchanged <8 hex>`, `outstanding: empty <8 hex>`, and the list with ordinary formatting. A fold patched to raise `RuntimeError`, a lock held past its timeout, a deleted `Coordinator.jsonl` and zero Coordinator checkouts each give no sentinel and exit 3; a process killed by a signal gives no sentinel. | FR-011, FR-012, FR-013, FR-019, FR-026, NFR-004 |
| E | Interrupt the append, the mirror copy, the cursor save and the state write at each boundary; expect acknowledged events retained, uncertain work reported and no silent disappearance. | NFR-001 |
| F | Host origin gate: prove that an actual host input capture distinguishes direct human entry from `orca terminal send` text before `WORKER_SESSION_CLOSURE_RELEASED` is set True; schema fixtures alone do not pass this gate. | FR-016 |
| G | Dashboard release gate: before release, `--channel dashboard` exits 2 `dashboard_not_released` and writes nothing; once the released adapter exists, verify an authenticated human response end to end. | FR-016 |
| H | Exercise the 2,000-entry ledger workload inside the asks module and confirm the 5-second target; confirm no new engine module, timer or wake is registered; run the full test suite, lint and `make verify-sync`. | FR-013, NFR-006, NFR-008 |
| I | A chat closer answers an ask from worktree W: the `answered` line exists only in `Coordinator.jsonl`; deleting W's source and mirror after W is unregistered still folds to `answered` plus a `missing_evidence` flag for the absent `asked` line; deleting `Coordinator.jsonl` makes `asks outstanding` exit 3 naming that file. | FR-018, NFR-004 |
| J | A selection ask and its valid result appended between two ticks give `asked` and `answered` with record times; a marker ask plus a reply between ticks give `asked` plus a flagged candidate; splitting ask and result across two reads still binds them; an unresolved ask before the old tail is found; truncating and rewriting the file adds no duplicate line; a crash before the cursor save adds no duplicate; a half-written last line waits; a read cut by the cap labels the view `cursor_behind`. | FR-001, FR-022 |
| K | A fixture copied from the real delivered relay record (leading LF, notice header, `origin.kind: human`, `promptSource: typed`) writes no `answered` and one `flagged machine_record`; `q-ab12cd: use main` in an owner record answers `use main`. | FR-008, FR-023 |
| L | `q-ab12cd: which branch?` gives no `answered`; `q-ab12cd: main. q-cd34ef: skip it` gives two answers with their own spans; `q-ab12cd and q-cd34ef: approved` gives two answers marked `shared_span`; `see q-ab12cd` and `> q-ab12cd: main` give nothing; a code matching two open asks refuses `ambiguous_code`; a chat record naming no code while two entries are open and no relay window names the ask exits 2 `ambiguous`, and with a relay window that names it and a fit only that ask closes (section 7.5). | FR-005, FR-007, FR-024 |
| M | An `is_error: true` selection result stays open and flagged `selection_not_answered`; a result naming a listed label gives `answered` holding only that label; a successful result naming no listed label stays open and flagged; two questions both offering `Yes` are not closed by an unbound `Yes`. The label-reading fixture is copied from a live transcript (open item O-2). | FR-020 |
| N | A selection answer at T1 in W's source and a different chat answer at T2 in `Coordinator.jsonl` fold to the T1 answer plus `double_close`; the same files read in any order give byte-identical output; equal times resolve by channel rank; the same text twice gives no flag; time to answer is null with the right reason for a missing or negative time. | FR-015, FR-021 |
| O | A grown source reaches its mirror within one tick; a mirror that is not a byte prefix is kept and reported `mirror_diverged`; after a `repaired` event the old mirror is renamed `.diverged-<UTC time>.jsonl` and a fresh copy written; retire refuses while source and mirror differ; a reused worktree name gets a hash-suffixed mirror; retire appends `source_retired` for each open ask, shown as one counted line; the folder total only warns. | FR-010, FR-025, NFR-009 |
| P | A seeded `coord_watch` fixture with a new decision row emits no decision-kind change in its wake output. | FR-027 |

### 14.4 Live checks needing the owner's go

Each live check runs only with the owner's go:

- A marker ask in a throwaway worker, answered by selection, appears as `answered` with `channel: selection` within one tick.
- `superclaude asks outstanding --if-changed` run twice in the coordinator prints the list once, then only the sentinel.
- A coordinator turn that ends with no text after the sentinel is accepted by Claude Code and not shown as an error (section 9.5).
- Capture one typed and one `orca terminal send` record and diff their keys (input to check F).
- Capture one real successful `AskUserQuestion` result (the fixture for section 7.4 and check M).

This specification run executes none of those tests.

<!-- Source: Base (original, modified) — Variant C "Out of scope and open items" with Variant A "14. Out of scope and open items" ("each blocks only the part named") and Variant B "13. Out of scope and open items"; process note (base line 289) removed — merged per Changes 8, 26, 29, 34 -->
## 15. Out of scope, deferred items and open items

### 15.1 Out of scope

Not built here: file-only ask detection (issue 917 Track C) and subagent asks; Decide scheduling, Decide scoring rules and storing scores; dashboard authentication and screens (issues 727 and 726); database storage; cross-host replication; automatic pruning, rotation or archiving; broader output-style cleanup; any change to how `asks.json` sends relays beyond section 6.10 and the code line in the relay body (section 7.5).

### 15.2 Deferred items

Each item stays off in v1 until the named condition holds:

- Dashboard answer row: until `DASHBOARD_ANSWERS_RELEASED` is True and acceptance check G passes.
- Decide scoring writes: agreement is computed by the scorer and never stored in the ledger; only `decided` annotations are written.
- The file-question detector: issue 917 Track C (`kind: file` is reserved).
- The relay channel (WC-3 clause c): until the evidence it needs (owner-source receipt, owning Run, coordinator identity, date and exact scope) has a producer.
- Worker-session free-text closure: until acceptance check F passes and `WORKER_SESSION_CLOSURE_RELEASED` is set True.
- A transcript-checked view id that would replace store-on-print: store the fingerprint only when an assistant record in the coordinator's transcript holds the printed view id (risk R9).

### 15.3 Open items

| Id | Open item | Blocks |
|---|---|---|
| O-1 | Host origin proof: whether a Claude Code transcript distinguishes a prompt typed by the person from text sent into the terminal by Orca. Research step: capture one typed and one `orca terminal send` record in a scratch session and diff their keys (section 14.4). The current transcript rejection filter alone cannot satisfy it. | worker-session closure only |
| O-2 | A real successful-selection fixture: the shape of a successful `AskUserQuestion` `tool_result` is UNVERIFIED. | release of selection closure |
| O-3 | The owner's go on the worker-contract edits of section 8.6, including the replacement of the 15-minute re-report rule (the owner's rule from issue 980). | release of the change-only display |
| O-4 | A taxonomy contract: issue 1298 addresses plain-language documents, not category or complexity values. Obtain the actual taxonomy contract; until then no `classified` events are written and classification-dependent trial routing stays outside this ledger. | classification only |
| O-5 | Who owns `DASHBOARD_ANSWERS_RELEASED` and the release 1.8 gates named by WC-3 timing (`WORKER-CONTRACT.md:63`); the constant is new and flipping it is the owner's call. | the dashboard channel only |
| O-6 | Whether `.dev/decisions/*.jsonl` is gitignored on feature branches (UNVERIFIED whether `.gitignore` covers it; the rule is prose only). | nothing in v1 |
| O-7 | The Decide formats (`decide-request/1`, `decide-card/1`, `decide-result/1`) exist only in the issue 917 worktree, not in this checkout; no compatibility claim is made beyond stable question identity, content hash and versioned adapter fields. | finalizing the `decided` fields only |

### 15.4 Negative evidence and what was not checked

- The local glob for dashboard issue 718 found no saved issue artifact, so its current body was read through the explicit fork repository; it does not justify restoring report entries.
- `.dev/issues/1298` was absent when searched with Glob; the current issue body was read through the fork repository instead.
- Not checked: the Orca notice header text, the successful `AskUserQuestion` result shape, the asks module's state folder name, the 45-second budget line in `asks/module.py`, the sweep join field from an ask to its worktree, and the internals of `scripts/worktree_cleanup.py`; each is marked UNVERIFIED where it is used.
- No runtime tests, performance measurements, host-origin capture or live dashboard writes were checked.
