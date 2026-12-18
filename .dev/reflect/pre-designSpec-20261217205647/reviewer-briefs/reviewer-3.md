# Reviewer 3 brief

## T1 card excerpt

#### Structural / tech debt

- 26 tasks in 7 phases; Depends-on lines point only to lower task numbers except the implicit D1 case.
- Three test files carry tests for several tasks (`test_decision_store.py`, `test_decision_cursor.py`, `test_decision_rollup.py`); this is explicit in each task.
- `make lint` runs `lint-architecture` first; Task 4 and Task 24 add documents under the markdown lint.
- Touches code (src/superclaude/cli), tests (tests/), docs (docs/) and the distributable output style under src/superclaude/output-styles, so three domains.

#### Recommendations

1. Fix D1 by moving the command registration into each owning task (Task 17 registers `repair`, Task 19 `outstanding`, Task 20 `answer`, Task 21 `decided`), and give each of those tasks the update of the pinned command-list test; edit plan lines 237 and 265.
2. Add a time-budget check and the `mirror_pending` token to Task 15 with one acceptance line (plan line 211).
3. Add one acceptance line to Task 20 for a damaged source hiding the ask (exit 3), and one line to Task 2 or the Constraints that tests never touch real owner approvals.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-17T20:41:19Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-989 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-989

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:12-23

````markdown
# Build the outstanding-decision ledger (issue 989)

Source: ./source.md
Goal: The owner's unresolved questions persist on disk in append-only JSONL files (one per worktree plus a Coordinator roll-up), the owner's verbatim answers and where they were given are recorded in separate resolved history, only the owner's own answer closes an entry, and a coordinator command prints only the outstanding decisions when the list changed, with one shared read model for the coordinator view, the dashboard and the Decide scoring table.

## Constraints

- Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate for the whole change is `make test`, `make lint` (it runs `lint-architecture` first) and `make verify-sync`, the commands `CLAUDE.md` names; a task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`; never edit or stage anything under `.claude/`. A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:114-125

````markdown
## Task 8: Prove that automated events never close an entry

Depends on: Task 7

Create `tests/asks/test_decision_authority.py` with the three layers of requirements section 14.2. Static layer: read the source of every ledger module that exists and assert that `answered`, `withdrawn` and `corrected` events are built only at an allowed site list and that neither site reads `asks.json` resolutions, `worker_done`, `decided` events or a Dispatch `tool_result`. The allowed site list is the selection path of `decision_ingest.py` and the `answer` command of `decision_commands.py` (the two call sites named in design section 3); those two modules do not exist yet, so the list starts empty (any construction site fails) and Task 10 and Task 20 each add their site to it. Property layer: generate transcripts with random sequences of assistant asks, tool results, records that start with or contain every member of the machine-marker constant, nudges, `[COORD-TYPED]` copies and coordinator messages, with no owner record, run the tick ingestion path (the module of Task 9 may not exist yet; use the fold plus `refuse_machine_record` until it does and extend the test in Task 10) and assert zero closing events, on worker and coordinator fixtures. Fold layer: append every annotation kind and events with an unknown name to an open entry and assert it stays open. Also add one test per row of the authority table of requirements section 7.1, including a forged human boolean and an agent login.

Covers: REQ-989004

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_authority.py -v` passes and fails when a closing event is built anywhere outside the two named code paths.
- Worker completion, a model recommendation, a nudge, a `decided` event, a missing scan and every `asks.json` resolution value leave an entry open in the fold (automated messages, worker completion and other automated events never count as an answer or consent).
- The relay and dashboard channel rows and worker-session free text produce no `answered` event in version 1.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:168-179

````markdown
## Task 12: Hook the ledger steps into the asks engine module

Depends on: Task 11

