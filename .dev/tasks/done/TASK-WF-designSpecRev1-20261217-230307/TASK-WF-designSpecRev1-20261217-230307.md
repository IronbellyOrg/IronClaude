---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpecRev1-20261217-230307
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Build the outstanding-decision ledger (issue 989)

Source: ./source.md
Goal: The owner's unresolved questions persist on disk in append-only JSONL files (one per worktree plus a Coordinator roll-up), the owner's verbatim answers and where they were given are recorded in separate resolved history, only the owner's own answer closes an entry, and a coordinator command prints only the outstanding decisions when the list changed, with one shared read model for the coordinator view, the dashboard and the Decide scoring table.

## Constraints

- Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.

## Phase 1: Record format and the single locked writer

## Task 1: Create the record module with constants, event ids and line validation

Create `src/superclaude/cli/asks/decision_record.py` (standard library only). It defines the constants `MAX_EVENT_BYTES = 262144`, `MAX_SOURCE_BYTES = 67108864`, `MAX_FOLDER_BYTES = 268435456`, `RECORD_VERSION = 1`, `DASHBOARD_ANSWERS_RELEASED = False` and `WORKER_SESSION_CLOSURE_RELEASED = False`; the closed status set `("asked", "answered", "withdrawn", "corrected")` and the open annotation set `("flagged", "classified", "decided", "repaired", "source_retired")`; `build_event_id(event, **parts)` with the patterns of requirements section 5.5; and `validate_line(raw: bytes)` returning an event or a `Problem(source, offset, reason)`. Validation follows requirements sections 5.1 to 5.4 (flat six-key envelope `v`, `event`, `event_id`, `ask_id`, `at`, `by`; per-event fields and types), UTF-8, the event byte limit (equality allowed) and the versioning rule of section 5.8 (a line with `v` above 1 is a `newer_version` problem). Create `tests/asks/test_decision_store.py` with the schema tests.

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_store.py -v` passes; it holds a valid and an invalid line for each of the nine event names, exact Unicode and embedded newlines round-tripping, an unknown annotation name accepted and kept, and a line of cap minus one, exactly the cap and cap plus one bytes (only the last is refused).
- `build_event_id` returns the documented pattern for every event and raises `ValueError` on a missing part; the same inputs always give the same id, so a repeated observation of one ask yields one id (repeated observations do not cause repeated asks).
- A line with `v` greater than 1 returns a `newer_version` problem and is never treated as valid; an `asked` line holds the verbatim question and ordered options plus its source and time fields (unresolved questions persist with source and presentation information).

## Task 2: Implement the locked, idempotent append transaction

Depends on: Task 1

Create `src/superclaude/cli/asks/decision_store.py` with `append(source: Path, event: dict, *, by: str) -> AppendResult` following requirements section 6.3, 6.4, 6.6 and 6.9. Take `decisions.lock` beside the source with `locked(path, lock_name="decisions.lock")` from `src/superclaude/cli/engine/state.py:33` (ten-second wait, `LockTimeout`); under the lock scan for the `event_id` (same id and body returns `duplicate` with zero lines written; same id and different body returns `refused("event_conflict")`, or `payload_conflict` for a changed `asked` payload), refuse a source that holds a line with `v` above 1, write LF first when the file does not end with LF and then a `flagged torn_tail` line whose `offset` names the fragment, write one UTF-8 line plus LF handling short writes, flush and fsync, and fsync the directory on first creation. Create files with mode 0600 and folders with 0700 using `private_umask` (`engine/state.py:109`), entered before `locked(...)` is called because `locked` creates the lock folder with `mkdir(parents=True)` under the process umask (`engine/state.py:45-46`; N-6), refuse symlinks, refuse a source on a network filesystem (read the type from `/proc/self/mountinfo`; unreadable counts as local, and say so in a code comment), and refuse an event over `MAX_EVENT_BYTES` or a source over `MAX_SOURCE_BYTES` before writing. Never rewrite an existing byte. Create `tests/asks/test_decision_append.py` and `tests/asks/test_decision_limits.py`.

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_append.py tests/asks/test_decision_limits.py -v` passes: two processes appending at once lose no line, a duplicate write adds zero lines, a monkeypatched short write is completed, a lock held past ten seconds returns `lock_timeout` without acknowledgement, an fsync failure is not acknowledged, and a final fragment without LF is followed by LF, a `flagged torn_tail` line naming the fragment's original byte offset and then the event (a one-line file's fragment counts as a tail only when it is also the final fragment; review M-4), while a malformed LF-terminated first or interior line gets no flag: it stays an unacknowledged reader problem, `asks outstanding` fails with exit 3 `damaged_source` until operator repair, and appends that do not depend on the fold still work.
- Limits are exact for Unicode input (cap minus one, cap, cap plus one for the event and the source); a refused event leaves the file byte-identical; files are 0600, new folders 0700, and a symlink source is refused.
- A repeated observation of the same ask writes no second line and never produces a second relay-relevant `asked` event; an event is never truncated (oversized input is refused with `oversized`).
- A source in an absent folder, created under a caller umask of 0022, gets a folder of mode 0700 (the private umask is entered before the lock is taken).

## Task 3: Add the streaming reader and the registered-source and Coordinator lookups

Depends on: Task 2

