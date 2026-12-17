---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-sweepEngineStage-20261214-131253
version: "1"
priority: Medium
created_date: "2026-12-14"
---

# Sweep Engine stage 2: runbook, quiet ticks, change watcher with one wake send, contract text

Source: ./source.md
Goal: The engine tick can run the sweep with no model and no report file on a quiet tick, a third engine module (the change watcher) sends one `[SWEEP-CHANGE]` wake only on a real change, and the contract text for WC-16 and "Liveness supervision" matches that; every live step (X-006, cron install, enabling the wake, retiring the in-chat prompt) is written as a runbook entry and an owner gate that this plan never performs.

## Constraints

Design answers (decided here so each task can stand alone; the owner can overrule any of them at plan review):

- DA-1 Hand-off between modules. `ModuleSpec` (src/superclaude/cli/engine/contract.py) gains `needs: tuple[str, ...] = ()`. `ModuleContext` gains `upstream: Mapping[str, ModuleOutput]`, empty by default. The worker (`main` and `run_attempt` in src/superclaude/cli/engine/worker.py) runs the due modules in registry order and gives a module the `ModuleOutput` of each module it needs, only when that module ended `success` or `degraded`. A module with `needs` is due exactly in a tick where every need was due and ran; its own cadence is not used. `--module NAME` runs NAME and its needs. A payload stays in worker memory and is never written to `state.json`.
- DA-2 Sweep payload. `SweepModule.output` (src/superclaude/cli/sweep/module.py) adds the parsed sweep JSON of this tick's scan to its `ModuleOutput.payload` under the key `sweep`, whether or not a report pair was published (N1), next to the existing `report_path` and `stderr_lines`. On a quiet tick `payload["sweep"]["report_path"]` is the path of the newest pair that exists, the same path `latest.json` is rewritten with (P7).
- DA-3 Quiet tick rule (FU-2). It applies only on the engine tick path (`SweepModule.output`); `superclaude sweep run` and `superclaude asks relay` keep publishing a report pair on every run. A tick is quiet when the fingerprint of the fields in `QUIET_FINGERPRINT_FIELDS` (the `WATCH_CONSUMED_FIELDS` list minus `observed_at` (Task 4 and the Task 5 stability test may shorten it; N5), which changes on every tick) equals the fingerprint stored with the last published pair and that pair is under 30 minutes old. On a quiet tick no `.md` or `.json` pair is written, `latest.json` is still rewritten in place with the `report_path` of the newest pair that exists, and `_trim_history` never removes the newest pair.
- DA-4 The watcher module. Name `coord_watch`, package src/superclaude/cli/coord_watch/, `SPEC.trigger` `engine-tick`, `cadence_s` 300, `timeout_s` 60 (F1), `needs=("sweep",)`, an allowlist of exactly one Orca template (the send) and no git template, registered third in `MODULES` of src/superclaude/cli/engine/registry.py. The tick budget stays inside the engine rule: 100 + 60 + 30 = 190 seconds, below 240 (F1).
- DA-5 Target Run. The watcher sends to the one Run in the sweep payload `scope.runs`. No Run or several Runs: no send, outcome `degraded` with the reason token `run_mismatch`. There is no `set-run` and no `bind` verb.
- DA-6 State and health. The watcher keeps its own data in `watch.json` inside `ctx.state_dir`, written with `write_atomic` from src/superclaude/cli/engine/state.py while the tick lock is held. Its health is the engine's own record: reason tokens `send_refused`, `send_uncertain`, `run_mismatch`, `input_unusable`, `state_invalid`, `watch_degraded`, shown by `superclaude engine status`. There is no `coord-watch` command.
- DA-7 The send. One template: `orchestration send --to run:<id> --type status --subject <text> --body <text> --payload <json> --json`, checked by a `Policy` named `WATCH_SEND` before any process starts. `--from` is added only if X-006 shows Orca needs it. The event id is the first 16 hex characters of SHA-256 over the canonical JSON of root, run, epoch, seq and changes; the first body line is `[SWEEP-CHANGE] <event id>`; the payload carries `source` set to `coord-watch`, `version` set to 1, and the fields of design-spec.md section 8.4: `run`, `epoch`, `seq`, `event_id`, `kinds`, `changes`, `coverage`, `snapshot_observed_at`, and on a replacement `supersedes` and `duplicate_possible` (P4).
- DA-8 Contract Edits (merged-requirements.md section 8). Edits 1, 2, 3, 4, 6 and 9 are made as written, with `superclaude engine status` in place of `superclaude coord-watch status`. Edit 8 is made with the job named as the `coord_watch` module of `superclaude engine tick` and the host sentence "It runs from one owner-approved crontab line." Edit 7 (`set-run`) is not made, because DA-5 removes the verb; one sentence says the watcher takes the Run from the sweep report. Edit 5 is not made (see G7). Edits 2 and 8 name the ask safety net as publisher of the sweep report; both phrases are reworded to say the sweep module of the engine publishes the report that the `coord_watch` module reads in process (P5).
- DA-9 First observation. When `watch.json` is missing, the first usable observation keeps every row in the baseline silently and sends one capped `bootstrap` change holding the outstanding decisions only (rows with `waiting_kind` not null and rule not `terminal_ask`), or nothing when there are none (N3); an invalid file is not a first observation (B2). A missing `watch.json` takes that first-seed rule only when no `watch.json.invalid-*` file sits next to it (N3); when one does, the module starts a new epoch and sends one capped full-state `bootstrap` change (design-spec.md section 7.1 kind `bootstrap`) and nothing else is replayed (F2). When the bootstrap is accepted (state (b)) the module renames every `watch.json.invalid-*` sibling to `watch.json.recovered-<UTC time>` in the same folder (the bytes are kept), so a later loss of `watch.json` takes the first-seed rule and does not bootstrap again; until then the sibling stays (N1). The first-seed and recovery bootstraps are built and sent only from a complete observation (the `complete` result of Task 7, positive proof of design-spec.md section 6.3); on an incomplete tick nothing is seeded or sent and the missing state stays missing (N2). "Capped" means at most 20 lines plus "and N more" (design-spec.md section 8.4) (N4).

