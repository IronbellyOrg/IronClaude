---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261221-215442
version: "1"
priority: Medium
created_date: "2026-12-21"
---

# Sweep Engine stage 2: seed fix, quiet wakes, new sources, contract text and cutover record

Source: ./source.md
Goal: The change watcher (the `coord_watch` module of `superclaude engine tick`) seeds on the real host shape, wakes the coordinator only on real changes with bounded messages, also watches open pull requests and the coordinator inbox, `engine status` shows liveness per module and per project, the WC-16 and Liveness supervision wording matches the code, and the runbook records the cutover, with every new behaviour pinned by a test.

## Constraints

- Plan only for the executor's code work: no task installs or edits a cron line, sends a message to a Run, posts to GitHub or restarts a host. Those host steps (design section 5, steps L0 to L6) belong to the coordinator under the owner's typed go; the runbook rows written here record what the coordinator reports and mark it as reported.
- Edit repo-relative paths under `src/superclaude/`, `tests/` and `docs/` only. The contract lives in `src/superclaude/core/WORKER-CONTRACT.md`: edit that file, never an installed or `.claude/` copy.
- The owner's scope answers are settled (everything in the coordinator's 2026-12-21 comment is in scope, the watcher is on, the in-chat prompt is retired, the seeding block gets a fix and a test). Host facts reported by the coordinator are UNVERIFIED by this plan.
- Defaults the tasks use for the open design questions (design section 9): a new row in a terminal ask stays frozen because the ask relay delivers asks (Q-D1); the live engine line keeps no `--module` flag so the `asks` module keeps running, because it is the live ask safety net, not a retired module (Q-D2); the inbox source is the last source built (Q-D3); the coordinator's start-up health read is one read per session start, not a recurring prompt (Q-D5); the pull-request source compares membership only (Q-D6). A different answer from the coordinator changes only the task named in each default.
- Deferred, with no task here: the four owner additions of 2026-12-03 (a merged-pull-request check, a claim-without-worktree check, terminal-read timeouts, dropping the implement-finished watcher) wait until the coordinator says which of its follow-up items 5, 6 and 7 is which (Q-D4); Coder issue 725 (the boot-time cron line) is another worker's job; removing the ask relay from the module registry belongs to issue 1399.
- Departures from the design text in the source, made on purpose after the first review (the source's final section lists the findings): the pull-request source reads once with one limit constant of 300 and never pages (the design's "3 pages of 100" cannot be met, because `gh pr list` has no page flag); the repository name comes from the sweep's allowed config read, not from `git remote get-url origin`; a held row is stored in both the baseline and the snapshot. The owner-facing design file under `.dev/brainstorms/20261221-183837-sweep-engine-stage-2/` still says 3 pages and is not edited here.
- Reading of the plan gate, clause (a) of `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`: a task needs a real Start state bullet when it changes how a tick or a session is launched (Task 2, Task 13); a task that changes only what a running module reads or writes, or only printed output, uses the opt-out that says the launch path is unchanged (Tasks 3 to 8, 11 and 12; F8, because Tasks 3, 4 and 11 change what the cron-run tick reads or writes, and Task 11 adds a gh process inside the sweep module's own call path); Task 9 uses the opt-out that says it reads no runtime id at start, which is true because its discovery runs only the `orca repo list` read (`src/superclaude/cli/engine/discover.py` lines 118 to 134). The wake and fault-notice texts are output of a running module, not an automation's prompt.
- Every new test is shown to fail before the change it pins (or, for a test of behaviour that already exists, to fail under a temporary mutation), and both runs are recorded in `./artifacts/t<N>-red-green.md` of the task that adds the test.
- Test names in this plan are proposals; keep them unless a name clashes. Where a task changes an existing test, it names the test and what changes.

## Phase 1: Pin the real quiet path and make hand ticks match cron ticks

## Task 1: Add real-sweep quiet-tick and workspace one-wake tests

Covers: REQ-1347002

Add tests to `tests/engine/test_quiet_tick.py` and `tests/engine/test_workspace.py` that exercise the behaviour the existing stand-in tests do not reach. The file header of `tests/engine/test_quiet_tick.py` (lines 3 to 8) says the sweep there is a stand-in, so no engine test drives the real quiet branch of `src/superclaude/cli/sweep/module.py` (`quiet_step` at line 212, `QUIET_MAX_AGE_S = 1800` at line 153, quiet branch around lines 295 to 315). Read that file range, `src/superclaude/cli/engine/worker.py` (`run_tick`, line 529) and `src/superclaude/cli/engine/state.py` (success sets `last_complete_scan_at`, lines 253 to 268) before writing the tests.

Tests to add:
- `test_a_quiet_tick_ends_success_and_moves_the_complete_scan_stamp` in `tests/engine/test_quiet_tick.py`: through `run_tick` with the real sweep module, an unchanged fingerprint and a fresh report give a tick that publishes no new report pair, ends `success` and moves `last_complete_scan_at`. Add cases for a publication age just under and exactly at 1800 s, an absent report, incomplete coverage (ends degraded, stamp unchanged) and a failed `latest.json` write.
- `test_a_workspace_tick_wakes_only_the_project_with_a_coordinator_run` in `tests/engine/test_workspace.py`: a `--workspace` tick over two projects (`run_workspace`, `src/superclaude/cli/engine/workspace.py` line 242) sends at most one wake per tick, only to the project whose origin matches a `COORD-<RepoName>` Run; the other project ends `run_mismatch` and sends nothing. Use the lab that records calls; start no real `orca orchestration send`.

Change source code only if a test exposes a defect, and then only in the file the defect is in. This task changes no fixture of an existing test.

Acceptance criteria:
- The two new tests exist at the paths above and pass under `uv run pytest tests/engine/test_quiet_tick.py tests/engine/test_workspace.py -q`.
- `./artifacts/t1-red-green.md` records, for each new test, the temporary change that made it fail (for example forcing a quiet tick to publish a pair, or making the workspace tick send to both projects) and that the test passed again after reverting it.
- `test_every_process_the_ticks_start_is_the_allowed_send_and_none_is_a_model` (`tests/engine/test_quiet_tick.py` line 342) and `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy` (lines 317 to 339) still pass: a quiet tick starts no model process and spends no model tokens.
- `uv run pytest tests/engine -q` passes.

## Task 2: Drop the Orca terminal identity in every engine tick

Covers: REQ-1347002

`_worker_env` in `src/superclaude/cli/engine/worker.py` (lines 384 to 428) copies the environment for the worker and does not remove `ORCA_AGENT_SESSION_ID` and `ORCA_TERMINAL_HANDLE`. The workspace path removes them in `_launch_env` (`src/superclaude/cli/engine/workspace.py` lines 123 to 143, tuple `ORCA_IDENTITY` at line 57). A hand tick started inside an Orca terminal therefore scans the Runs of that terminal, while a cron tick (which has no identity) scans the project's Runs, so a hand-seeded baseline can differ from what cron later sees.

Change: define `ORCA_IDENTITY` in `src/superclaude/cli/engine/worker.py` and pop both names inside `_worker_env` (never change the mapping that is passed in). In `src/superclaude/cli/engine/workspace.py` import the tuple from the worker module instead of defining it at line 57, and keep the drop in `_launch_env` (it stays harmless and idempotent).

Add `test_root_tick_drops_orca_identity` to `tests/engine/test_worker.py`: with both names set in the environment, the environment `run_tick` (`worker.py` line 529) gives the worker holds neither.

Acceptance criteria:
- `test_root_tick_drops_orca_identity` fails before the change and passes after it, and `./artifacts/t2-red-green.md` records both runs.
- The dependents of `_worker_env` keep working: `run_tick` (`src/superclaude/cli/engine/worker.py` line 529) and `_launch_env` (`src/superclaude/cli/engine/workspace.py` line 123); the existing `_worker_env` tests in `tests/engine/test_worker.py` (for example `test_worker_env_does_not_change_the_mapping_it_is_given`) and `test_a_workers_python_path_and_orca_identity_do_not_leak_from_other_checkouts` in `tests/engine/test_workspace.py` (line 407) still pass.
- `uv run pytest tests/engine/test_worker.py tests/engine/test_workspace.py -q` passes.
- Start state: hand tick started inside an Orca terminal, fresh, both identity variables set; id: none read, the tick drops both before it starts any child; expected: the environment `run_tick` gives the worker holds neither variable; evidence: ./artifacts/t2-start-state.md (line 1 `result: works`, then the test name, the exact `uv run pytest` command, its exit code and the passing line)

## Phase 2: Let the watcher seed on the real host shape

## Task 3: Waive settled rows that this scan proves ended, and prove it with a host-shaped seed test

Depends on: Task 1

Covers: REQ-1347002

Fix the seeding block with a named predicate, in one place. Today `_unread_rows` (`src/superclaude/cli/coord_watch/observation.py` lines 203 to 262) waives the exit note of a `settled` row (lines 248 to 249) and the contract note only when every unscanned `contract <dispatch>` source reads exactly `WORKTREE_GONE_REASON` (lines 237 to 241 and 250 to 251, issue 1443); every other reason keeps the row unread, `observe` (line 265) then reports an incomplete observation, and `_seed` (`src/superclaude/cli/coord_watch/changes.py` lines 173 to 194) seeds nothing. On 2026-12-15 this left 14 old finished workers (9 "contract not readable", 5 "exited; fenced evidence not readable", `docs/developer-guide/sweep-engine-runbook.md` row at line 26) blocking every tick.

First read `observe` (`observation.py` lines 265 to 345) and one existing test payload to find which payload field proves a worker ended (the `orca worker-list` source scanned without a gap and not listing the dispatch as live); write the finding to `./artifacts/t3-ended-proof.md`. If the payload lacks that proof, add one source note in `src/superclaude/cli/sweep/` (its own small change, tested in `tests/sweep/`), never a new read in the watcher.

Change in `src/superclaude/cli/coord_watch/observation.py`:
- `_unread_rows` gains `ended: frozenset[str]`, built by `observe` next to `read_contracts` (lines 196 to 200): dispatch ids of `settled` rows that this payload proves ended. For a dispatch in `ended`, the contract-unreadable note and any contract-source reason are waived, except the reasons that keep blocking: `outside root`, `kept copy refused: ...`, a worker-show cut by `CUT_SHOW_REASONS` (line 62), and a transcript gap for transcript rows (lines 224 and 258). Worker-list and ask-transcript gaps still make the observation incomplete.
- `Row` (lines 78 to 112) gains `waived: bool = False`, not part of `fields()` and not in `FINGERPRINT_FIELDS` (lines 65 to 72). Do not reuse `cleaned`: a cleaned row ignores class, rule and result (`CLEANUP_FIELDS`, lines 73 to 75), which would hide a real change if the contract becomes readable later. A waived row is stored with its result unknown and compares normally.

Tests: add `test_host_shape_seeds_through_run_tick` to `tests/engine/test_quiet_tick.py` (14 old finished workers with the notes above, fresh state folder, the tick ends `coord_watch` `success` and writes `watch.json`); `test_retired_exemption_preserves_blockers` (an `outside root` reason, a cut show and an unscanned transcript source each still give `not_seeded`); and a waived-row-compares-normally case in `tests/coord_watch/test_observation.py`. Add a test-side dry-seed helper in `tests/coord_watch/` that feeds a copy of a cron-origin `latest.json` through `observe` and `detect` in a temporary folder and never touches live state.

The stand-in sweep behind `run_tick` (`tests/engine/fake_modules.py` lines 287 to 323) writes `rule: "running"` and `notes: []` on every row and can only mark the worker list unscanned, so it cannot produce the 14 settled rows with their notes and the contract-source gaps. This task therefore also edits `tests/engine/fake_modules.py` (F6): the script file may set a per-row `rule`, `notes` and `lifecycle` (written to `detail.dimensions.lifecycle`, line 318, so a row can be `settled`) and a list of `sources` entries, each with an optional `unscanned` reason (an entry without one is a clean source, such as a worker list read without a gap), passed through to the payload (a `sources` list is added to the worker-list entry that the existing `incomplete` flag writes, never replacing it), and a script that sets none of them gives the byte-identical payload of today, so every existing fixture is unchanged.

Acceptance criteria:
- The three new tests fail before the change and pass after it, and `./artifacts/t3-red-green.md` records both runs; the dry-seed helper runs on a fixture shaped like the 2026-12-15 payload and ends seeded.
- The one production dependent of `_unread_rows`, `observe` (`observation.py` line 265), still returns an incomplete observation for each blocking reason above; the issue 1443 tests (`tests/coord_watch/test_module.py` lines 412 to 437) and the existing first-seed tests in `tests/coord_watch/test_changes.py` pass unchanged.
- `uv run pytest tests/coord_watch -q` and `uv run pytest tests/engine/test_quiet_tick.py -q` pass, with `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy` still passing.
- `./artifacts/t3-ended-proof.md` names the payload field used as proof and the file and line where `observe` reads it.
- Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/observation.py:203

## Task 4: Add a per-source seed marker so a failing source never blocks the first seed

Depends on: Task 3

Covers: REQ-1347002

A source that is added after the first seed, or that fails to read, must not block seeding and must never read as "the item disappeared". In `src/superclaude/cli/coord_watch/changes.py`, `DetectorState` (line 62) gains `sources: dict[str, str]` (source name to the observed-at of its first complete read). A source whose first complete read comes after the seed joins the baseline silently; a failed or partial read never sets the marker and never produces `row_gone`; `row_gone` for a row of a source needs that source scanned complete in the same observation. Row-to-source mapping (F1), because a `Row` and a baseline record carry no source field: an id with the prefix `pr:` belongs to source `pr`, `inbox:` to source `inbox`, every other row to source `workers`, whose completeness is `obs.complete` (never read from payload source names, which the stand-in does not list). In `src/superclaude/cli/coord_watch/observation.py`, `Observation` (line 116) gains the set of those three keys scanned complete, filled by `observe`.

Stored shape. First read `src/superclaude/cli/coord_watch/state.py` (`_TYPES` at lines 90 to 104, `_from_json` at lines 153 to 174, `with_detector` and `to_json` at lines 60 to 72). `_from_json` rejects a file that lacks any key of `_TYPES`, so `sources` is added with a default of an empty mapping and an existing `watch.json` without it must load as valid. Without that default the live, hand-seeded file would be treated as unusable and the watcher would fall into recovery.

Every carrier of the marker (F11). Adding `sources` is not a one-field change: it must also be carried by `Detection` (`changes.py` lines 74 to 86) and by each place that builds one (the two returns of `_seed` at lines 183 and 207, `_health_only` at line 159 and the return at the end of `detect` at line 358), by `Detection.state()` (lines 92 to 101, which builds `DetectorState` by position), by `WatchState.detector()` and `WatchState.with_detector()` (`state.py` lines 50 to 69), by `WatchState` itself (so `to_json`, which writes `self.__dict__`, saves it) and by `_from_json` (lines 153 to 174, which builds from `_TYPES` only, so `sources` gets its own branch with a default and its own type check, not an entry in `_TYPES`). `_health_only` must copy `sources` through unchanged: if it left the field out, one unreadable tick would erase every marker and the next tick would treat each source as a late join, the bug Task 4 exists to prevent. A stored `sources` that is absent is the default empty mapping and the file is valid; a stored `sources` that is not a mapping of text to text makes the file invalid, with the same outcome as a wrong-typed `baseline` (the file is left untouched and the tick ends `state_invalid`); a file saved with `sources: {}` is a current file, not an old one.

First tick after the upgrade. With an empty `sources` mapping every existing source would count as "first complete read after the seed", which would silence a genuinely new worker row that appears in that first tick. The `workers` marker is therefore set in `_seed` and for every old file when it loads in `state.py`, whatever the stored baseline holds (F1; it may be empty or hold only workers, so a missing stored row is never proof that a source is new); `detect` reads a seeded state with no `workers` marker as set, so a bare `DetectorState(seeded=True)` in the tests still announces a new row at once. The `pr` and `inbox` markers are never set for an old file, so only those sources join silently on their first complete read. A source scanned complete at the very first seed gets its marker at the seed, `pr` and `inbox` included, so only a source that first reads complete after the seed joins silently (R1:G2). A test covers a new worker row appearing in the first tick after loading an old file: it is announced.

Acceptance criteria:
- New tests in `tests/coord_watch/test_changes.py`: `test_late_source_seeds_silently`, `test_source_failure_does_not_block_seed`, a partial-read-never-row_gone case, `test_new_row_in_first_tick_after_upgrade_is_announced`, and (F1) the same announcement from an empty old baseline and from an old baseline that holds only workers; a state round trip with and without `sources`, and loading an old `watch.json` that lacks the key, in `tests/coord_watch/test_state.py`; also in `test_state.py` (F11), a wrong-typed `sources` is invalid and leaves the file untouched, and a file with `sources: {}` loads as current; in `tests/coord_watch/test_changes.py` (F11), `_health_only` keeps every marker, so a tick that reads nothing usable followed by a tick that reads a complete source does not turn that source into a late join.
- `./artifacts/t4-red-green.md` records the failing and the passing run of each new test.
- Dependents keep working: `detect` is called by `tick` (`src/superclaude/cli/coord_watch/pending.py` line 436) and by many tests in `tests/coord_watch/test_changes.py` (count them with a search before editing; no count is assumed here); `Detection.state()` feeds `src/superclaude/cli/coord_watch/state.py`. `uv run pytest tests/coord_watch -q` passes with no existing test edited except to add the new default.
- The first seed is still silent (`_seed`, `changes.py` line 173 onwards) and the decision mute (`changes.py` lines 19 to 23) is unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/changes.py:62

## Phase 3: Wake only on real changes, with bounded messages

## Task 5: Hold new could-not-determine rows for 600 seconds before waking

Depends on: Task 4

Covers: REQ-1347002

The coordinator reports that each newly started worker transcript wakes it as a `new_row` classed "could not determine". Add a grace hold in `src/superclaude/cli/coord_watch/changes.py`. In `detect`, a row with no baseline record (`prev is None`, lines 286 to 295) is announced at once today, except a row in a terminal ask (stored frozen, lines 287 to 291; keep that freeze, because the ask relay already delivers asks). That branch serves every row kind, so the class rule below applies to worker rows only: a row whose id starts with `pr:` or `inbox:` (added by Tasks 11 and 12) is exempt, is announced as its own kind (`pr_new`, `inbox_new`) when first seen after its source has joined the baseline, and never goes through the hold. This task adds `pr_new`, `pr_gone` and `inbox_new` to `KIND_ORDER` (`changes.py` lines 48 to 57) as urgent kinds (F5), because `_sorted` (line 128) raises on a kind missing from the tuple; Tasks 11 and 12 use these kinds and do not add them again. Add constants `GRACE_S = 600` and `WAKE_NOW_CLASSES = ("waiting on a person", "finished", "stalled (proved)")` (class names are `CLASSES` in `src/superclaude/cli/sweep/models.py` lines 117 to 126), then for worker rows:
- first seen in `WAKE_NOW_CLASSES`: announce `new_row` now, as today;
- first seen as "could not determine": write a baseline record with `held_at = obs.observed_at` and announce nothing;
- first seen in any other class ("working", "idle", "fenced", "person session (active)"): join the baseline silently, no hold and no wake.

Add a branch for a baseline record that carries `held_at`, placed after the terminal-ask guard (`if row.terminal_ask: continue`, line 301) and not beside the `entered_in_ask` branch (lines 296 to 300) (F12): a held row whose class becomes "waiting on a person" through a terminal ask stays frozen, announces nothing and keeps its record unchanged, because the ask relay already delivers asks (Q-D1); when it leaves the ask the rules below apply with the original `held_at`. The branch then reads: now in `WAKE_NOW_CLASSES` announces `new_row` and clears the hold; still "could not determine" with `at - epoch(held_at) >= GRACE_S` announces `new_row` once (a stuck row, so a real change is never lost) and clears the hold; moved to another class promotes silently; absent from the observation drops the record silently with no `row_gone`. `held_at` is bookkeeping: keep it out of `FINGERPRINT_FIELDS` (`observation.py` lines 65 to 72), compare time only through `obs.observed_at` (the detector reads no clock, `changes.py` lines 3 to 7), and persist it with the baseline so a restart keeps it.

Where the record lives. Write the held record into both `baseline` and `snapshot`, as the frozen ask row is (`changes.py` line 291). `_accept` (`src/superclaude/cli/coord_watch/pending.py` lines 163 to 175) replaces the baseline with the slot snapshot, and `detect` starts its snapshot as a copy of the stored baseline (`changes.py` lines 246 to 247), so a record written to the baseline only is lost when it is first written in the same tick as an accepted wake or while a send slot retries (`pending.py` lines 349 to 358); the row is then held again with a new start time and its 600 s promise slips by one hold period. The same rule applies to a row that joins silently when a late source first reads complete (Task 4); such a record carries `joined_at = obs.observed_at`, kept out of `FINGERPRINT_FIELDS` like `held_at` (F2).

The two-map write does not cover an older pending slot (F2). `deliver` (`pending.py` line 329) resends that slot first, and when the resend is accepted `_accept` sets the baseline to the old slot's snapshot, which lacks this tick's records. So Task 5 also edits `_accept` and `deliver` in `src/superclaude/cli/coord_watch/pending.py`: on an accepted resend, carry over from the live baseline into the new baseline only the records that carry `held_at` or `joined_at` and are missing from the slot's snapshot; never every missing key, and never a row removed by a delivered gone kind (`row_gone` or `pr_gone`; R1:G1). Wherever `pending.py` checks the `row_gone` literal (`OBLIGATION_KINDS`, the removal in `_combined_snapshot`) it checks `pr_gone` too; `OBLIGATION_KINDS` (lines 48 to 55) also gains `pr_new` and `inbox_new`, as it holds `new_row` and `row_gone`, so a pull request or inbox message announced in a slot that is later rebuilt is not dropped (H1), with one retry-rebuild case for `pr_new` in `tests/coord_watch/test_pending.py`; and `test_accepted_resend_does_not_resurrect_a_delivered_row_gone` gets one `pr_gone` case (R1:G1). Without this the consequence is a slipped timer or a re-hold, not a silent loss.

Existing tests that this task changes. Search all of `tests/coord_watch` and `tests/engine` (F4), including `tests/coord_watch/test_pending.py` (its `row()` defaults to class "working"), `tests/coord_watch/test_send.py`, `tests/coord_watch/test_module.py` (its `ASKING` adds a "waiting" row) and `tests/engine/test_cli.py` (its `ASKING` and `refused` fixtures), for every fixture row of class "working", "waiting" or "idle" that expects a wake, and list each one in `./artifacts/t5-fixture-moves.md` before editing. Known ones: `NEW_ROW` and `ASKING` (`tests/engine/test_quiet_tick.py` lines 37 to 39), the single-wake tests at lines 199 to 241, the decision-silence test that adds row `d3` (lines 300 to 314), the process-allowlist test (lines 342 to 353), and `row()` with its default class (`tests/coord_watch/test_changes.py` line 38) with the immediate-`new_row` tests at lines 84 to 124 and `test_changes_are_sorted_by_kind_order_then_row_id` (line 336, F4). The stand-in passes class strings through verbatim (`tests/engine/fake_modules.py` lines 310 to 321), so move each such fixture to an exact wake-now name from `CLASSES`; the constants test at `tests/coord_watch/test_changes.py` line 651 pins four names and is left alone. Keep every decision-silence assertion, and keep the assertions that one send happens and no model process starts.

Tests in `tests/coord_watch/test_changes.py`: `test_startup_actionable_transitions` (one case per wake-now class), `test_unknown_599_600_and_restart` (no wake at 599 s, one wake at 600 s, same result across a state save and load), `test_working_then_idle_silent` (a new working worker stays silent), `test_held_row_entering_terminal_ask_stays_frozen` (F12: a row held as "could not determine" that then enters a terminal ask announces nothing, and after it leaves the ask the original `held_at` still applies), `test_grace_vanish_and_quiet_seed`, `test_held_record_survives_an_accepted_wake` (a row held at t=0 and another row's wake accepted at t=300 still announces at t=600), `test_hold_written_in_the_same_tick_as_an_accepted_wake` and `test_hold_written_while_a_send_slot_retries` (the record is kept while the resend fails), `test_accepted_resend_keeps_held_and_late_join_records` (F2, through `deliver`: an older pending wake, a new held row and a new late-join row, the resend accepted, the state saved and reloaded; the original timer and the silent admission survive), `test_accepted_resend_does_not_resurrect_a_delivered_row_gone` (F2), and `test_pr_and_inbox_rows_skip_the_class_rule` (a `pr:` row with the default fixture class is not held and not silenced once its source has joined).

Acceptance criteria:
- The new tests fail before the change and pass after it, and `./artifacts/t5-red-green.md` records both runs.
- Every existing test whose fixture or expectation changes is listed in `./artifacts/t5-fixture-moves.md` with the old and the new class; the first-seed tests (`tests/coord_watch/test_changes.py` lines 466 to 523), the `unread_ticks` and `stuck_partial` tests (line 275 onwards) and the decision-silence assertions (`tests/engine/test_quiet_tick.py` lines 292 and 300) pass after the fixture moves, still asserting one send and no model process.
- `uv run pytest tests/coord_watch tests/engine -q` passes, so the moved `tests/engine/test_cli.py` fixtures are checked in this task (F4).
- Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/changes.py:225

## Task 6: Bound the wake payload, put urgent changes first and keep the full event

Depends on: Task 5

Covers: REQ-1347002

`build_event` (`src/superclaude/cli/coord_watch/pending.py` lines 108 to 160) puts every change into `payload["changes"]` (line 140) and `_wire` (lines 202 to 210) sends the stored payload whole, so one large burst can exceed the argument limit and fail on every retry; the body shows at most `BOOTSTRAP_LINES = 20` lines (lines 122 to 131) in `KIND_ORDER` order (`changes.py` lines 48 to 57), where `new_row` sorts before `class_changed`, so a real class change falls off the visible body. Read `_lines` (line 81) first, and read `_slot_ok` in `src/superclaude/cli/coord_watch/state.py` to find out whether it accepts the new payload keys `full_event` and `omitted` in a stored pending slot; make it accept them if not.

Change in `src/superclaude/cli/coord_watch/pending.py`: order changes urgent first (every kind except `new_row` and `bootstrap`, in `KIND_ORDER` order) then `new_row`; cap the wire copy at `MAX_WIRE_CHANGES = 50` and `MAX_WIRE_BYTES = 32768` (JSON length of subject, body and payload), dropping from the tail and adding `omitted: {kind: count}` to the payload and `and N more` to the body (existing line, lines 130 to 131); save the full event to `<state folder>/events/<event_id>.json` BEFORE the send with the atomic writer `write_atomic` from `src/superclaude/cli/engine/state.py` (the one the other watcher state uses), keep it after acceptance, put its relative path in the payload as `full_event`, keep the newest 20 files and prune on write; apply the same caps to a superseding event (lines 144 to 146) and to every retry. The event id still hashes all changes (line 121), the send argv shape does not change.

The `events/` folder sits in the watcher state folder, which some tests compare file by file (`tests/engine/test_quiet_tick.py` lines 244 to 253); keep the new folder out of those helpers, or test that it is allowed there.

Acceptance criteria:
- New tests in `tests/coord_watch/test_pending.py`: `test_wire_byte_bounds_and_priority` (thousands of rows give a payload under 32 KiB, urgent kinds first), `test_overflow_remains_readable_after_acceptance` (the saved file holds every change), one case with a single oversized change, and a case that a retry carries the same caps; `./artifacts/t6-red-green.md` records the failing and the passing run of each.
- Dependents keep working: `deliver` (`pending.py` line 329), `_without_muted` (line 295) and the test helper `_plant` (`tests/coord_watch/test_pending.py` line 1182); the send-template test in `tests/coord_watch/test_send.py` and the pinned argv in `src/superclaude/cli/coord_watch/policy.py` (lines 31 to 57) are unchanged.
- The kind ordering is applied by `_sorted` in `src/superclaude/cli/coord_watch/changes.py` (line 128, used with `KIND_ORDER`); the urgent-first order for the wire copy is added in `pending.py` or beside `_sorted` without changing the stored order, and the ordering tests in `tests/coord_watch/test_changes.py` pass after the Task 5 fixture move (F4).
- `uv run pytest tests/coord_watch tests/engine -q` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/pending.py:108

## Task 7: Send one fault notice after three not_seeded ticks

Depends on: Task 6

Covers: REQ-1347002

While the state file is missing and a read scan is incomplete, `tick` (`src/superclaude/cli/coord_watch/pending.py` lines 436 to 485; the `not_seeded` return is at lines 467 to 472) writes nothing, so nothing counts the failures and nothing tells the coordinator. Add `<state folder>/fault.json` (the watcher's state folder, never `watch.json`, which stays absent), written with `write_atomic` under the tick lock: `{version, episode, count, notice: {event_id, subject, body, accepted, tries}}`. On each `not_seeded` tick with a known coordinator Run, increase `count`; at three, create one notice per episode (identity derived from the episode and count), send it through the existing single template via `_wire` (lines 202 to 210) and retry it unchanged until it is accepted, across restarts. The notice body is one line: `[SWEEP-CHANGE] <id> watcher not seeded after 3 ticks: <unread count>, <up to 5 gap names>`; its kind is `watch_fault`, added to `KIND_ORDER` as an urgent kind. The first seeded tick closes the episode. A tick with no coordinator Run (`run_mismatch`), a refused send or a stopped cron cannot send; they are left to the start-up health read of Task 13. An unusable payload (a wrong schema, window or scope root, `Unusable` from `observe`) with the state file missing is not a `not_seeded` tick: `tick` names `not_seeded` only for an `Observation` (line 471), and this task leaves that as it is, so such a tick does not count toward `count`, writes no `fault.json` and sends no notice (F13). It is not silent: the module ends that tick with the reason `input_unusable` (`src/superclaude/cli/coord_watch/module.py` lines 68 to 72), so `superclaude engine status` shows that reason on the start-up health read. A test shows both: the counter stays unchanged and the status view shows `input_unusable`.

The watcher never deletes or resets `watch.json` or `fault.json` to make its health read green: after a `not_seeded` or failed tick both files are never deleted and never reset to a clean value; the unreadable counter and the fault `count` may rise (F3; the second half of design invariant I5), and a test with planted state shows it.

Acceptance criteria:
- `test_not_seeded_notice_replay_across_restart` in `tests/engine/test_quiet_tick.py`, run through `run_tick`, passes for: three failing ticks send exactly one notice; an uncertain send is retried unchanged after a restart; a seeded tick closes the episode and no second notice is sent. `test_failed_tick_never_resets_state_files` passes for a failed tick with both files planted (a nonzero unreadable counter, a fault `count` and a notice): neither file is deleted, nothing is reset to a clean value, and the counters may rise (F3). `test_unusable_payload_without_state_is_shown_not_counted` passes (F13): with no `watch.json`, an unusable payload leaves `count` unchanged, writes no `fault.json` and the status view shows `input_unusable`.
- `./artifacts/t7-red-green.md` records the failing and the passing run of each new test.
- The existing refusal counter (`pending.py` lines 196 to 199) and the send template (`policy.py` lines 31 to 57) are unchanged; no second send template exists.
- `uv run pytest tests/coord_watch tests/engine -q` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/pending.py:436

## Phase 4: Show liveness in engine status

## Task 8: Show last attempt, age and running-since in the engine status view

Covers: REQ-1347002

Liveness is a read-only view of the existing record, not a new file. In `src/superclaude/cli/engine/cli.py`, `_status` (lines 148 to 170) already returns each module's whole record under `state`, and the text view (lines 187 to 199) prints only `status` and `reason_code`. Extend the text view of `status_command` (line 181) so each module with a record also prints `last_attempt_finished_at=<finished_at> age=<n>s` and, when `status` is `running`, `running_since=<started_at>`; add `age_s` per module to the JSON view. `healthy` keeps its meaning (the 600 s rule of `_health`, lines 134 to 145). Nothing is written, and `last_complete_scan_at` is never moved by this view. This task owns the shared edit of `status_command`: Tasks 9 and 12 depend on it and edit the same function after it.

Acceptance criteria:
- New tests in `tests/engine/test_cli.py` for a recent degraded attempt, a killed attempt left `running` with an old `started_at`, and a module with no record; each asserts the text and the JSON output. `./artifacts/t8-red-green.md` records the failing and the passing run of each.
- The one dependent, `status_command` (`engine/cli.py` line 181), and the existing status tests in `tests/engine/test_cli.py` (the test at line 471 pins three module rows) pass after the Task 5 fixture moves (F4); the added `age_s` key does not change that count. `uv run pytest tests/engine/test_cli.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:181

## Task 9: Add engine status --workspace with one block per project

Depends on: Task 8

Covers: REQ-1347002

Add `--workspace <folder>` to `status_command` (`src/superclaude/cli/engine/cli.py` lines 173 to 199), mutually exclusive with `--root`. First read `src/superclaude/cli/engine/discover.py` (the default runner at lines 118 to 123, `discover` at lines 189 to 212) and `src/superclaude/cli/engine/workspace.py` (`_isolated_orca` at lines 117 to 118 and its use at lines 267 to 270, `run_workspace` at line 242) to reuse the same project discovery the tick uses. Call discovery only through `_isolated_orca(workspace)` (a filtered environment and the worker's folder), never through the default runner, so a read-only status command cannot run an `orca` executable found in the caller's path or folder. Output one block per discovered project with the same per-module rows as Task 8; the JSON shape is `{projects: [{root, modules: [...]}]}`, and the existing `--root` JSON shape does not change. A workspace with zero ready projects prints a fault and exits nonzero, never an empty table. A project without a coordinator Run shows `run_mismatch` as the module record says today.

Acceptance criteria:
- New tests in `tests/engine/test_cli.py` for one project, many projects and zero projects (zero exits nonzero with a fault line), and `test_status_workspace_never_runs_a_planted_orca` (a fake `orca` placed in the working folder and in the workspace is never run; model it on the existing tick tests `tests/engine/test_workspace.py` lines 297, 332 and 356, which already pin that discovery never runs an `orca` found in the controller's own folder). `./artifacts/t9-red-green.md` records the failing and the passing run of each. The planted-executable safety point was read, not run, when this plan was written.
- `status --root` output and JSON are byte-identical to the output after Task 8 for the same state (a test pins this against the Task 8 output).
- `tests/engine/test_discover.py` and `tests/engine/test_workspace.py` still pass; `uv run pytest tests/engine -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/engine/cli.py:173

## Phase 5: Watch open pull requests and the coordinator inbox

## Task 10: Add a read-only gh command family to the engine allowlist

Covers: REQ-1347002

The engine allowlist has only `orca` and `git` families (`src/superclaude/cli/engine/contract.py` lines 29 to 36), so a `gh` read has no slot. Add `gh: tuple[tuple[str, ...], ...] = ()` and `check_gh` to `Allowlist` (default empty, so every module that does not use it is unchanged), and teach the argv check in `src/superclaude/cli/engine/allowlist.py` (`Policy`, `check`, `ArgvRejected`, lines 25 to 47, which matches a template token by token at equal length; `FORBIDDEN_TOKENS` at line 20) to accept exactly one template: `gh pr list --repo <owner/name> --state open --json number,title,headRefName,isDraft --limit 300`, with the limit written once as a named constant `PR_LIST_LIMIT = 300`, and to reject every other `gh` argv (`pr merge`, `pr comment`, `api`, any extra flag, a second `--limit`). First read `src/superclaude/cli/engine/worker.py` and `tests/engine/callsites.py` with `tests/engine/test_callsite_inventory.py` and `tests/engine/test_callsite_static.py` to see how a command family and its call sites are registered and audited, and register the new family the same way.

The limit. `gh pr list` has no page flag (its size flag is `--limit`), so the source reads once. Record in `./artifacts/t10-gh-limit.md` the limit text of `gh pr list --help` and, when this host's `gh` can read the repository read-only, the number of rows a `--limit 300` read returns for a repository with more than 100 open items, or the line `not run: no gh access`. Until a count above 100 is recorded, the behaviour above 100 rows is UNVERIFIED and Task 11's exact-limit rule is the safeguard.

Acceptance criteria:
- New cases in `tests/engine/test_allowlist_sweep.py` (or a new test file next to it) show that the one template passes and that `gh pr merge`, `gh pr comment`, `gh api`, an extra flag, a different `--limit` and a `--repo` other than a plain `<owner>/<name>` are rejected with `ArgvRejected`. The rejection cases call `check_gh`, which does not exist before this task, so they fail before the change; `./artifacts/t10-red-green.md` records both runs.
- The call-site inventory tests (`tests/engine/test_callsite_inventory.py`, `tests/engine/test_callsite_static.py`) pass with the new family registered; `tests/engine/test_allowlist_asks.py`, `test_allowlist_watch.py` and `test_allowlist_isolation.py` pass unchanged.
- Dependents keep working: every `ModuleSpec` that builds an `Allowlist` (`src/superclaude/cli/sweep/module.py` line 388, `src/superclaude/cli/coord_watch/module.py` line 145, the `asks` module `SPEC`) works with no edit.
- `uv run pytest tests/engine -q` passes.

## Task 11: Add the open pull request sweep source and its wake kinds

Depends on: Task 4, Task 5, Task 10

Covers: REQ-1347002

Add `src/superclaude/cli/sweep/pr_source.py`: one read-only source that runs the allowed `gh pr list` template of Task 10 for the repository named by the origin of the swept checkout (`ctx.root`), and only when that name equals `ironbellyorg/ironclaude` (any other value, or an empty or non-GitHub origin, records the source as unscanned and queries nothing).

Where the origin is read. The sweep's allowed git commands (`src/superclaude/cli/sweep/probes.py` lines 99 to 111, pinned at four entries by `tests/engine/test_allowlist_sweep.py` lines 20 to 24) do not include `git remote get-url origin`; that read is allowed only for `coord_watch` and `asks` (`src/superclaude/cli/coord_watch/policy.py` line 66, `src/superclaude/cli/asks/policy.py` line 23). Use the allowed `config --show-origin --list -z` read through `_origin_repo` (`probes.py` lines 1225 to 1239, which lower-cases `owner/name`), start every git and gh process in the module that already starts the sweep's processes (`probes.py` says it is the only one), and do not widen `ALLOWED_GIT`. Extend the static call-site check (`tests/engine/test_callsite_static.py`) so the gh call is audited, as set out next. The check as it stands would audit nothing for this call (F7): it finds only list literals whose first element is in `VERBS` (`tests/engine/test_callsite_static.py` line 27, no `gh`), it does not scan `probes.py` (lines 29 to 31), and `probes.py` builds its other argv positionally (`_call(budget, "orchestration", ...)`, defined at line 455) or keeps templates as tuples. Scanning the whole file is not the answer, because it already holds one verb-first list literal, the `["git", "--no-optional-locks", "-C", ...]` of `_git` (lines 417 to 425), which fits no policy of that check and is out of scope here (K1). So write the gh argv in `probes.py` as the one list literal returned by a small function `gh_pr_list_argv(repo)`: `["gh", "pr", "list", "--repo", repo, "--state", "open", "--json", "number,title,headRefName,isDraft", "--limit", str(PR_LIST_LIMIT)]`, and have the sweep call that function only. The static check reads that function alone: `_returned_list(tree, "gh_pr_list_argv")` (`tests/engine/callsites.py` line 113) returns its list literal, `tokens` resolves it with the constants of `probes.py` plus the one `PR_LIST_LIMIT = 300` of Task 10 (`word` resolves only module-level constants it is given), and `shape_ok` compares the result with the gh template of Task 10. `VERBS`, the scanned files, `misfits` and `test_the_git_call_is_seen_here_and_is_the_only_one` are left as they are. Guard the gh call with the `check_gh` of Task 10 and its Policy before the process starts.

Register the source in the sweep module (`src/superclaude/cli/sweep/module.py`, `SPEC` at line 388, allowlist `gh` tuple from Task 10). Rows are `pr:<number>`; the compared field is membership only (opened, closed or merged), title and branch are display text and never compared, so a push or a comment never wakes. `_parse_row` (`src/superclaude/cli/coord_watch/observation.py` lines 154 to 170) requires a class on every row: read how `class_name` is validated and give each `pr:` row a fixed class string that passes. The source reads once with `PR_LIST_LIMIT` rows and a per-call deadline taken from the sweep's time budget. A result with exactly `PR_LIST_LIMIT` rows, a failed call, failed authentication, a rate limit, a timeout or malformed output records the source as unscanned with a reason (unknown coverage), never as the item disappearing, and never blocks the first seed (Task 4). A repository with exactly that many open pull requests is also recorded unscanned; that is accepted and written in the runbook note of Task 15. In `src/superclaude/cli/coord_watch/observation.py` accept `pr:` row ids and the source's completeness; in `src/superclaude/cli/coord_watch/changes.py` emit the kinds `pr_new` and `pr_gone`, which Task 5 already added to `KIND_ORDER` as urgent kinds (do not add them again, F5), only for a source scanned complete in that observation, and exempt `pr:` rows from the class rule of Task 5.

Acceptance criteria:
- New tests in `tests/sweep/` (for example `tests/sweep/test_pr_source.py`): a rejected command starts no process, an exact-limit result is unscanned, reordered rows are not a change, a row missing after a complete read is `pr_gone`, a partial read, a failed source, a wrong repository, a fork origin that gives a scanned source (`https://github.com/IronbellyOrg/IronClaude`) and another origin that gives an unscanned one, and a slow gh source that still lets the sweep finish inside its budget. New cases in `tests/coord_watch/test_changes.py` cover `pr_new` (with the default fixture class), `pr_gone`, a failed source never giving `pr_gone`, and a first seed that is not blocked by a failing pull-request source. `./artifacts/t11-red-green.md` records the failing and the passing run of each.
- New tests in `tests/engine/test_callsite_static.py` (F7, K1): the real `probes.py` is parsed and `gh_pr_list_argv` is found (a rename fails the test instead of auditing nothing); its literal fits the Task 10 gh template; and the same real source text with `"list"` replaced by `"merge"` in that function does not fit it. The check uses the real call shape, not a list literal built only for the test, and it does not scan the rest of `probes.py`. One more test (M1), modelled on `test_the_decision_ledger_git_runner_checks_its_argv` (`tests/engine/test_callsite_static.py` lines 114 to 154), pins that the one `subprocess.run` that starts the gh process takes its argv from `gh_pr_list_argv` and that `check_gh` runs before it.
- `ALLOWED_GIT` still has four entries (`tests/engine/test_allowlist_sweep.py` lines 20 to 24 pass unchanged).
- The watcher's send template and policy (`src/superclaude/cli/coord_watch/policy.py` lines 31 to 57) are unchanged: still one send.
- Existing sweep tests in `tests/sweep/` and `uv run pytest tests/sweep tests/coord_watch tests/engine -q` pass.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:388

## Task 12: Add the coordinator inbox source, or record it as blocked

Depends on: Task 8, Task 9, Task 10, Task 11

Covers: REQ-1347002

The runbook's X-006 record shows Orca has a non-consuming inbox read (`check --peek --json`, `docs/developer-guide/sweep-engine-runbook.md` row at line 24). First run the read-only commands `orca orchestration check --help` and `orca orchestration run-list --json` (resolve the Orca command as the repository's tests and `src/superclaude/cli/coord_watch/policy.py` do) and write to `./artifacts/t12-peek-scope.md` whether the peek can be scoped to the coordinator Run's mailbox from a process that has no terminal, quoting the command output. Then do exactly one of two things.

If the peek can be scoped: add `src/superclaude/cli/sweep/inbox_source.py` with its own allowlist tuple (peek only, never a consuming read), rows `inbox:<message id>` that are add-only (a message leaving the inbox by acknowledgement is never a change), messages whose sender is `coord-watch` or `ask-relay` excluded (the wake is itself an inbox message), the kind `inbox_new`, which Task 5 already added to `KIND_ORDER` as an urgent kind (do not add it again, F5) (rows with the `inbox:` prefix are exempt from the class rule of Task 5), a one-line body per message, and the same unknown-coverage and no-seed-block rules as Task 11.

If it cannot: do not build the source; record it as `blocked` with the artifact's evidence in the runbook (`docs/developer-guide/sweep-engine-runbook.md`) and show it in `engine status` (`src/superclaude/cli/engine/cli.py`), never built on a consuming read and never reported as complete. `tests/engine/test_cli.py` line 471 pins three module rows: show the blocked line outside the module list, or change that pin and say why in the test.

Acceptance criteria:
- `./artifacts/t12-peek-scope.md` exists with the quoted command output and the chosen branch.
- Built branch: tests in `tests/sweep/` and `tests/coord_watch/test_changes.py` cover own-wake exclusion, acknowledgement is not a change, the read never marks a message read, and a failed read never blocks the first seed.
- Blocked branch: a test in `tests/engine/test_runbook.py` and one in `tests/engine/test_cli.py` assert the blocked row and status line.
- `./artifacts/t12-red-green.md` records the failing and the passing run of each new test of the chosen branch.
- `uv run pytest tests/sweep tests/coord_watch tests/engine -q` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:181

## Phase 6: Make the contract text and the documents match the code

## Task 13: Correct the WC-16 and Liveness supervision wording and add the quiet-chat and start-up read rules

Depends on: Task 7

Covers: REQ-1347003

Since issue 989 the watcher emits no decision wake and no decision bootstrap (`src/superclaude/cli/coord_watch/changes.py` lines 19 to 23), but the contract still says it sends a wake "when something changed or a decision first became outstanding". That clause is in `src/superclaude/core/WORKER-CONTRACT.md` (the WC-16 paragraph at line 390 under the heading at line 388, and the change-watcher paragraph under `### Liveness supervision`, line 130 section, around line 167), in `docs/designs/orchestrator-mode.md` (WC-16 heading line 684, paragraph line 686), in the pinned tuple `_WC16_SENTENCES` (`tests/skills/test_worker_contract.py` lines 2220 to 2227, sentence at line 2224) and in `docs/user-guide/cli-groups.md` (line 177). Parity is checked sentence by sentence by `_check_wc16_parity` (line 2236): each pinned sentence must occur exactly once in both contract files.

Edits, identical in both contract files and in the tuple where a sentence is pinned:
- Replace the end of the sentence at test line 2224: "sends one `[SWEEP-CHANGE]` wake only when something changed or a decision first became outstanding." becomes "sends one `[SWEEP-CHANGE]` wake only when something changed; outstanding decisions are shown by `superclaude asks outstanding --if-changed`, never by a wake." Make the same correction in the Liveness supervision change-watcher paragraph and in `docs/user-guide/cli-groups.md` line 177.
- Add a sentence: "On a wake whose sweep report shows no actionable change the coordinator prints nothing in chat and ends its turn; it still records receipt and handling of the event and acknowledges it. A safety escalation (a watcher fault notice, an unhealthy or unreadable start-up health read) and a newly unanswered question stay visible; an unchanged unanswered question is not printed again."
- Add a sentence: "At each session start or resume the coordinator reads `superclaude engine status` once for the recorded deployed root and state home, which covers the sweep, `coord_watch` and `asks` modules, and reports to the owner an unreadable status or an unhealthy watcher or watcher dependency. This start read does not replace any later read of the status, and it is not a recurring prompt." Read `src/superclaude/core/WORKER-CONTRACT.md` lines 165 and 167 first: they already say every coordinator start, wake and wait timeout runs `superclaude engine status`, so the new sentence must not say "once" in a way that cancels them, and their engine status clause is kept as it is (F9; line 167 is also the paragraph the first edit above corrects, so only that clause stays untouched). Check whether `docs/designs/orchestrator-mode.md` repeats those two clauses and keep it consistent.
- Search the repository for any other copy of the WC-16 heading or of the corrected clause (`grep` over `src/`, `docs/`, `plugins/`, excluding `.dev/`) and update each; also check `src/superclaude/commands/sweep.md` for a conflicting printing rule.

This task and Task 15 ship in the same pull request (the issue's contract criterion needs the wording to land with the cutover record): Task 15 depends on this task, and the executor opens one pull request for both.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the updated `_WC16_SENTENCES` (the two new sentences added to the tuple and the corrected sentence replaced) and the parity check green for both files. The new pins fail against the files before the edit, and `./artifacts/t13-red-green.md` records both runs.
- `rg -n "decision first became outstanding" src docs tests` prints no line.
- The wording of both the WC-16 paragraph and the Liveness supervision change-watcher paragraph matches what Tasks 5 to 7 build: a held row, a capped wake, a fault notice.
- `make verify-sync` passes.
- Start state: coordinator session start or resume, fresh, no Run bound; id: none read, the recorded deployed root and state home from the deployment record; expected: one `superclaude engine status` read reports health or names the fault; evidence: ./artifacts/t13-start-state.md (line 1 `result: not run`, then the two contract sentences as written and the line `host step of the coordinator, not run by the executor`)

## Task 14: Correct the engine guide and runbook, pin them with tests, and keep the chain map rows

Depends on: Task 5

Covers: REQ-1347004

Fix text that disagrees with the code and the dated record, and pin it. In `docs/developer-guide/sweep-engine.md`: lines 170 and 187 say the wake-send check (X-006) has to be re-run while the runbook records it met on 2026-12-14 (`docs/developer-guide/sweep-engine-runbook.md` row at line 24); correct them and keep the sentence that the ask-send check (`--from ask-relay`) is unrun and belongs to issue 1399; lines 7 and 9 say stage two runs "since 2026-12-15", which the host record contradicts, so state the date of each fact; lines 164 and 165 (the FU-1 and FU-2 rows) say "on the host tick since 2026-12-15" as well and get the same correction (F10). In `docs/developer-guide/sweep-engine-runbook.md`: the "Wake enabled" row (line 26) calls the seed question the owner's design decision, which the owner has answered (fix it, now built by Tasks 3 to 5), and the sentences at lines 96 (a first-seed decision wake, which the decision mute and `tests/engine/test_quiet_tick.py` line 292 contradict), 100 (workspace caps) and 102 ("--module sweep stays", which may contradict the stage-two line form Task 15 records) must be read first and corrected where they disagree with the code. Read `tests/engine/test_runbook.py` and add assertions: one X-006 answer in the guide and runbook, no first-seed decision promise, and the guide and runbook agree on the dates they state.

Also check `docs/designs/issue-watcher-chain-map.md` (lines 348 and 370): every row that cites 757 must point at #1347 and say it replaces the closed 757, and edit it only if a row names 757 as a live target.

Acceptance criteria:
- `uv run pytest tests/engine/test_runbook.py -q` passes with the new assertions, and the assertions fail against the text as it is before the edit; `./artifacts/t14-red-green.md` records both runs.
- `rg -n "has to be re-run|has to be run again" docs/developer-guide/sweep-engine.md` prints no line about the wake send.
- `rg -n "(since|from) 2026-12-15" docs/developer-guide/sweep-engine.md docs/developer-guide/sweep-engine-runbook.md` prints no line (lines 7, 9, 164, 165 and 170 included) that states a date the host record contradicts; every dated fact that remains names the date of that fact (F10).
- `rg -n "757" docs/designs/issue-watcher-chain-map.md` shows no row that names 757 as a live target; each row that cites it names #1347.

## Phase 7: Record the cutover

## Task 15: Record the cutover rows and the live line form in the runbook

Depends on: Task 13, Task 14

Covers: REQ-1347001

Add the cutover results to the results table of `docs/developer-guide/sweep-engine-runbook.md` (rows at lines 24 to 30 show the shape: Gate, Entry, Result). Rows to add or update: D-1 (the seed-input record: the read-only command sequence over the newest cron-origin `latest.json` and the `watch.json` baseline ids; run it read-only when the host files exist and record its output with the date, otherwise the result is "not run"); the stage-two line form (default: no `--module` flag, so the `asks` module keeps running; state why `--module coord_watch` would also stop the ask safety net, and that the ask-send check of issue 1399 stays unrun); the Q-D1 record (a new row in a terminal ask stays frozen because the ask relay delivers asks); the exact-limit note of Task 11 (a repository with exactly the pull-request limit of open items is recorded unscanned); LC4 (one real wake handled), recorded as "reported by the coordinator on 2026-12-21: message msg_a18fd77f4b1d, `[SWEEP-CHANGE] 554d909ba82baca3`, 100+ new_row lines", not as an observation of the writing agent; LC8 (the in-chat recurring prompt is retired), likewise reported by the coordinator; LC9 as "not run: needs Coder issue 725 and the next owner-authorised restart", with the pass condition (after boot `crontab -l` shows the engine line in the chosen form and the watcher ends `success`); and the live no-change chat check as "not run". The existing LC8 row (line 30, "not run (not part of the go)") is replaced, not duplicated. Per the runbook's own rule (line 20), a later live step is recorded by the agent that runs it, in its own pull request; no row here claims an observation that was not made.

Pin the rows in `tests/engine/test_runbook.py`: one X-006 answer, the LC4 row holds a date and the word reported, the LC9 row holds its pass condition, the Q-D1 row exists, and the stage-two line form row names whether `asks` runs.

This task ships in the same pull request as the contract edits of Task 13, so the cutover record and the WC-16 wording land together.

Acceptance criteria:
- `uv run pytest tests/engine/test_runbook.py -q` passes with the new assertions, which fail against the runbook before this edit; `./artifacts/t15-red-green.md` records both runs.
- Every row added states its date, its source (the coordinator's report or a named command) and its status in plain words; none states an observation the plan's executor did not make.
- The runbook still names the engine line and `superclaude engine status` as the proof commands for the cron line and its health, and says the coordinator, not a worker, performs the host steps under the owner's typed go.
- The final whole-change gate passes: `uv run pytest tests/coord_watch tests/engine tests/sweep tests/skills/test_worker_contract.py -q`, then `make lint` and `make verify-sync`.