In `src/superclaude/cli/asks/decision_store.py` add `read_source(path) -> ReadResult(events, problems, bytes_read)` (requirements section 6.5: stream lines, a bad line becomes a problem, a problem covered by a `torn_tail` flag at the same offset or inside a `repaired` range is acknowledged, never an empty result because of a problem; an unterminated final fragment that no flag covers is uncommitted bytes, not damage, review M-1), `registered_sources(git_runner)` and `coordinator_checkout(git_runner)` (requirements sections 6.1 and 6.2: sources come from `git worktree list`, never from keys in `asks.json`; the Coordinator checkout is the one registered checkout on branch `Coordinator` with the same canonical origin identity as `origin_repo_name` in `src/superclaude/cli/asks/relay.py:209`; zero or two matches return `coordinator_checkout_missing` or `coordinator_checkout_ambiguous`). Git reads need a new fixed read-only template: read `src/superclaude/cli/asks/policy.py` (Policy objects at lines 22 to 70, `checked_runner` at line 75), add the template `("-C", "<root>", "worktree", "list", "--porcelain")` with the `<root>` pattern `/[^\x00]*` as a new Policy (a tick runs in `/`, so the checkout is named with `-C`, `policy.py:24-26`; leave `ASK_ROOT_GIT` alone, a test keeps it equal to the watcher's template), include it in the `ASK_GIT` composition at `src/superclaude/cli/asks/module.py:216-218`, and update the engine pin tests (M-9): `tests/engine/test_callsite_static.py` (lines 101 to 111 pin the git literals of `asks/*.py` to two calls, so add the third with its reason), `tests/engine/test_callsite_inventory.py` (line 38 reads `ASK_READ_GIT`), `tests/engine/test_registry_modules.py` (lines 56 to 59 pin the git allowlist to `ASK_READ_GIT` plus `ASK_ROOT_GIT`), `tests/engine/test_allowlist_asks.py` and, if it pins the template list, `tests/engine/test_allowlist_isolation.py`. The git allowlist grows by exactly one read-only template. Create `tests/asks/test_decision_rollup.py` with the lookup and reader tests.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py tests/engine/test_allowlist_asks.py tests/engine/test_allowlist_isolation.py tests/engine/test_callsite_static.py tests/engine/test_callsite_inventory.py tests/engine/test_registry_modules.py -v` passes: lookup with zero, one and two Coordinator checkouts, a branch mismatch and a wrong project each give the documented result; a malformed terminated line is a problem that makes the reader report damage, not an empty list.
- A source whose file was never created reads as an empty ledger; a source whose mirror exists but whose file is gone is reported as missing evidence, never as empty.
- The git allowlist contains exactly one new template, in the `-C <root>` form, and no wildcard; `uv run pytest tests/engine -q` still passes, including `tests/engine/test_registry_modules.py` (no new engine module).

## Task 4: Write the format reference document and the example-records test

Depends on: Task 1

Create `docs/reference/decision-ledger.md`: the record format reference (envelope, events, flag reasons, event ids, versioning) with the example records of requirements section 5.6 in fenced `jsonl` blocks, one complete valid single-line example per event type including `corrected`, `flagged` and `torn_tail`. Create `tests/asks/test_spec_examples.py`, which parses every JSON line inside the `jsonl` blocks of that document, validates it with `validate_line` from `decision_record.py`, recomputes every `asked` line's `payload_hash` (as `store.payload_hash` at `src/superclaude/cli/asks/store.py:63`) and `code`, recomputes every line's `event_id`, and fails on an ellipsis or a placeholder hash value. The document is the durable home of the examples (design section 13, decision D-3).

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_spec_examples.py -v` passes and fails when an example line is edited to contain `...` or a wrong hash.
- Every event name of the closed and the open set has at least one example in `docs/reference/decision-ledger.md`, and the document states that the sources hold question text and owner answers verbatim and are private (modes 0600 and 0700).
- `make lint` accepts the new document (markdown lint rules of the repository).
- Package gate (package 1, Tasks 1 to 4): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

## Phase 2: Fold, authority and matching

## Task 5: Share the machine-prefix and nudge lists from the sweep detector

In `src/superclaude/cli/sweep/asks.py` expose the tuple at line 35 (`_INJECTED_PREFIXES`) as the public name `MACHINE_PREFIXES` and the frozenset at line 44 (`_NUDGES`) as the public name `NUDGES`, keeping the private names as aliases so behavior does not change. The only uses are `_is_human_reply` at lines 83 and 85 (Grep over `src` and `tests`: no other use). `detect_asks` reaches 36 symbols (mostly tests), so run the sweep tests after the change. Extend `tests/sweep/test_asks.py` with a test that the public names equal the private ones and that `_is_human_reply` still rejects every prefix and nudge.

Acceptance criteria:
- `uv run pytest tests/sweep tests/skills/test_turn_end_marker.py -q` passes unchanged in behavior.
- `MACHINE_PREFIXES` and `NUDGES` are importable from `superclaude.cli.sweep.asks`, and the private names still exist.
- No new module imports `coord_watch` at top level from this file (import-cycle caution of `src/superclaude/cli/asks/module.py:101-103`).

## Task 6: Build the matching module: machine markers, bound codes, short codes

Depends on: Task 1, Task 5

Create `src/superclaude/cli/asks/decision_match.py` following requirements sections 7.3 and 7.5. Define one machine-marker constant: the existing `MACHINE_PREFIXES` plus `[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]` and the Orca notice header shape `You have N (new) orchestration message(s)` (exact text UNVERIFIED: copy it from a live record when one can be read, else keep the pattern and label the test fixture); `refuse_machine_record(text, ask)` refuses a record that starts with a member, contains `[ASK-RELAY]` or `[SWEEP-CHANGE]` anywhere, or holds the ask's stored question text or full ask id outside a bound span. Add `bind_codes(record_text, open_asks)` (a code is bound when it starts a line or is followed by `:`, `=` or ` -`; the span runs to the next bound code or the end; empty spans, nudges and spans ending in `?` give a `context_request` result that never closes; codes listed together before one shared span each close with `shared_span`; a code inside a quoted `>` line or a code fence is a mention) and `short_code(ask_id, taken)` (`q-` plus 6 hex of the SHA-256 of the ask id, lengthened to 8 on collision; a code matching two open asks is `ambiguous_code`). Create `tests/asks/test_decision_matching.py`.

Covers: REQ-989003, REQ-989004, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_matching.py -v` passes with the acceptance check L fixtures of requirements section 14.3: `q-ab12cd: which branch?` closes nothing; `q-ab12cd: main. q-cd34ef: skip it` gives two answers with their own spans; `q-ab12cd and q-cd34ef: approved` gives two answers marked `shared_span`; `see q-ab12cd` and `> q-ab12cd: main` give nothing; a collision lengthens to 8 hex; a code matching two open asks refuses.
- A fixture copied from the delivered relay record shape (leading LF, notice header, human origin, typed) is refused as `machine_record`, while `q-ab12cd: use main` in an owner record answers `use main` (automated messages never count as an answer; the matching of an answer to its question is reliable and decided before implementation of the closers).
- A stale `payload_hash` (differs from the `asked` value) is refused and recorded as a `hash_mismatch` result, never as a close.

## Task 7: Build the fold: status, closing order, flags and time to answer

Depends on: Task 3, Task 6

Create `src/superclaude/cli/asks/decision_fold.py` with `fold(sources, *, registered) -> Fold` (rows per ask id, flags, problems, coverage labels, `complete`), `closing_order_key(event)` and `time_to_answer(row)`, following requirements sections 5.7, 7.1, 7.2 and 7.8. Status is a fold of events; closing events are ordered by `(evidence_at or +inf, channel rank selection < chat < relay < dashboard, source name, byte offset)`; two closing events with different terminal states or answer text give the first plus a `double_close` flag, identical text collapses with no flag, and only an owner `corrected` event settles it. The fold enforces the authority table of requirements section 7.1: an `answered`, `withdrawn` or `corrected` event whose `channel` and `by` pair is not a released row is ignored for status and shown with the computed flag `invalid_close`. Annotations and unknown event names never change status. Computed flags: `missing_evidence`, `double_close`, `invalid_close`, `possible_duplicate`, `no_evidence_time`. Time to answer is `evidence_at` minus `asked_at` in seconds, or null with reason `asked_at_missing`, `evidence_at_missing` or `negative`; never from scan time. The fold is deterministic: the same files in any read order give byte-identical output. Add the fold tests to `tests/asks/test_decision_store.py`.

Covers: REQ-989003, REQ-989004, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_store.py -v` passes with check N fixtures: a selection answer at T1 in one source and a different chat answer at T2 in `Coordinator.jsonl` fold to the T1 answer plus `double_close`; any read order is byte-identical; equal times resolve by channel rank; the same text twice gives no flag; time to answer is null with the right reason for a missing or negative time.
- An `answered` event with a channel and writer pair that is not a released row (for example `dashboard`, `relay`, `worker_session`) leaves the ask open and shows `invalid_close`.
- A closing event with no `asked` line in any source is shown with `missing_evidence`; the resolved answer and its channel and location are returned as separate resolved history, never inside the outstanding list.

## Task 8: Prove that automated events never close an entry

Depends on: Task 7

Create `tests/asks/test_decision_authority.py` with the three layers of requirements section 14.2. Static layer: read the source of every ledger module that exists and assert that `answered`, `withdrawn` and `corrected` events are built only at an allowed site list and that neither site reads `asks.json` resolutions, `worker_done`, `decided` events or a Dispatch `tool_result`. The allowed site list is the selection path of `decision_ingest.py` and the `answer` command of `decision_commands.py` (the two call sites named in design section 3); those two modules do not exist yet, so the list starts empty (any construction site fails) and Task 10 and Task 20 each add their site to it. Property layer: generate transcripts with random sequences of assistant asks, tool results, records that start with or contain every member of the machine-marker constant, nudges, `[COORD-TYPED]` copies and coordinator messages, with no owner record, run the tick ingestion path (the module of Task 9 may not exist yet; use the fold plus `refuse_machine_record` until it does and extend the test in Task 10) and assert zero closing events, on worker and coordinator fixtures. Fold layer: append every annotation kind and events with an unknown name to an open entry and assert it stays open. Also add one test per row of the authority table of requirements section 7.1, including a forged human boolean and an agent login.

Covers: REQ-989004

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_authority.py -v` passes and fails when a closing event is built anywhere outside the two named code paths.
- Worker completion, a model recommendation, a nudge, a `decided` event, a missing scan and every `asks.json` resolution value leave an entry open in the fold (automated messages, worker completion and other automated events never count as an answer or consent).
- The relay and dashboard channel rows and worker-session free text produce no `answered` event in version 1.
- Package gate (package 2, Tasks 5 to 8): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

## Phase 3: Tick ingestion and delivery-store integration

## Task 9: Record each observed ask as an asked event before the relay

Depends on: Task 3, Task 6, Task 7

Create `src/superclaude/cli/asks/decision_ingest.py` with `record_scan(payload, now, *, sources) -> IngestSummary`. For each own-project ask of the scan (the payload shape `relay.own_project_asks` and `relay.own_project_keys` already select, `src/superclaude/cli/asks/relay.py:166` and `:138`), in payload order, append `asked` (envelope plus `code`, `worktree`, `session`, `run`, `dispatch`, `kind`, verbatim `question`, ordered `options`, `payload_hash` computed exactly as `store.payload_hash`, `asked_at` from the ask record never from scan time) to the source of the ask's worktree, resolved through the sweep row that carries the ask (the join field is UNVERIFIED: read the sweep payload shape in `src/superclaude/cli/sweep/` and `tests/sweep` before choosing it); when no registered worktree resolves, append to `Coordinator.jsonl` together with a `flagged unresolved_worktree` line. A repeated observation writes zero lines; a changed payload under one ask id writes one `flagged payload_conflict` and no second `asked`. The function never raises on a lock timeout; it returns it in the summary with the list of asks not written. Create `tests/asks/test_decision_cursor.py` for this module's tests (the file also holds the Task 11 tests).

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_cursor.py -v` passes with check A fixtures: a marker ask observed twice, one selection ask and one Dispatch ask give exactly three `asked` events, the Dispatch ask keeping its `tu:` identity.
- A restart (new process, same files) lists the same open ask ids; an ask that leaves a later scan or is coverage-excluded stays open in the fold (unresolved questions persist on disk and stay in the outstanding view).
- A lock timeout returns a summary naming the unwritten asks and raises nothing.

## Task 10: Add the selection-answer path and the worker-session flags

Depends on: Task 8, Task 9

In `src/superclaude/cli/asks/decision_ingest.py` add `selection_answer(tool_result_block, ask)` and the flag writers of requirements sections 7.4 and 7.6. A selection ask closes only by the `tool_result` for its own tool use id with no true `is_error` and a chosen label per question that is one of that question's listed options; the stored answer is the label text read by the code (one `answered` per question binding), with `channel: selection`, `match: tool_result`, `by: engine:asks`. An error, rejection, interrupt, unreadable or ambiguous result (two questions both offering `Yes` cannot be closed by an unbound `Yes`) writes `flagged selection_not_answered` holding the result text and leaves the ask open. For a marker or Dispatch ask followed by a human-looking record in a worker session write only `flagged unverified_source` with the verbatim words and the candidate list (candidates: open asks of that session after the previous human record and before the reply; a record ending in `?` or a nudge is never a candidate; matching never crosses sessions); a record refused by the machine-marker constant writes `flagged machine_record`. The shape of a successful `AskUserQuestion` result is UNVERIFIED: build the fixture as a labelled stand-in and keep the test marked until a live capture exists. Extend `tests/asks/test_decision_matching.py` and the property test of Task 8 to cover this path, and add the selection-path site to the static allowed list of Task 8.

Covers: REQ-989003, REQ-989004

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_matching.py tests/asks/test_decision_authority.py -v` passes with check M fixtures: an `is_error: true` result stays open and flagged; a result naming a listed label gives `answered` holding only that label; a successful result naming no listed label stays open and flagged.
- A worker-session reply never produces an `answered` event, even with one open ask and even when it names a bound code; it produces one `flagged unverified_source` per candidate with the verbatim words (check C).
- The property test of Task 8 now runs through `decision_ingest` and still finds zero closing events from automated input.

## Task 11: Add the forward transcript reader and its cursor

Depends on: Task 10

In `src/superclaude/cli/asks/decision_ingest.py` add `ForwardReader(cursor_path)` with `read(transcripts, *, budget_s) -> ForwardResult(asks, answers, flags, behind)` following requirements section 6.11. Read each registered transcript forward from a stored cursor `(path, inode, byte offset of the last complete LF)`, starting at byte 0, in capped reads (the same 4 MiB cap the sweep uses; the value is UNVERIFIED: read `src/superclaude/cli/sweep/probes.py` around the read cap before copying it), advancing through complete records only so a half-written last line waits; keep the question-to-tool-use mapping across reads so a result on a later read binds to its earlier question; append `asked` and, for a valid selection result, `answered` in the same lock hold; save the cursor only after those events are durable; a changed inode, a shrunk file or lost cursor state rereads from byte 0 (deterministic event ids add nothing); while unread backlog remains label the view `cursor_behind`. The cursor file lives under `engine_dir(root_key(root))` (`src/superclaude/cli/engine/state.py:139` and `:124`; the asks module folder name is UNVERIFIED) and is written with `write_atomic`. Extend `tests/asks/test_decision_cursor.py`.

Covers: REQ-989001, REQ-989002, REQ-989003

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_cursor.py -v` passes with check J fixtures: a selection ask and its valid result between two ticks give `asked` and `answered` with the record times; a marker ask plus a reply between ticks give `asked` plus a flagged candidate; an ask and its result split across two reads still bind; truncating and rewriting the file adds no duplicate line; a crash before the cursor save adds no duplicate; a read cut by the cap labels the view `cursor_behind`.
- The relay detector `detect_asks` in `src/superclaude/cli/sweep/asks.py` is not modified by this task (`git diff --stat` shows only `decision_ingest.py` and tests).
- Time use is bounded by the `budget_s` argument: with an exhausted budget the reader returns what it finished and `behind: True`.

## Task 12: Hook the ledger steps into the asks engine module

Depends on: Task 11

In `src/superclaude/cli/asks/module.py` change `AsksRelayModule.output` (lines 108 to 148): call `decision_ingest.record_scan` before `relay.send` (line 117), then the forward reader after it, under a time check against the module budget (`SPEC timeout_s=45.0`, line 225, inside the engine tick budget validated at `src/superclaude/cli/engine/registry.py:34`). A failed append never blocks the relay of that ask (design section 5.1, decision D-2): the run is `degraded` with new reason token `ledger_unwritten` and the append is retried on the next tick from the same payload. Add reason tokens next to `REASON_*` at lines 60 to 65 and state one order for the single `reason` slot of `ModuleOutput` (set at lines 128 to 146; M-3): the four relay reasons keep their order and win; then `ledger_unwritten`, `lock_timeout` (use for ledger locks), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `mirror_diverged`, `mirror_pending` (produced by Task 15) and the token of a stopped forward read; every ledger token present also goes in a `ledger_reasons` list in the module payload so none is hidden. Extend the existing `env` fixture of `tests/asks/test_module_relay.py` (its tests use `root=env.tmp`, which is not a git checkout, and assert the exact reason, lines 71 to 76 and 150 to 239) with a fake git answer for the `worktree list` template and a healthy temporary Coordinator source, so the old reason assertions stay as written (M-7), and add missing-checkout and simultaneous relay-and-ledger failure cases. Do not register a new module (`MODULES` at `src/superclaude/cli/engine/registry.py:13-17` is unchanged). Extend `tests/asks/test_module_relay.py`; run `tests/engine/test_registry_modules.py`, `test_allowlist_asks.py`, `test_allowlist_isolation.py` and `test_callsite_inventory.py`.

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks tests/engine -q` passes; a tick over a fixture scan writes one `asked` per ask before the relay of that ask is sent (check A) and a second tick over the same scan writes nothing new and sends nothing new.
- With the ledger forced to fail (lock held), the relay is still sent for the ask, the module output carries reason `ledger_unwritten`, and the next tick writes the missing `asked` line.
- The ledger work for 2,000 open entries finishes within 5 seconds in a test (NFR-006), and no new engine module, timer or wake is registered (check H).
- The old reason assertions of `tests/asks/test_module_relay.py` pass unchanged on the extended fixture; a run with a relay reason and a ledger token reports the relay reason in `reason` and the ledger token in `ledger_reasons`; with the relay healthy and the ledger forced to fail, `reason` is `ledger_unwritten`.

## Task 13: Rename a damaged asks.json instead of overwriting it

In `src/superclaude/cli/asks/store.py` keep `read_store` (lines 48 to 60) unchanged for readers, and before a write (`observe` at line 104 and the other writers of the store) rename an unreadable, non-object or wrong-version `asks.json` to `asks.json.invalid-<UTC time>` and mark rows created afterwards `duplicate_possible: true` until the next complete scan, reusing the existing field (`begin_relay` already sets it for an expired relay). `observe` has one production caller, `relay._scan` at `src/superclaude/cli/asks/relay.py:391`; many tests in `tests/asks/test_asks.py` call it directly. Never rebuild a delivery receipt from memory. Extend `tests/asks/test_asks.py`.

Covers: REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks/test_asks.py -v` passes with new tests: a corrupt file is renamed to `asks.json.invalid-<time>` and not overwritten; rows created after the rename carry `duplicate_possible: true`; a valid ledger is untouched; a successful relay receipt still suppresses a second send.
- No key is added to `asks.json` rows beyond the existing fields (the delivery index stays a delivery index).
- The existing tests `test_a_missing_ask_is_resolved_only_by_a_complete_scan` and `test_a_new_ask_is_open_and_pending_and_seen_twice_is_one_row` still pass.

## Task 14: Show the short code in the relay body

Depends on: Task 6, Task 9, Task 11

In `src/superclaude/cli/asks/relay.py` extend `format_body(row: dict)` (line 330) with an optional second argument `code=None` and, when a code is given, append `Code: <code>` to the second line (the `Kind: ... Handle: ... First seen: ...` line, line 334); line 1 `[ASK-RELAY] <ask id>` stays exactly as is. In `send` (line 424; `format_body` is called at line 478) read the code from the ledger `asked` event of that ask through a small lookup function of `decision_ingest.py` and pass it; when the ledger has no `asked` line for the ask (ledger unwritten), omit the code. The two existing test callers call `format_body` with one argument and must keep passing: `tests/engine/test_allowlist_asks.py:205` and `tests/engine/test_callsite_inventory.py:236`. Extend `tests/asks/test_asks.py` with a body test.

Covers: REQ-989003, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks tests/engine -q` passes; a relay body for an ask with a ledger `asked` event has the code on line 2 and the same line 1, question and options as before.
- A relay body for an ask with no ledger line is byte-identical to today's body.
- The code on the body equals the code stored in that ask's `asked` event (the owner can point at the question by its code).
- Package gate (package 3, Tasks 9 to 14): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

## Phase 4: Roll-up and retirement

## Task 15: Copy each grown source to its mirror every tick

Depends on: Task 3, Task 12

In `src/superclaude/cli/asks/decision_store.py` add `copy_mirror(source, coordinator)` and call it from `AsksRelayModule.output` after the forward reader (requirements section 6.7 steps 1, 2 and 5, section 6.4). Read the source up to its last LF under the source lock (these committed bytes are what a mirror must equal; an unterminated final fragment is neither copied nor compared, review M-1), release it, then take the destination folder's lock and replace the mirror (temporary file plus `os.replace`) only when the current mirror is a byte prefix of the source; no operation holds two locks. A mirror that is not a byte prefix is kept and reported with reason token `mirror_diverged`; when the source holds a newer `repaired` event the old mirror is renamed `<name>.diverged-<UTC time>.jsonl` and a fresh copy is written. A mirror is bound to its source by the hash of the source's first line; a reused worktree name with a different first line gets the mirror name `<worktree-name>.<first 8 hex of that hash>.jsonl`. Each mirror carries its source's size cap; the Coordinator folder total only warns at 75 percent of `MAX_FOLDER_BYTES` and never refuses a copy. When the Coordinator lookup of Task 3 fails, copy nothing and record the reason token. The copy takes the remaining module time as an argument (the asks module budget `timeout_s=45.0`, `module.py:225`) and starts a source only when at least a named reserve is left (a constant stated in the task, no less than 5 seconds, the NFR-006 figure; M-3); otherwise it skips that source this tick and records `mirror_pending`, and the next tick copies it. The check sits before each source and again before the `os.replace` of the temporary file. Extend `tests/asks/test_decision_rollup.py`.

Covers: REQ-989001, REQ-989003

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py -v` passes with check O fixtures: a grown source reaches its mirror within one tick; a non-prefix mirror is kept and reported `mirror_diverged`; after a `repaired` event the old mirror is renamed and a fresh copy written; a reused worktree name gets a hash-suffixed mirror; the folder total only warns.
- A crash between the temporary file and `os.replace` leaves the old mirror intact and the next tick completes the copy; resolved events (answers) remain in the mirror (the roll-up on the Coordinator branch keeps resolved history).
- `Coordinator.jsonl` is never copied over itself and is read as a registered source.
- A controlled clock that expires before a source copies nothing further and reports `mirror_pending`; one that expires while a source near `MAX_SOURCE_BYTES` is read leaves the old mirror intact and reports `mirror_pending`; the next tick completes the copy.

## Task 16: Add the operator repair function

Depends on: Task 3, Task 15

In `src/superclaude/cli/asks/decision_store.py` add `repair(source, *, original_copy_dir)` following requirements section 6.8: preserve the original as a private evidence copy, validate a replacement holding the valid prefix, atomically replace the source under the same lock, replay the original input with its unchanged `event_id`, then append a `repaired` event (written by `repair`) naming the evidence copy and the valid byte count. Never run it automatically. The command wrapper `asks repair` is created and registered in Task 17 together with `decision_commands.py` (M-2); flags beyond the source path and the evidence-copy directory are not fixed by the requirements (design section 13, decision D-1). Extend `tests/asks/test_decision_rollup.py`.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py -v` passes: a source with a damaged interior line is repaired to its valid prefix, the evidence copy keeps the original bytes, the `repaired` event is last, and the fold afterwards lists the same open ask ids as before the damage.
- A repair never runs on a source that is not damaged and never deletes the evidence copy.
- A mirror that is no longer a byte prefix after a repair is handled by the mirror rules of Task 15.

## Task 17: Add the retire copy, the retire refusal, source_retired and the first `asks` commands

Depends on: Task 3, Task 15, Task 16

Read `scripts/worktree_cleanup.py` fully (its internals were not read when this plan was made; anchors found since: `RefusedCommand` at line 134, `Runner.check_allowed` at line 427, `_apply_removal` at line 4843, called by the `prune --apply` path at line 4962 and by `retire` at line 5094; its docstring at line 32 says it runs under `uv run --no-project` and its imports at lines 37 to 56 are standard library only) and `src/superclaude/commands/worktrees.md` (line 15 names the script for retire, line 93 says `/sc:closeout` does not touch worktrees). The script cannot import the package, so the retire copy is a command (M-5). Create `src/superclaude/cli/asks/decision_commands.py` with two Click commands: `retire-copy <worktree> [--annotate]` (calls `retire_copy` from `decision_store.py`, which Task 15's `copy_mirror` supports: exit 0 when source and mirror are equal, 2 when they differ, 3 on failure; `--annotate` appends one `source_retired` annotation to `Coordinator.jsonl` for each still-open ask of that source, which the view later shows as one counted line, and only the owner's words close them) and `repair <source> <evidence-dir>` (a wrapper over `repair()` of Task 16, M-2; exit 0 repaired, 2 refused because the source is not damaged, 3 failure; review M-2). Register both on `asks_group` (`src/superclaude/cli/asks/commands.py:72`), edit both command-list pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760: the group becomes relay, retire-net, net-status, repair, retire-copy) and the `superclaude asks` table in `docs/user-guide/cli-groups.md` (lines 133 to 137), and add `tests/asks/test_asks.py` to the acceptance command (M-1). Later tasks add `outstanding`, `answer` and `decided` to this module and edit the same pins. In `scripts/worktree_cleanup.py` add one entry in `Runner.check_allowed` allowing exactly `uv run --project <the script's own checkout> --no-sync superclaude asks retire-copy <absolute worktree path> [--annotate]` (find the checkout from `Path(__file__)`, as `default_landed_paths` at line 121 finds its files, so an older installed `superclaude` is never used) and put one hook into `_apply_removal`, before `remove_worktree`: when `<worktree>/.dev/decisions/` holds a `.jsonl` file (checked with the standard library) the script runs `retire-copy`, and a nonzero exit returns `failed` and removes nothing; a worktree with no ledger source is unchanged and calls nothing; `--annotate` runs only after a confirmed removal. `retire --apply` and `prune --apply` both go through `_apply_removal`, so both get the copy and the refusal. That first call is a pre-check only: it refuses before the save and before the Orca terminals close (lines 4143 to 4188), but the save digests whatever the source holds later and the clear at step 4 (lines 4352 to 4368) deletes the source before step 5, so the final compare sits inside `remove_worktree` (review M-1; this departs from design section 14.1 M-5, "before `remove_worktree`", and the requirements win on behavior). `_apply_removal` passes `remove_worktree` an optional `before_removal(worktree path, save digests)` callable (its one production caller is at line 4862), and `remove_worktree` calls it right after `steps.append("checked again")` (line 4278), before the tracked edits are restored and before the clear. The callable first runs `retire-copy` again, so a line appended after the pre-check reaches the mirror; then, with that process finished (each open of a lock file takes its own `flock`, `src/superclaude/cli/engine/state.py:47-51`), it takes an exclusive `fcntl.flock` on each existing `<worktree>/.dev/decisions/decisions.lock`, the lock `append` takes, and refuses unless every `.dev/decisions/*.jsonl` file has a save digest that its current sha equals. A nonzero exit or a refusal returns `kept` before any deletion, as the other re-check refusals do (lines 4256 to 4262); `_apply_removal` releases the locks after `remove_worktree` returns. A writer that needs the lock waits ten seconds and gets `lock_timeout` without acknowledgement, so no line reaches the source between the lock check and the removal. Equality means committed bytes: the mirror equals every source byte through the source's last LF, and an unterminated final fragment is neither copied nor compared and stays in the verified save. Residual: only the lock covers the last moments before `git worktree remove`; a writer that takes no lock cannot be stopped by plan wording. Add `tests/worktree_cleanup/test_retire_copy.py`, extend `tests/asks/test_decision_rollup.py`, and keep the script's existing tests passing: `tests/worktree_cleanup/test_runner.py`, `tests/worktree_cleanup/test_automation_definition.py`, `tests/commands/test_worktrees_command.py` and `tests/core/test_how_we_work_worktree_policy.py`. For readers: design section 3 lists four new commands; this plan adds `retire-copy` as the fifth (design section 14.1), which makes eight `asks` command names in all.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py tests/asks/test_asks.py tests/worktree_cleanup tests/commands/test_worktrees_command.py tests/core/test_how_we_work_worktree_policy.py -v` passes: `retire --apply` and `prune --apply` both refuse while source and mirror differ and succeed when they are equal; `source_retired` is written once per still-open ask and only after the removal; a failed removal annotates nothing; retiring a worktree with no ledger source is unchanged.
- The final compare (review M-1), in `tests/worktree_cleanup/test_retire_copy.py`: `test_append_after_precheck_reaches_mirror` (a canned `uv` handler appends a line to the source after the first `retire-copy` call, and the second call carries it into the mirror; the recording runner answers 127 to a program with no canned reply, `tests/worktree_cleanup/conftest.py:78-88`); `test_writer_locked_out_until_removal` (the canned `xargs` reply for the clear step calls `append` on the source and gets `lock_timeout`, and the source's sha still equals the save digest; a second case changes the source before the lock check and gets `kept` with nothing deleted); `test_second_compare_exit_2_deletes_nothing` (exit 2 on the second call leaves the worktree, the source and the saved files untouched); `test_unterminated_fragment_retires` (a source that ends in a fragment retires with exit 0 and the fragment is in the save); and the failed-removal test asserts that a removal refused at step 5 after the clear leaves a registered worktree with no source and a mirror, reported as missing evidence (Task 3).
- A test launches the script by absolute path under `uv run --no-project` from an empty directory outside the checkout and shows that `retire-copy` runs from the script's own checkout and that a missing command or a nonzero exit refuses the removal.
- Three isolated `superclaude asks repair <source> <dir>` command tests (review M-2): exit 0 for a source with a damaged line (an unacknowledged reader problem) built as raw bytes ending in LF, which becomes the valid prefix plus the `repaired` event while the evidence copy holds the original bytes; exit 2 for a source that is not damaged, refused by `repair()` with the source and the evidence directory unchanged (the exit 2 comes from that refusal, not from a Click usage error); exit 3 for an unwritable evidence directory and, separately, for a lock held past its timeout, each without acknowledging success and with the source byte-identical. Both pins and the user guide table list relay, retire-net, net-status, repair and retire-copy.
- After retire the mirror is still read as complete history and its open asks stay open; `/sc:closeout` code and docs are not changed.
- Package gate (package 4, Tasks 15 to 17): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

## Phase 5: Read model, commands and the change-only view

## Task 18: Build the shared read model, fingerprint and last-shown state

Depends on: Task 7

Create `src/superclaude/cli/asks/decision_view.py` with `build_view(fold, now) -> dict` (`decisions-view/1`, the fields of requirements section 10.2: `schema`, `generated_at`, `scan_at`, `coverage`, `sources`, `problems`, `skipped_newer`, `complete`, `items` with the answer record and per-pipeline `decided` list), `fingerprint(view)` (SHA-256 over canonical JSON of the sorted list of `[ask_id, payload_hash, status, sorted set of flag kinds]` for every open entry; age, scan time, coverage labels, flag counts, candidate words, classification and Decide results are excluded), `LastShown` (read, write and rename-invalid of `state_base()/superclaude/decisions-view/<root_key(Coordinator root)>.json` with lock `decisions-view.lock`, written with `write_atomic` inside `private_umask`; content `{"v":1,"root":...,"fingerprint":...,"shown_at":...}`), and the renderers for the outstanding list (first line `scan: <last complete scan time> <coverage labels>`, one line per open entry oldest first, options numbered, flagged entry's candidate words on an indented line, `source_retired` asks as one counted line, no header, no table, no DONE / NEXT table) and for the sentinel lines. Create `tests/asks/test_decision_view.py`.

Covers: REQ-989001, REQ-989005

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_view.py -v` passes: the view keys, the fingerprint contents (a new ask changes it; a second candidate of an existing flag kind does not; answering removes an entry and changes it once; a damaged source never advances it), the sentinel lines, and the per-root last-shown state with the invalid-file rename (an unreadable or wrong-version state file is renamed `.invalid-<UTC time>` and treated as a first run, never as unchanged).
- `build_view` returns resolved history only when asked (the outstanding list never contains answered entries) and returns `decided` results only for closed entries or when requested.
- The read model carries everything the dashboard and the Decide table need from one function (one record per ask with source worktree, session, Dispatch, question, options verbatim, times, status, answer and its channel, and the time to answer).