Owner gates. None of these is a task; this plan and `/sc:implement` never perform them. Each needs the owner's typed go in chat, and a result is recorded in the runbook table of Task 1, never in a file the owner has to write.

- G1 X-006 live send check: one real `status` message sent by a process that cron starts, outside any Orca session, to a scratch Run. It needs an owner-approved scratch Run and a temporary cron line.
- G2 Host readiness and cron install (FU-4). Preconditions observed on 2026-12-14: the installed `superclaude` on the host has no `engine` command, and the host crontab is managed and rewritten on every boot, so a hand-installed line is lost at the next boot. The owner chose route B at this gate (2026-12-14): "1347 - b for now for testing, once validated then via coder template change, needs issue made on coder project". So for testing the line and a `superclaude` that has `engine` are put on the host by hand, repeated after each boot; after validation the Coder template change carries them, tracked as IronbellyOrg/Coder#634 (G2). The first line is installed with `--module sweep`, so only the sweep runs.
- G3 Enable the wake: remove `--module sweep` from the installed line, only after G1 passed and `superclaude engine status` is healthy; then record live checks LC3 (six quiet ticks, six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]`).
- G4 Cutover order. The contract text says no session schedules the sweep pass, so the pull request merge, the refresh of the installed `superclaude`, G2 and G3 are one owner-run sequence; the pull request is not merged outside it.
- G5 Retire the coordinator's in-chat recurring prompt (live check LC8): done by the coordinator in its own session, outside this repository.
- G6 Push, pull request and issue writes: only the coordinator, through `/sc:pr-submit --monitor 3`, after the owner agrees.
- G7 Edit 5 (the 3 and 45 minute waits) stays held until live check LC7 passes and the owner confirms open decision OD-2.

Non-goals: the items listed under "Not in this plan" in ./source.md. No task edits anything under `.claude/`; the synced copies are produced by `make sync-dev`.

## Phase 1: Runbook for the live steps

## Task 1: Write the X-006 section and the results table of the runbook

Create docs/developer-guide/sweep-engine-runbook.md. It starts with a results table with one row per owner gate (X-006, cron install, wake enabled, LC3, LC4, LC8), each row showing "not run". Then a section "X-006 live send check" holding: the owner's go line; the rule that the scratch Run is created by the owner-approved `orca orchestration run-create` with an objective that does not start with `COORD-` (so no coordinator ever binds it); a one-shot cron line that runs a wrapper writing the exit code, stdout and the list of environment variable names (never values) to a result file under the engine state folder, with a step to copy the crontab before and after and to remove the line after its first run; the exact send argv as a fenced block (`orca orchestration send --to run:<scratch> --type status --subject ... --body "[SWEEP-CHANGE] x006" --payload '{"source":"coord-watch","version":1}' --json`, without `--from`); a second send with a wrong `--from` to learn whether Orca accepts it silently; the pass rule (exit 0, JSON `ok` true, a message id, and a later `orca orchestration check` on the scratch Run shows the message with its first body line and the payload `source`); and the fail action, which names what it blocks (G3 and the wake send of Task 9). This task writes text only and runs nothing.

Acceptance criteria:
- docs/developer-guide/sweep-engine-runbook.md exists with the results table (every row "not run"), and a section titled "X-006 live send check" holding the go line, the scratch Run rule (objective not starting with `COORD-`), the one-shot cron line, the exact argv block, the wrong-`--from` variant, the pass rule and the fail action.
- No sentence says X-006 has been run; a search of the file for "passed" finds none.
- The argv block uses only options listed by `orca orchestration send --help` (`--to`, `--type`, `--subject`, `--body`, `--payload`, `--json`, and `--from` only in the wrong-handle variant).

## Task 2: Add the cron cutover, rollback and persistence sections to the runbook

Depends on: Task 1

In docs/developer-guide/sweep-engine-runbook.md add the section "Cron cutover (FU-4)". It holds: the preconditions (the installed `superclaude` answers `superclaude engine --help`; `superclaude sweep ledger` has run, because an identity-less tick takes the Run ledger); how to find each absolute path (`command -v superclaude`, the Orca shim path used by the existing managed lines); stage one, the line from docs/developer-guide/sweep-engine.md with `--module sweep` added; the crontab copy before and after; the verification (`crontab -l` shows the line, `superclaude engine tick` prints one JSON object, `superclaude engine status` reports the sweep healthy after two ticks and a last complete scan under 600 seconds); stage two, the same line without `--module` (this is G3); the rollback (remove the line, restore the copy, delete nothing else); the persistence section stating that the host crontab is managed and rewritten on every boot, recording the owner's route B (a hand install for testing, repeated after each boot, then after validation the Coder template change tracked as IronbellyOrg/Coder#634) and what that means (G2); and the retire step for the in-chat prompt (G5, LC8) and LC9 (the line survives a workspace restart). It also holds a "state recovery" entry that keeps a quarantine copy of an invalid `watch.json` (made by renaming it to `watch.json.invalid-<UTC time>` in the same folder, the old bytes kept; F2), needs the owner's go, and is not run by this plan (B2). After the quarantine copy it says a new epoch follows and one capped full-state `bootstrap` event is sent, never a silent re-seed (P6). Create tests/engine/test_runbook.py with a test that the options the runbook gives to `engine tick` (`--root`, `--module`) exist on the command in src/superclaude/cli/engine/cli.py. This task writes text and one test; it installs nothing.

Acceptance criteria:
- The runbook holds the sections above, and the stage-one line contains `--module sweep` and the stage-two line does not.
- `uv run pytest tests/engine/test_runbook.py -q` passes, and fails when `--module` is removed from the command (shown by a monkeypatched copy in the test).
- The runbook's "state recovery" entry says that after the quarantine copy a new epoch and one capped full-state `bootstrap` event follow, never a silent re-seed (P6).
- The persistence section records route B for testing, then Coder#634 after validation, and says this plan installs nothing (G2).

## Phase 2: Engine hand-off and quiet ticks

## Task 3: Let a module read an earlier module's output in the same tick

Edit src/superclaude/cli/engine/contract.py (`ModuleSpec.needs`, `ModuleContext.upstream`), src/superclaude/cli/engine/worker.py (`plan_tick`, `run_attempt`, `main`; DA-1), src/superclaude/cli/engine/registry.py (`validate`) and src/superclaude/cli/engine/cli.py (`tick_command`, so `--module NAME` runs NAME and its needs). `run_attempt` returns the final record today and discards the module's `ModuleOutput`; it must also hand the output to the next module. `validate` rejects a need that names an unknown module, a module whose trigger is not `engine-tick`, itself, or a module later in `MODULES` than the dependent. Dependents that must keep working: `run_check` in src/superclaude/cli/asks/module.py, `module_context` in tests/sweep/test_module_stages.py, tests/engine/fake_modules.py, and the callers of `registry.modules` (`tick_command`, `_status`, `run_tick`). Update tests/engine/test_worker.py, test_registry.py and test_cli.py and add fakes to tests/engine/fake_modules.py.

Acceptance criteria:
- `ModuleSpec(...)` and `ModuleContext(...)` built the old way still work; `uv run pytest tests/engine tests/sweep/test_module_stages.py tests/asks -q` passes with no change to an existing assertion except where it pins the field list.
- A new test shows a dependent module receives the `ModuleOutput` of its need in `ctx.upstream` in the same worker run, is not run when the need ended `failed` or was not due (its `state.json` is byte-identical afterwards), and is due in a tick exactly when its need is.
- A new test shows `--module <need>` runs only the need, and `--module <dependent>` runs both.
- A new test shows a payload containing a marker string is not present in any `state.json` after the run.
- `validate` raises `ValueError` for the four rejected cases, and the tick budget counts the dependent's `timeout_s`.
- tests/engine/test_import_boundaries.py still passes (the engine imports neither the sweep nor the asks package).

## Task 4: Hand the parsed sweep payload on and pin the watcher's field list

Depends on: Task 3

In src/superclaude/cli/sweep/module.py change `SweepModule.output` so its `ModuleOutput.payload` also carries `sweep`, the parsed JSON of this tick's scan, whether or not a report pair was published (DA-2, N1). In src/superclaude/cli/sweep/contract.py add `WATCH_CONSUMED_FIELDS`, the list of fields of the JSON built by `to_json` in src/superclaude/cli/sweep/report.py that the watcher reads: `schema_version`, `observed_at`, `window`, `scope.root`, `scope.runs`, `rows[].row_id`, `rows[].class`, `rows[].waiting_kind`, `rows[].rule`, `rows[].policy`, `rows[].person_started`, `rows[].notes`, `rows[].detail.dimensions.result`, `sources[].name`, `sources[].unscanned`, `ask_coverage.complete`; the executor confirms each name against `to_json` and `_ask_coverage` before pinning it. `WATCH_CONSUMED_FIELDS` keeps `observed_at` for the watcher; a second name, `QUIET_FINGERPRINT_FIELDS`, in the same file is that list without `observed_at` and is pinned by the same mutation test (B1). The quiet list may be shorter than that by the fields the stability test of Task 5 removes, and the mutation test pins that it is a subset of the watch list without `observed_at` (F3). Add tests/sweep/test_watch_contract.py in the style of tests/sweep/test_relay_contract.py (a table where renaming a listed field in `to_json` fails the test).

Acceptance criteria:
- A test shows that on a tick that publishes a pair (N1) `payload["sweep"]` equals the parsed text of the published report JSON, and `report_path` and `stderr_lines` are unchanged.
- `uv run pytest tests/sweep -q` passes; any existing test that pinned the exact payload keys is updated and named in the task result.
- `uv run pytest tests/sweep/test_watch_contract.py -q` passes and fails when a listed field is renamed in `to_json` (shown by a mutation case in the test).

## Task 5: Publish no report pair on a quiet tick, and record who reads `report_path`

Depends on: Task 4

Implement DA-3 in `SweepModule.output` / `output_step` of src/superclaude/cli/sweep/module.py, using `_publish`, `_publish_latest`, `_trim_history` and `HISTORY_RETENTION_SECONDS` of src/superclaude/cli/sweep/commands.py. The fingerprint and the time of the last published pair are stored in the sweep module's folder (`ctx.state_dir`) with `write_atomic`, imported inside the function that uses it and not at module level, because tests/engine/test_import_boundaries.py (lines 200 to 206) pins the top-level engine imports of src/superclaude/cli/sweep/module.py to `engine.allowlist` and `engine.contract` (P3). Before changing code, write ./artifacts/quiet-consumers.md listing every reader of `report_path` and what it does with a path to an older pair: src/superclaude/cli/asks/relay.py line 102 (reads the report text named by the payload of its own `superclaude sweep run` child, which keeps publishing every run), src/superclaude/cli/observe/sweepfile.py line 301 (shows the path), src/superclaude/cli/sweep/probes.py line 862 (not a reader of the sweep `report_path`: it reads a worker contract's `report_path` (P11)), the `report_path` of `ModuleOutput.payload` in sweep/module.py, and `CONSUMED_FIELDS` in src/superclaude/cli/sweep/contract.py. Add tests/sweep/test_quiet_publication.py.

Acceptance criteria:
- ./artifacts/quiet-consumers.md names each reader above with the file and line read, and says for each whether a path to an older report breaks it.
- A test shows two engine-path runs over an unchanged payload write one report pair, rewrite `latest.json` both times, and the second `latest.json` names the first pair, which exists on disk.
- A test where the clock (`now`) advances between two engine-path runs over an otherwise unchanged payload still writes only one pair (B1).
- A test shows a changed row, and a pair older than 30 minutes, each write a new pair.
- A test shows `_trim_history` leaves the newest pair when it is older than the retention time.
- A test shows that on a quiet tick `payload["sweep"]["observed_at"]` is the new tick's time, not the previous pair's (N1), and `payload["sweep"]["report_path"]` is the newest existing pair's path (P7).
- A test runs the real `to_json` twice over identical collected state with different `now` and shows equal `QUIET_FINGERPRINT_FIELDS` fingerprints; if it fails, the executor removes the varying field (for example `rows[].notes` or `sources[].unscanned`) from `QUIET_FINGERPRINT_FIELDS` only and records it in ./artifacts/quiet-consumers.md (P8).
- A test shows `superclaude sweep run` still writes a pair on every run (the relay path is unchanged), and `uv run pytest tests/sweep tests/asks tests/observe tests/engine/test_import_boundaries.py -q` passes (P3).

## Phase 3: The change watcher, core logic

## Task 6: Build the watcher's observation layer

Depends on: Task 4

Create src/superclaude/cli/coord_watch/__init__.py, src/superclaude/cli/coord_watch/observation.py and tests/coord_watch/test_observation.py, following sections 6.1 to 6.4 of .dev/brainstorms/20261204-issue-757-sweep-outside-session/design-spec.md, with these changes for the engine: the input is the dict in `ctx.upstream["sweep"].payload["sweep"]`, not a file, so file-read and age rules (V1, V3) are dropped; the checks kept are a known `schema_version`, `rows` a list with unique string `row_id`, `scope.root` equal to `ctx.root`, one Run in `scope.runs` (DA-5), and a recorded `window` that matches. A failed check gives the reason token `input_unusable` (or `run_mismatch` for the Run). Row fields are those of `WATCH_CONSUMED_FIELDS`. The read flag uses the `NOTE_*` constants of src/superclaude/cli/sweep/classify.py and `SHOW_CAP_REASON` and `TIME_BUDGET_REASON` of the sweep package, imported (so a rename fails an import). A row in `terminal_ask` is frozen as design section 6.4 says.

Acceptance criteria:
- Tests show each failed check gives its reason token and no rows.
- Tests show the three pinned read-flag behaviours: one unscanned `transcript ` source marks every `transcript:` row unread; an unscanned `contract <dispatch>` source marks only that dispatch's row; a cut `worker-show` marks only that row.
- Tests show the terminal-ask rules: running, ask, running gives no change; a row first seen in `terminal_ask` is stored frozen.
- `uv run pytest tests/coord_watch/test_observation.py -q` passes and `tests/engine/test_import_boundaries.py` still passes.

## Task 7: Build the change detector

Depends on: Task 6

Create src/superclaude/cli/coord_watch/changes.py and tests/coord_watch/test_changes.py, implementing sections 7.1 to 7.3 of the design-spec.md named in Task 6: `new_row` and `new_decision` at once; `class_changed` and `result_changed` only after a second distinct observation at least 240 seconds after the first (the observation identity is `observed_at`); `row_gone` only with positive proof that the scan was complete and after the same 240 second rule; six unread ticks mark a row `stuck_partial`; a revert clears the candidate; `watch_degraded` and `watch_recovered` health events; the `bootstrap` change kind (F2); the first seed keeps every row in the baseline silently and sends one capped `bootstrap` change of the outstanding decisions only, or nothing when there are none (DA-9, N3). Time comes in as an argument; the module reads no clock.

Acceptance criteria:
- A table-driven test covers every row of the design's section 7.2 table, and one test per rule: hysteresis floor of 240 seconds, two ticks over one `observed_at` counting once, absence without positive proof removing nothing, revert before confirmation sending nothing.
- A test shows an empty change list and no pending slot is a quiet tick that leaves the baseline untouched.
- A test shows the detector emits a `bootstrap` change from a complete observation and none from an incomplete one (N4).
- `uv run pytest tests/coord_watch/test_changes.py -q` passes.

## Task 8: Build the watcher's state file and pending-wake slot

Depends on: Task 7

Create src/superclaude/cli/coord_watch/state.py, src/superclaude/cli/coord_watch/pending.py and tests/coord_watch/test_state.py, test_pending.py. `watch.json` (DA-6) holds `schema_version` 1, `epoch`, `seq`, `run`, `root`, `window` (the recorded window that Task 6 compares; P9), the baseline rows, the candidates, the unread counters, one pending slot and the retained obligations. A missing file keeps every row in the baseline silently and sends one capped `bootstrap` change of the outstanding decisions only, or nothing when there are none (N3), except next to a `watch.json.invalid-*` file, where it starts a new epoch and sends one capped `bootstrap` change (DA-9, F2). When that bootstrap is accepted (state (b)) the module renames every `watch.json.invalid-*` sibling to `watch.json.recovered-<UTC time>` (bytes kept); until then it stays (N1). Both bootstraps are built only from a complete observation; on an incomplete tick nothing is seeded or sent and the missing state stays missing (N2). An unreadable, non-object or unknown-version file is kept unchanged: the module ends `degraded` with the reason token `state_invalid`, sends nothing, and every later tick does the same until the owner runs the recovery entry of the runbook (B2). The pending slot follows design sections 8.1 to 8.4: state (a) is on disk before any send; an accepted send writes state (b) (baseline from the event snapshot, `seq` plus one, candidates for the sent changes cleared); a refused or uncertain send keeps the slot and the next run resends the same payload first; new changes replace the slot with one combined event that names `supersedes`; at 50 obligations the watcher sets `degraded` rather than drop one. The send is a callable passed in, so these tests start no process.

Acceptance criteria:
- Crash-injection tests stop the run before and after each of the two writes and each send; in every case the next run sends the same event id once more or not at all as the table of design section 8.2 says, and never loses a change.
- A test shows a failed state write prevents the send.
- A test shows an uncertain send sets `duplicate_possible` true on the resend payload and a replacement keeps it.
- A test shows an invalid `watch.json` (unreadable, non-object or unknown version) has byte-identical contents after a tick, the module ends `degraded` with `state_invalid`, and the send callable is never called (B2).
- A test shows a missing `watch.json` next to a `watch.json.invalid-*` file starts a new epoch, sends exactly one capped bootstrap change and renames the sibling only after the accepted send (N1), while a missing file with no such sibling and no outstanding decision sends nothing, and with outstanding decisions sends one capped bootstrap of those decisions only, and an incomplete first tick seeds nothing and sends nothing (F2, N3, N2).
- `uv run pytest tests/coord_watch/test_state.py tests/coord_watch/test_pending.py -q` passes.

## Phase 4: The one wake send and the module wiring

## Task 9: Add the wake send, its allowlist and its call-site registration

Depends on: Task 8

This task also needs the runbook of Tasks 1 and 2, which its parity test reads (P10).

Create src/superclaude/cli/coord_watch/policy.py with the `WATCH_SEND` `Policy` (DA-7) and `send_runner` built with `checked_runner` from src/superclaude/cli/asks/policy.py, and src/superclaude/cli/coord_watch/send.py with `send_wake`, which builds the event id, body and payload, calls the fixed 30 second runner (`orca_runner`, `ORCA_TIMEOUT_SECONDS` in src/superclaude/cli/engine/orca.py; the send is skipped when `call_timeout(ctx, 30)` is below 30 and the module then ends `degraded` with the existing reason `send_uncertain`: nothing was sent, the slot is kept and resent next tick) (P2), and returns accepted, refused (the command ran and Orca said no) or uncertain (timeout, no answer, unparseable answer), unlike `orca_send` in src/superclaude/cli/asks/relay.py which folds all of them into one false. Register the new send site in tests/engine/callsites.py, tests/engine/test_callsite_inventory.py, tests/engine/test_callsite_static.py and tests/engine/test_zero_invocation.py, and add a test in tests/engine/test_runbook.py (created in Task 2) that the argv block in docs/developer-guide/sweep-engine-runbook.md (Task 1) matches the `WATCH_SEND` template. If the owner's X-006 result shows `--from` is needed, that is a change to this task's template, made after G1.

Acceptance criteria:
- Tests show an argv with `--type escalation`, `--to dispatch:x`, an extra flag, or a missing `--json` is rejected by `WATCH_SEND` before any process starts (zero-invocation test).
- Tests show accepted, refused and uncertain are told apart, using the fake Orca executable pattern of tests/engine/fake_modules.py; the uncertain-by-timeout test patches `ORCA_TIMEOUT_SECONDS` in src/superclaude/cli/engine/orca.py rather than waiting 30 seconds (P2).
- The inventory tests fail if the send is called outside `WATCH_SEND`, and the runbook parity test passes.
- `uv run pytest tests/engine tests/coord_watch -q` passes.

## Task 10: Register `coord_watch` as the third engine module

Depends on: Task 9

Create src/superclaude/cli/coord_watch/module.py with `CoordWatchModule` (gather takes `ctx.upstream["sweep"]`; ingest validates it (Task 6); process runs the detector and the pending slot (Tasks 7 and 8); output sends (Task 9) and maps the result to a `ModuleOutput`: sent or quiet is `ok` with no reason; refused is `send_refused`, uncertain is `send_uncertain`, an unusable input is `input_unusable`, an invalid `watch.json` is `state_invalid`, a Run problem is `run_mismatch`, all as reason tokens with `ok` true so the engine records `degraded`; an exception is `failed`) and its frozen `SPEC` (DA-4). Add `"superclaude.cli.coord_watch.module:SPEC"` to `MODULES` in src/superclaude/cli/engine/registry.py after the asks entry. Update tests/engine/test_registry_modules.py (it pins two specs, the order and the tick budget), tests/engine/test_registry.py and tests/engine/test_cli.py, and add tests/coord_watch/test_module.py. Edit `status_command` in src/superclaude/cli/engine/cli.py so the plain-text line for an `engine-tick` module also prints the record's `status` and `reason_code`, and test it in tests/engine/test_cli.py; the `--json` shape stays unchanged (additive only) (B3).

Acceptance criteria:
- `registry.modules()` returns sweep, asks, coord_watch in that order and `validate` accepts them with a total of 190 seconds (F1).
- A test shows `engine status --json` lists `coord_watch` with a state record and a health entry, and a refused send leaves the reason token `send_refused` in its record.
- A plain-text (not `--json`) test shows a successful scan followed by a refused send prints `degraded` and `send_refused` on the `coord_watch` line (B3).
- A test shows the module starts no process other than the one allowed send, reads no file under the checkout, and never calls `Path.cwd()`.
- `uv run pytest tests/engine tests/coord_watch tests/sweep tests/asks -q` passes.

## Task 11: Prove the quiet tick and the single wake end to end, offline

Depends on: Task 10

Create tests/engine/test_quiet_tick.py. It runs the real `run_tick` and worker against a temporary checkout, a stub sweep module that serves scripted payloads, the real `coord_watch` module and a fake Orca executable, and checks the table: an unchanged payload twice sends nothing; one new row sends exactly one message whose first body line is `[SWEEP-CHANGE] <event id>`; a refused send is resent first on the next tick with the same event id and then accepted once; an uncertain send is resent with `duplicate_possible` true; a failed sweep tick leaves the watcher's state untouched; a tick run with `--module sweep` never runs the watcher and sends nothing; a class change is confirmed across quiet ticks (N1): the sweep stub serves the same changed rows with advancing `observed_at`, no pair is published, and the watcher sends one wake after the 240 second floor. Every process the run starts is recorded and must match the sweep or watcher allowlist, which shows the tick starts no model. The real sweep publication is covered by Task 5.

Acceptance criteria:
- `uv run pytest tests/engine/test_quiet_tick.py -q` passes, with one test per scenario above.
- The quiet scenario asserts zero send calls and zero new files in the sweep output folder; the process record asserts every argv is inside the allowlists.
- `uv run pytest tests/engine tests/coord_watch -q` passes (the proof named in issue 1347 for the quiet tick and the single wake; the live run stays gate G3).

## Phase 5: Contract text, guide and chain map

## Task 12: Write the WC-16 and "Liveness supervision" contract text

Depends on: Task 10

Make the edits of DA-8 in src/superclaude/core/WORKER-CONTRACT.md (`### WC-16. Coordinator loop`, and `### Liveness supervision` under "The wait.", "Per type", "The sweep." and a new "Change watcher (issue 1347)" block after "Ask safety net (issue 980, decision 4)") and in docs/designs/orchestrator-mode.md (`### WC-16. Coordinator loop`), using the replacement texts of .dev/brainstorms/20261204-issue-757-sweep-outside-session/merged-requirements.md section 8 with the engine wording of DA-8. In WORKER-CONTRACT.md the wait command keeps `--timeout-ms 300000`. In tests/skills/test_worker_contract.py remove the pin 'The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep"' (it quotes text Edit 2 removes), replace the pin "Every coordinator start and wake runs `superclaude asks net-status`" (Edit 9 changes it to "start, wake and wait timeout" and adds `superclaude engine status`) with pins for start, wake, timeout and both status commands (P1), add pins for the new sentences derived from the file after the edit, and add the sentence-level parity test: each sentence that Edit 2 puts into `### WC-16. Coordinator loop` appears verbatim in both files, and "keeps that pass scheduled" and "Phase 1 adds this duty, not a scheduler." appear in neither. Run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and a test fails when one of the new sentences is removed from either file.
- Both files hold the `[SWEEP-CHANGE]` receiver rule (Edit 3 and 4) and the `superclaude engine status` start, wake and timeout rule (Edit 9); neither file contains `coord-watch set-run`, and `--timeout-ms 300000` is still in the wait command.
- The old "Every coordinator start and wake runs `superclaude asks net-status`" pin is gone and pins for start, wake, timeout, `superclaude asks net-status` and `superclaude engine status` pass (P1).
- `make verify-sync` passes, and `git status` shows nothing staged under `.claude/`.