In `src/superclaude/cli/asks/module.py` change `AsksRelayModule.output` (lines 108 to 148): call `decision_ingest.record_scan` before `relay.send` (line 117), then the forward reader after it, under a time check against the module budget (`SPEC timeout_s=45.0`, line 225, inside the engine tick budget validated at `src/superclaude/cli/engine/registry.py:34`). A failed append never blocks the relay of that ask (design section 5.1, decision D-2): the run is `degraded` with new reason token `ledger_unwritten` and the append is retried on the next tick from the same payload. Add reason tokens next to `REASON_*` at lines 60 to 65: `ledger_unwritten`, `lock_timeout` use for ledger locks, and a token for a stopped forward read. Do not register a new module (`MODULES` at `src/superclaude/cli/engine/registry.py:13-17` is unchanged). Extend `tests/asks/test_module_relay.py`; run `tests/engine/test_registry_modules.py`, `test_allowlist_asks.py`, `test_allowlist_isolation.py` and `test_callsite_inventory.py`.

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks tests/engine -q` passes; a tick over a fixture scan writes one `asked` per ask before the relay of that ask is sent (check A) and a second tick over the same scan writes nothing new and sends nothing new.
- With the ledger forced to fail (lock held), the relay is still sent for the ask, the module output carries reason `ledger_unwritten`, and the next tick writes the missing `asked` line.
- The ledger work for 2,000 open entries finishes within 5 seconds in a test (NFR-006), and no new engine module, timer or wake is registered (check H).
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:248-259

````markdown
## Task 18: Build the shared read model, fingerprint and last-shown state

Depends on: Task 7

Create `src/superclaude/cli/asks/decision_view.py` with `build_view(fold, now) -> dict` (`decisions-view/1`, the fields of requirements section 10.2: `schema`, `generated_at`, `scan_at`, `coverage`, `sources`, `problems`, `skipped_newer`, `complete`, `items` with the answer record and per-pipeline `decided` list), `fingerprint(view)` (SHA-256 over canonical JSON of the sorted list of `[ask_id, payload_hash, status, sorted set of flag kinds]` for every open entry; age, scan time, coverage labels, flag counts, candidate words, classification and Decide results are excluded), `LastShown` (read, write and rename-invalid of `state_base()/superclaude/decisions-view/<root_key(Coordinator root)>.json` with lock `decisions-view.lock`, written with `write_atomic` inside `private_umask`; content `{"v":1,"root":...,"fingerprint":...,"shown_at":...}`), and the renderers for the outstanding list (first line `scan: <last complete scan time> <coverage labels>`, one line per open entry oldest first, options numbered, flagged entry's candidate words on an indented line, `source_retired` asks as one counted line, no header, no table, no DONE / NEXT table) and for the sentinel lines. Create `tests/asks/test_decision_view.py`.

Covers: REQ-989001, REQ-989005

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_view.py -v` passes: the view keys, the fingerprint contents (a new ask changes it; a second candidate of an existing flag kind does not; answering removes an entry and changes it once; a damaged source never advances it), the sentinel lines, and the per-root last-shown state with the invalid-file rename (an unreadable or wrong-version state file is renamed `.invalid-<UTC time>` and treated as a first run, never as unchanged).
- `build_view` returns resolved history only when asked (the outstanding list never contains answered entries) and returns `decided` results only for closed entries or when requested.
- The read model carries everything the dashboard and the Decide table need from one function (one record per ask with source worktree, session, Dispatch, question, options verbatim, times, status, answer and its channel, and the time to answer).
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:261-272

````markdown
## Task 19: Add the outstanding command and register the new subcommands

Depends on: Task 18