## Task 19: Add the outstanding command and register the new subcommands

Depends on: Task 17, Task 18

Add the Click command `outstanding [--if-changed] [--json] [--all] [--with-decide]` to `src/superclaude/cli/asks/decision_commands.py` (created by Task 17) and register it on the existing `asks_group` (`src/superclaude/cli/asks/commands.py:72`; the existing commands `relay_command` line 95, `retire_net_command` line 139, `net_status_command` line 152 and the commands of Task 17 keep their exit codes). Exit codes (requirements section 8.1): `--if-changed` exits 0 only when it prints a changed nonempty list and then stores the fingerprint, prints exactly `outstanding: unchanged <first 8 hex>`, or prints exactly `outstanding: empty <first 8 hex>` for an empty list that became empty or is empty on the first run and stores it; every other outcome exits 3 with one line `outstanding: failed <reason token>` (`exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `state_write_failed`); exit 1 is never produced on purpose, and an uncaught exception or signal prints no sentinel. Without `--if-changed` the command prints the current list or `No outstanding decisions.`, never reads or writes the last-shown state, and exits 3 on damage after printing `ledger damaged: <n> unreadable lines in <path>` first. The two pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and the table in `docs/user-guide/cli-groups.md` (lines 133 to 137) get `outstanding` (the list is then relay, retire-net, net-status, repair, retire-copy, outstanding). Extend `tests/asks/test_decision_view.py` and `tests/engine/test_cli.py`.

Covers: REQ-989005

Acceptance criteria:
- `uv run pytest tests/asks tests/engine/test_cli.py -q` passes, including both updated command-list tests; check D runs: the empty-first, new, unchanged, answered-last and person-requested states print `outstanding: empty <8 hex>`, the list, `outstanding: unchanged <8 hex>`, `outstanding: empty <8 hex>` and the list; a fold patched to raise `RuntimeError`, a lock held past its timeout, a deleted `Coordinator.jsonl` and zero Coordinator checkouts each exit 3 with no sentinel.
- Automatic checks show only outstanding decisions on change or request: the changed list is printed once and the second identical run prints only the sentinel, with no table and no empty-decision notice outside the explicit request path.
- A process killed by a signal prints no sentinel (test with a subprocess).

## Task 20: Add the answer command for the owner's chat words

Depends on: Task 6, Task 7, Task 8, Task 10, Task 19

In `src/superclaude/cli/asks/decision_commands.py` add `answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw | --corrects <event_id>]` following requirements sections 7.1, 7.5, 7.8, 7.9 and 10.1. The command reads the owner's record from the transcript itself (the answer text is never an argument), refuses a record the machine-marker constant matches (exit 2 `machine_record`), requires a bound code equal to the argument (else exit 2 `pointer_mismatch`) or, when the record names no code, closes the named entry only if it is the only open entry in the whole fold (`match: named_by_cli`, else exit 2 `ambiguous`), checks the saved `payload_hash` (exit 2 `hash_mismatch` and a `flagged hash_mismatch` line), and appends `answered`, `withdrawn` or `corrected` with `by: coordinator:<name>`, `channel: chat`, `evidence_at`, `evidence` and the verbatim answer to the source of the checkout it runs in (`Coordinator.jsonl`). Before it reads the transcript it checks that the transcript is the coordinator's own (M-8): the command runs in the checkout `coordinator_checkout()` returns (Task 3; found by comparing `Path.cwd().resolve()` with that path, never by a new `git rev-parse --show-toplevel` literal, which `tests/engine/test_callsite_static.py` lines 101 to 111 would fail; review M-3), the transcript is a regular non-symlink `.jsonl` file, the record's `cwd` resolves to that checkout and the record's `sessionId` equals the transcript file name; otherwise it exits 2 `not_coordinator_transcript` and writes nothing (UNVERIFIED: the fields `cwd` and `sessionId` of a live transcript record; read one record under `~/.claude/projects/` before relying on them). The token is not in requirements section 8.1: list it in `docs/reference/decision-ledger.md` in a short section on the exit tokens of the commands, and in the command help; the requirements file is not edited. Damage rule (M-6): when ledger damage hides neither the `asked` line of the named entry nor the open set, the answer succeeds; when it hides either, the command exits 3 and appends nothing; the no-code fallback (the only open entry in the whole fold) refuses when damage could hide an open entry. Register `answer` on `asks_group` and add it to both command-list pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and to the table in `docs/user-guide/cli-groups.md` (lines 133 to 137). `--channel relay` exits 2 `relay_deferred` and `--channel dashboard` exits 2 `dashboard_not_released` while the flag constant is False; worker-session free text is never accepted here. Exit 0 applied or duplicate, 2 refused (tokens of requirements section 8.1 including `unmatched`, `context_request`, `event_conflict`, `oversized`), 3 failure. Extend `tests/asks/test_decision_authority.py` and `tests/asks/test_decision_matching.py`, and add the `answer` command's closing site to the static allowed list of Task 8.

Covers: REQ-989003, REQ-989004, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_authority.py tests/asks/test_decision_matching.py tests/asks/test_asks.py tests/engine/test_callsite_static.py -v` passes with checks B, G, K and L: one closure per answered ask with the exact answer bytes, evidence location and channel in separate resolved history, identical results after a restart; a withdrawal is recorded as `withdrawn` and never counted as an answer; a chat record naming no code while two entries are open exits 2 `ambiguous` and writes nothing.
- An owner answer typed in the coordinator's chat closes exactly the matched entry; the relay and dashboard channels exit 2 and write nothing; an answer typed in a worker session is not accepted by this command and is not a closing path (the closers and the matching of worker-session answers are fixed in version 1 as documented).
- The command writes only the one line and the ledger answer path never sends or edits anything else: no Orca call and no git stage, commit, push, stash or fetch; its only git calls are the three read-only shapes of Task 3's lookup, `git remote get-url origin`, `git -C <absolute checkout> remote get-url origin` and `git -C <absolute checkout> worktree list --porcelain` (review M-3). A test records argv by patching both the git runner given to `coordinator_checkout()` and `subprocess.run` as `relay.py` uses it (`origin_repo_name`, lines 214 to 221), and asserts that every recorded git argv has one of those shapes and that no Orca argv appears.
- A paired fixture holds identical valid answer text, bound code and question hash in a coordinator transcript (applied) and in a worker transcript (exit 2 `not_coordinator_transcript`, nothing written).
- An answer succeeds when unrelated lines of the ledger are damaged; it exits 3 and appends nothing when the `asked` line or the open set cannot be read; the no-code fallback refuses when damage could hide an open entry.