## Task 13: Update the engine guide, the sweep command text and HOW-WE-WORK

Depends on: Task 10

Edit docs/developer-guide/sweep-engine.md: add the `coord_watch` row to the module table and the hand-off (`needs`, `upstream`) to the module contract section; change the follow-up table so FU-1, FU-2 and the wake send of FU-7 say "built in issue 1347, not switched on" and FU-4 says "documented in the runbook, install is owner gate G2"; add X-006 to the open items as not run; point to docs/developer-guide/sweep-engine-runbook.md. The sentence "Nothing starts `superclaude engine tick`" stays true until the owner's cutover and says so. Edit src/superclaude/commands/sweep.md (the sentence at line 22 about the coordinator's five-minute rule) to match the new WC-16. In src/superclaude/core/HOW-WE-WORK.md change only a sentence that contradicts the new WC-16; if that file changes, copy it byte for byte to plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md and re-run the level-table copy into src/superclaude/core/CLAUDE.md. Run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- The guide's module table lists three modules; the follow-up table rows for FU-1, FU-2, FU-4 and FU-7 carry the statuses above; nothing in the guide says the cron line is installed or X-006 was run.
- If HOW-WE-WORK.md changed, its plugin copy is byte-identical (`cmp` prints nothing) and the tests that check both copies pass; if it did not change, the task result says so.
- `make verify-sync` passes and `uv run pytest tests/skills -q -k "worker_contract or how_we_work"` passes.

## Task 14: Point the chain map rows that cite 757 at 1347

In docs/designs/issue-watcher-chain-map.md change every row that waits for the scheduled wake and cites issue 757 so it cites issue 1347 and says 1347 replaces 757. The lines that mention 757 when the plan was written are 118 to 121, 140, 141, 144 to 146, 171, 185, 189, 339, 348, 356, 370 and 385; the executor re-runs `grep -n 757` first and handles each hit, keeping a mention of 757 only where it is history (the closed issue, its pull request 1211). Correct the label "open with no design" in the gap row (line 370) to say the design is merged and the work is the engine's stage 2.

Acceptance criteria:
- `grep -n "#757\|issue 757" docs/designs/issue-watcher-chain-map.md` finds only history mentions, and each carries "replaced by 1347" or "closed".
- The rows HND-01 to HND-04, WRK-03, WRK-04, WRK-07 to WRK-09, MRG-07, CLS-01 and CLS-05 still appear and their link now points at issue 1347 (https://github.com/IronbellyOrg/IronClaude/issues/1347).
- Any test that reads the chain map (a search of tests/ for `issue-watcher-chain-map`) still passes.