Create `src/superclaude/cli/asks/decision_commands.py` with the Click command `outstanding [--if-changed] [--json] [--all] [--with-decide]` and register it, plus the commands of Tasks 17, 20 and 21, on the existing `asks_group` (`src/superclaude/cli/asks/commands.py:72`; existing commands `relay_command` line 95, `retire_net_command` line 139, `net_status_command` line 152 keep their exit codes). Exit codes (requirements section 8.1): `--if-changed` exits 0 only when it prints a changed nonempty list and then stores the fingerprint, prints exactly `outstanding: unchanged <first 8 hex>`, or prints exactly `outstanding: empty <first 8 hex>` for an empty list that became empty or is empty on the first run and stores it; every other outcome exits 3 with one line `outstanding: failed <reason token>` (`exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `state_write_failed`); exit 1 is never produced on purpose, and an uncaught exception or signal prints no sentinel. Without `--if-changed` the command prints the current list or `No outstanding decisions.`, never reads or writes the last-shown state, and exits 3 on damage after printing `ledger damaged: <n> unreadable lines in <path>` first. The existing test `test_the_asks_group_has_the_relay_retire_and_status_commands_only` at `tests/asks/test_asks.py:747` pins the command list and must be updated to the new list. Extend `tests/asks/test_decision_view.py` and `tests/engine/test_cli.py`.

Covers: REQ-989005

Acceptance criteria:
- `uv run pytest tests/asks tests/engine/test_cli.py -q` passes, including the updated command-list test; check D runs: the empty-first, new, unchanged, answered-last and person-requested states print `outstanding: empty <8 hex>`, the list, `outstanding: unchanged <8 hex>`, `outstanding: empty <8 hex>` and the list; a fold patched to raise `RuntimeError`, a lock held past its timeout, a deleted `Coordinator.jsonl` and zero Coordinator checkouts each exit 3 with no sentinel.
- Automatic checks show only outstanding decisions on change or request: the changed list is printed once and the second identical run prints only the sentinel, with no table and no empty-decision notice outside the explicit request path.
- A process killed by a signal prints no sentinel (test with a subprocess).
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:270-282

````markdown
| WP | Content | Depends on | Tests (new or extended) | Proves |
|---|---|---|---|---|
| WP1 | `decision_record.py`; `decision_store.py` append, read, limits, torn tail, modes, symlink refusal; `docs/reference/decision-ledger.md` with the example records | none | `test_decision_store.py`, `test_decision_append.py`, `test_decision_limits.py`, `test_spec_examples.py` | FR-003, NFR-001 to NFR-005, NFR-007; checks E |
| WP2 | `decision_fold.py`; `decision_match.py`; promote the two lists in `sweep/asks.py` | WP1 | `test_decision_matching.py`, `test_decision_authority.py`; extend `tests/sweep/test_asks.py` | FR-005 to FR-009, FR-020 to FR-024; checks B, C, K, L, M, N; the property test of requirements 14.2 |
| WP3 | `decision_ingest.py` (`record_scan`, selection path, forward reader and cursor); hook in `asks/module.py`; `asks.json` quarantine in `store.py`; relay code line in `relay.py` | WP2 | `test_decision_cursor.py`; extend `tests/asks/test_asks.py`, `test_module_relay.py`, `tests/engine/test_allowlist_asks.py` | FR-001 to FR-004, FR-022, FR-029, NFR-006; checks A, J, H |
| WP4 | registered-source discovery and Coordinator lookup (git allowlist entry), mirror copy, retire copy and refusal in `worktree_cleanup.py`, repair, `source_retired` | WP1 | `test_decision_rollup.py` | FR-010, FR-018, FR-025, NFR-009; checks I, O |
| WP5 | `decision_view.py`; `decision_commands.py`; registration in `commands.py`; last-shown state | WP2 | `test_decision_view.py`; extend `tests/engine/test_cli.py` | FR-011 to FR-014, FR-019, FR-026; check D |
| WP6 | `pragmatic.md` edits and pins; `coord_watch` decision-kind mute; `sweep-engine.md` table; `make sync-dev`, `make verify-sync` | WP5 | extend `tests/commands/test_sweep_command.py`, `tests/coord_watch/test_changes.py` | FR-017, FR-027; check P |
| WP7 | `observe/decision_adapter.py`; Decide reader fixtures | WP5 | `tests/observe/test_decision_adapter.py`, `test_decision_consumers.py` | FR-014, FR-016; check G (gated refusal only) |
| HELD | `WORKER-CONTRACT.md` edits (FR-028); the live checks of requirements 14.4; the flags `DASHBOARD_ANSWERS_RELEASED` and `WORKER_SESSION_CLOSURE_RELEASED` stay False | the owner's go | none | not delivered by this work |

Order: WP1, WP2, then WP3, WP4 and WP5 in any order (each touches different files; WP3 and WP4 both touch `asks/module.py`, so they run one after the other), then WP6 and WP7. Work packages that touch `asks/module.py` or `asks/commands.py` must not run in parallel.

````

## Coverage slice

Parsed rows with their task ids (the shared-structure view).

Totals: parsed 6 of 6 matched; inferred valid 115 (raw 120, dropped 5), matched 77; coverage_pct 1.0, coverage_pct_union 0.686, S_dev_density 0.314, coverage_degraded parsed-sparse, tasks 26.

| Requirement | Source | Matched tasks | Method | Ratio | Citation |
|---|---|---|---|---|---|
| REQ-989001 | parsed | 1, 2, 3, 4, 9, 11, 12, 15, 16, 17, 18 | exact |  |  |
| REQ-989006 | parsed | 6, 7, 14, 20, 26 | exact |  |  |
| REQ-989002 | parsed | 1, 2, 9, 11, 12, 13 | exact |  |  |
| REQ-989003 | parsed | 6, 7, 10, 11, 14, 15, 20, 26 | exact |  |  |
| REQ-989004 | parsed | 6, 7, 8, 10, 20, 21 | exact |  |  |
| REQ-989005 | parsed | 18, 19, 22, 23, 25 | exact |  |  |