## Task 21: Add the decided command and the Decide consumer tests

Depends on: Task 15, Task 19, Task 20

In `src/superclaude/cli/asks/decision_commands.py` add `decided <ask id> --pipeline quick|standard|deep --config <name> --attempt <id> [--answer-file <path>] [--status succeeded|failed|cancelled|timed_out] [--tokens N] [--seconds S] [--result-ref <path>]` registered on `asks_group` with both command-list pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760: the final list is relay, retire-net, net-status, repair, retire-copy, outstanding, answer, decided) and the table in `docs/user-guide/cli-groups.md` (lines 133 to 137) updated, appending one idempotent `decided` annotation (event id `decided:<ask_id>:<pipeline>:<config>:<attempt>`; missing values are null, never zero; exit 0, 2 for `event_conflict` or `oversized`, 3). A `decided` event never closes an ask and never enters the fingerprint; results are hidden from `asks outstanding` while an ask is open unless `--with-decide` is given. Create `tests/asks/test_decision_consumers.py`: two Decide pipelines on one ask, a failure and a late result after the human answered, independent human time to answer, byte-identical mirrors, and Decide results hidden without `--with-decide`. The `decide-request/1`, `decide-card/1` and `decide-result/1` formats exist only in the issue 917 worktree, so make no compatibility claim beyond stable question identity, content hash and the versioned `decided` fields.

Covers: REQ-989004

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_consumers.py tests/asks/test_asks.py -v` passes: a Decide recommendation is recorded beside the human answer and never in its place, a late `decided` result never reopens or settles an entry, and the human's time to answer is computable from one record without the Decide data.
- A repeated `decided` call with the same attempt adds zero lines; one with a changed body is refused with `event_conflict`.
- `asks outstanding --json --all` returns the resolved history and the `decided` list for the scoring reader, and `asks outstanding` alone never shows them.
- Package gate (package 5, Tasks 18 to 21): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

## Phase 6: Output style, change watcher, documents and the held patch

## Task 22: Edit the output style and pin it in the existing test

Depends on: Task 19

Edit `src/superclaude/output-styles/pragmatic.md` exactly as requirements sections 9.1 to 9.3 state: replace the sentence at line 41 ("The only exception is the sweep chat-summary exception defined in the four sub-bullets below.") with the two-exception sentence of section 9.1, insert the fifth sub-bullet `Decision-view exception.` (exact text of section 9.2) after the `Scope.` sub-bullet at line 45 at the same two-space indentation, and rename the six qualifiers `Except for the sweep chat-summary exception above,` to `Except for the chat-presentation exceptions above,`. The sweep exception's eligibility sub-bullet at line 42 stays byte-identical. Update the pins in `tests/commands/test_sweep_command.py`: `_QUALIFIER` (line 38) becomes the new qualifier and the count assertion at line 623 stays 6; the four-sub-bullet helper becomes five (line 73 is only a docstring: the split comes from `_STYLE_LEADS` at lines 42 to 47, so add a fifth key `"decision": "  - Decision-view exception. "`, change the count assertions of `test_style_rule_is_one_bullet_with_four_sub_bullets` and its list of leads, and check the decision exception only in its own extracted part; N-5); the line-41 sentence check (around line 562) asserts the new sentence; add assertions that the fifth sub-bullet starts with `Decision-view exception.` and contains `superclaude asks outstanding --if-changed`, `outstanding: unchanged `, `outstanding: empty ` and `there is still no general exemption for coordinators`, that the sweep sentence `There is no general exemption for coordinators, for other skills or for file output.` is still present, and that line 42 is byte-identical to today's. Run `make sync-dev`, then `make verify-sync` (M-4).

Covers: REQ-989005

Acceptance criteria:
- `uv run pytest tests/commands/test_sweep_command.py -v` passes with the new pins, and fails if the fifth sub-bullet or one qualifier is reverted.
- The exception applies only to an automated check turn of a coordinator whose `--if-changed` check exited 0 with a lone sentinel line; a reply to the person's own message, a failed check and worker replies keep the DONE / NEXT table (automatic checks drop the repetitive table and the empty-decision notice only in that case).
- `make sync-dev` then `make verify-sync` pass; no `.claude/` file is staged.

## Task 23: Mute decision kinds in the change watcher wake output

Depends on: Task 19

Read `src/superclaude/cli/coord_watch/changes.py` (kinds at line 45, `new_decision` at lines 258 to 259 and 298 to 299, the first-seed bootstrap at lines 186 to 191, `BOOTSTRAP_LINES` at line 41), `src/superclaude/cli/coord_watch/pending.py` (kinds at line 50, retained-change logic at lines 248 to 268) and `observation.py` (`Row.decision` at line 81). Make the watcher stop emitting decision-kind changes (including `new_decision` and the decision bootstrap) so `superclaude asks outstanding --if-changed` is the only change-only decision display, while every non-decision kind (`new_row`, `result_changed`, `class_changed` and the rest) is unchanged (requirements section 8.7, FR-027). The exact list of decision kinds beyond `new_decision` is UNVERIFIED: derive it from the code. Extend `tests/coord_watch/test_changes.py` and check `tests/coord_watch/test_pending.py`.

Covers: REQ-989005

Acceptance criteria:
- `uv run pytest tests/coord_watch -q` passes; a seeded watcher fixture with a new decision row emits no decision-kind change in its wake output (check P) and the first-seed bootstrap no longer lists decisions.
- Non-decision changes (a new non-decision row, a changed result, a changed class) are still emitted exactly as before.
- No second change-only mechanism is introduced: the ledger view command is the only one (no new wake, timer or engine module).

## Task 24: Document the new state files

Depends on: Task 15, Task 19

Edit `docs/developer-guide/sweep-engine.md`: in the state-file table (around lines 72 to 78, tick lock row at line 76) add the decisions sources, mirrors and `decisions.lock`, the forward-reader cursor file under the engine folder, and the last-shown state file with `decisions-view.lock`, each with its single writer and lock, and say that the ledger runs inside the existing asks module and adds no engine module. Add a short section pointing to `docs/reference/decision-ledger.md` for the format. Run `make lint`, then `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- The table lists every new file with its single writer and its lock, and the section name `docs/reference/decision-ledger.md` resolves to the file of Task 4.
- `make lint` passes on the edited documents.
- The document states that the Coordinator folder holds byte mirrors, that `Coordinator.jsonl` is a registered source, and that nothing in the ledger code stages, commits or pushes.

## Task 25: Prepare the held worker-contract patch without applying it

Depends on: Task 19

Write `./artifacts/worker-contract-patch.md` in this package: the exact replacement text and the five edits of requirements section 8.6 for `src/superclaude/core/WORKER-CONTRACT.md` (replace the sentence "A pending ask is re-reported every 15 minutes." near line 157 with "A pending ask is shown again only when the outstanding list changes or the person asks."; add `superclaude asks outstanding --if-changed` to the moments that run `superclaude asks net-status` near line 165; add the `[COORD-TYPED]` rule for text typed into a worker terminal; add the narrow shared-writer exception; write the closing table and binding rules under S14), each with the file, the line found by reading the live file, the old text and the new text, plus the test text that would pin it. Re-read the contract lines before writing (the line numbers come from the requirements and are not verified here). Do not edit `src/superclaude/core/WORKER-CONTRACT.md`: these edits change an owner-set rule and wait for the owner's go (open item O-3). State at the top of the artifact that FR-028 stays open.

Covers: REQ-989005

Acceptance criteria:
- `./artifacts/worker-contract-patch.md` exists, lists the five edits with live line numbers and the old and new text of each, and says in its first lines that nothing was applied and that the owner's go is required.
- `git diff --stat -- src/superclaude/core/WORKER-CONTRACT.md` shows no change.
- The patch text keeps the automatic check shown only on change or request and names no empty-decision notice.
- Package gate (package 6, Tasks 22 to 25): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

## Phase 7: Dashboard and Decide consumers

## Task 26: Add the read-only dashboard adapter and its gated answer contract

Depends on: Task 18

Create `src/superclaude/cli/observe/decision_adapter.py` (the package already holds the observer: `src/superclaude/cli/observe/parse.py`, `commands.py`, `collector.py`, `questions.py` (the retention model of the coordinator-questions panel, which has no closure source: state in the adapter how its rows relate to `QuestionRecord`, so the adapter does not become a second question-row model) and `adapter.py` (the one read-only edge to the Orca CLI); read them first to match how rows are built and how the question payload cap of 400 characters is applied) mapping `decisions-view/1` items to dashboard rows with the fields of requirements section 10.3 (question, ordered options, source worktree, session and Dispatch, asked and discovered times, status, classification, matching warning, source freshness; detail: the verbatim answer, channel and location, answer time, per-pipeline recommendations and measurements) and defining the future `ledger-answer/1` shape (`project_id`, `worktree`, `ask_id`, `expected_payload_hash`, `response_id`, `answer`, optional `selected_options`) with result values `applied`, `ambiguous`, `stale`, `unauthorized`, `unavailable`, `oversized`. While `DASHBOARD_ANSWERS_RELEASED` is False the adapter accepts no answer: it returns a refusal and writes nothing. The adapter makes no Orca write and joins an Orca question to an ask only through an adapter-proven mapping to the detector ask id, never by question text. Create `tests/observe/test_decision_adapter.py`.

Covers: REQ-989003, REQ-989006

Acceptance criteria:
- `uv run pytest tests/observe/test_decision_adapter.py -v` passes: shared rows equal the view items, a source alias maps only through a proven mapping, missing measurements show as unavailable (not zero), no Orca call is made, and a gated answer fixture is refused and writes nothing while the flag is False.
- The dashboard answer path is specified as a contract and refused until released: an authenticated dashboard answer closes the matched entry only after the flag is flipped by the owner, which this plan does not do.
- `uv run pytest tests/observe -q` still passes (no change to the existing observer behavior).
- Package gate (package 7, Task 26): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
