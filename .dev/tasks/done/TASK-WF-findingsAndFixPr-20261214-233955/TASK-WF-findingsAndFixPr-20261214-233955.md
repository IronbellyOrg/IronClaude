---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-findingsAndFixPr-20261214-233955
version: "1"
priority: Medium
created_date: "2026-12-14"
---

# Sweep engine stage 2: idle Runs, the coordinator Run and a quiet fingerprint

Source: ./source.md
Goal: The cron sweep tick scans only Runs active in the last 7 days and completes inside its 90 s budget; the change watcher finds the coordinator Run named `COORD-<RepoName>` itself and sends to it whatever the scan's `scope.runs` holds; and the quiet fingerprint no longer changes when only the order of `sources`, `rows` or notes, or the note "timestamp in the future", changes. The owner approved all three changes (7-day cutoff: "yes"; build all three, with their tests and docs).

## Constraints

- Keep the 90 s sweep budget and its pins unchanged: `Budget` in `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py` (the two 90 s assertions), and `tests/engine/test_registry_modules.py` (the 190 s sum). Do not touch `QUIET_FINGERPRINT_FIELDS` or `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`; their pin in `tests/sweep/test_watch_contract.py` stays green.
- The cutoff never drops a ledger entry that has the reason `live_worktree` or `hook_added`. The first is the owner-approved exception for a live worktree. The second is an addition that the source does not state: `add_run` in `src/superclaude/cli/sweep/ledger.py` gives a Run that was just restarted by the hook the reason `hook_added` and a fresh `added_at` but keeps its old `last_active_at`, so without the exception a restarted Run would drop. Report it as a deviation from the source text.
- The age check is the function `entry_recent` in `src/superclaude/cli/sweep/ledger.py`, not `ledger_entry_recent` in `src/superclaude/cli/sweep/scope.py` as the source note names it: `scope.py` imports only the standard library, while the check needs `STALE_TASK_DAYS` and `_as_dt` from `ledger.py` (which imports `click` and the engine modules). Report it as a deviation from the source text, with this reason.
- The source note says `observe()` takes the Run id as an argument. The plan instead leaves the Run out of `observe` and sets it in the module's `process` stage, so the payload checks still run before the Run lookup (an invalid scan stays `input_unusable` whatever the lookup says, as today) and `Observation` keeps its shape for `src/superclaude/cli/coord_watch/pending.py` and `changes.py`. Report it as a deviation from the source text, with this reason.
- A ledger entry with no usable `last_active_at` (a ledger written before this change, or a Run added by hand) is dropped only when its existing flag `stale_open_tasks_only` is true. Worker times (`worker-show`) are not part of "last active".
- The watcher's lookup of the coordinator Run adds exactly two read-only argvs to its allowlist: `orchestration run-list --json` and `git -C <root> remote get-url origin`. Nothing else is added, and the send argv of `WATCH_SEND` is unchanged. Missing, ambiguous and unreadable all end the tick with the existing token `run_mismatch`: no send, no state change.
- Existing pins change only where the design changes on purpose, and only in the files the tasks name. Tests that pin the old exactly-one-Run rule are rewritten, not deleted.
- Out of scope: the cron line, the host, X-006, switching the wake on, the 90 s budget, reading `git status` in parallel, a timing record in the report, and `/usr/local/bin/superclaude`. The documents keep saying that stage two (the wake) is not switched on.
- Use `uv run` for every Python command and `uvx ruff@0.15.20` for lint and format checks (the version CI uses).

## Phase 1: The ledger records and applies a 7-day inactivity cutoff

## Task 1: Write `last_active_at` on every built ledger entry

Edit `decide()` in `src/superclaude/cli/sweep/ledger.py`. It already holds each Run row (`run-list`: `created_at`, `updated_at`) and that Run's Tasks (`task-list`: `created_at`, `completed_at`), and it already has the parser `_as_dt` and `iso_utc`. Add a small helper that returns the latest parsed time among the Run's `updated_at`, the Run's `created_at` (only when `updated_at` is missing or unparseable), and every Task's `created_at` and `completed_at`; a value that does not parse is ignored. `decide()` writes the result into each entry as `last_active_at` (an ISO UTC string through `iso_utc`), or leaves the key out when nothing parses. Make no new Orca call: `build_ledger` already passes the Runs and Tasks. Entries from `merge_hook_entries` and `add_run` are not changed.

Acceptance criteria:
- Every entry that `decide()` returns carries `last_active_at` equal to the latest of the Run's `updated_at` and its Tasks' `created_at` and `completed_at`; with no `updated_at` it uses `created_at`; with nothing parseable the key is absent and no exception is raised.
- Tests in `tests/run_ledger/test_rules.py` (it already builds entries through `decide_one`): the latest time wins when a Task completed after the Run's `updated_at`; an unparseable Task time is ignored; a Run with a live worktree and no Tasks still gets a value; the existing tests in that file stay green.
- `merge_hook_entries` and `add_run` keep working on an entry that has `last_active_at` (a rebuilt row keeps it and gains `hook_added`); a test in `tests/run_ledger/` shows the field survives that merge.
- `uv run pytest tests/run_ledger tests/sweep -q` passes. Mutation check: make `decide()` stop writing the field and the first new test fails.

## Task 2: Add the `entry_recent` predicate to the ledger module

Depends on: Task 1

In `src/superclaude/cli/sweep/ledger.py`, next to `STALE_TASK_DAYS` and `_stale_flag`, add `entry_recent(entry, now)`, which returns True when a ledger entry should still be swept. Rules, in this order: a non-dict entry is kept; an entry whose `reasons` list holds `live_worktree` or `hook_added` is kept; an entry whose `last_active_at` parses is kept only when `now` minus that time is at most `STALE_TASK_DAYS` days (reuse that constant, there is no second rule); an entry with no usable `last_active_at` is dropped only when `stale_open_tasks_only` is True. `now` is the scan time. Add `IDLE_DAYS = STALE_TASK_DAYS` only if a second name makes a call site clearer; otherwise use the constant.

Acceptance criteria:
- Tests in `tests/run_ledger/test_rules.py` or a new `tests/run_ledger/test_recent.py`, named after the owner's two examples: a Run created 30 days ago and last active 5 days ago stays; a Run created 15 days ago and last active 10 days ago drops.
- A Run with a live worktree and 30 idle days stays; a Run with the reason `hook_added` and 30 idle days stays; an entry with no `last_active_at` follows `stale_open_tasks_only` (True drops, False and None stay); an unparseable `last_active_at` is treated as absent; an entry exactly 7 days old stays.
- `uv run pytest tests/run_ledger -q` passes. Mutation check: make the function return True always and the drop tests fail.

## Task 3: Apply the cutoff in the sweep's Run selection and say how many Runs it left out

Depends on: Task 2

Edit `_build_context` in `src/superclaude/cli/sweep/commands.py` (the ledger fallback that builds `runs` from `data["runs"]`) so an entry is kept only when `ledger_entry_in_scope(entry, scope)` and `ledger.entry_recent(entry, now)` both hold, and count the entries that were in scope but not recent. Give `ledger.source_line(data, now)` in `src/superclaude/cli/sweep/ledger.py` a third argument, the number left out (default 0), and append " . N Runs idle over 7 days left out" only when N is above 0, so the cut is never silent and existing header text is unchanged when nothing is dropped. `source_line` has one caller, `_build_context`. Do not change `ledger_entry_in_scope` or `src/superclaude/cli/sweep/scope.py`.

Acceptance criteria:
- Tests in `tests/sweep/test_module_stages.py`, next to the existing pin that says what `--run` does today (its fallback test): with no Orca identity and a 16-entry ledger fixture shaped like the live one (2 entries with a live worktree and recent activity, 3 with no worktree id and recent Tasks, 11 idle for more than 7 days), `scope.runs` holds exactly the 5 recent Runs and the header line says "11 Runs idle over 7 days left out".
- The existing pins stay green unchanged: `tests/sweep/test_scope.py` (an entry with an empty `live_worktree_ids` list is still kept by `ledger_entry_in_scope`) and the ledger-fallback test in `tests/sweep/test_module_stages.py`; a ledger with entries that have no `last_active_at` behaves as before except for entries whose `stale_open_tasks_only` is True.
- A test in `tests/sweep/test_report.py` or `tests/run_ledger/` for `source_line`: unchanged text when the count is 0, the extra clause when it is above 0, no exception when `generated_at` does not parse.
- `uv run pytest tests/sweep tests/run_ledger -q` passes. Mutation check: remove the `entry_recent` call from `_build_context` and the 16-entry test fails.

## Phase 2: The change watcher finds the coordinator Run itself

## Task 4: Extract the pure parts of the project Run lookup in the ask relay

Edit `src/superclaude/cli/asks/relay.py`. `discover_project_run` (reads `orchestration run-list --json` and the repo name, then matches `COORD-<RepoName>`) and `origin_repo_name` mix the process calls with logic. Extract two functions that start nothing: `repo_name_from_origin(stdout)`, returning the same `(name, cause)` pair `origin_repo_name` returns, built on `parse_origin` and its existing messages; and `project_run_from_reply(code, out, name)`, returning a `Discovery`, holding exactly the validation and matching of the current function (exit code, JSON, `ok` true, a `result.runs` list, malformed rows, the legacy row skipped, `OBJECTIVE_PREFIX` plus the name matched through `_names_project`, exactly one gives `found`, none `missing`, two or more `ambiguous`, every failure `unreadable`, every message naming `--run`). `discover_project_run` and `origin_repo_name` call them and behave exactly as before. Keep `_names_project` and `OBJECTIVE_PREFIX` where they are.

Acceptance criteria:
- `tests/asks/test_run_discovery.py` passes unchanged, and so do the pins on this file: `tests/engine/test_callsite_inventory.py` (still one `read_runner` site in `discover_project_run` and one `subprocess.run` site in `origin_repo_name`), `tests/engine/test_callsite_static.py` (the single `git` literal is still found in `relay.py`) and `tests/engine/test_allowlist_asks.py`.
- New direct tests in `tests/asks/test_run_discovery.py` for the two extracted functions: one match, none, two matches, `COORD-IronClaude-tools` not matching `IronClaude`, another project's `COORD-` Run ignored, a malformed row, a nonzero exit, not JSON, `ok` not true, no `runs` list, and an origin URL that is not a GitHub URL.
- `uv run pytest tests/asks tests/engine -q` passes.

## Task 5: Give the watcher two read policies, a read runner and a wider module allowlist

Edit `src/superclaude/cli/coord_watch/policy.py` and `src/superclaude/cli/coord_watch/module.py` (`SPEC`). Add `WATCH_READ_ORCA = Policy((("orchestration", "run-list", "--json"),))`; `WATCH_READ_GIT = Policy((("-C", "<root>", "remote", "get-url", "origin"),), {"<root>": an absolute-path pattern with no NUL})` (the arguments after `git`, as `ASK_READ_GIT` is written in `src/superclaude/cli/asks/policy.py`); `WATCH_ORCA`, one `Policy` whose templates are `WATCH_SEND.templates` plus `WATCH_READ_ORCA.templates` with the placeholders of `WATCH_SEND`; and `read_runner = checked_runner(WATCH_READ_ORCA, lambda: orca.orca_runner)` beside the existing `send_runner`. `SPEC.allowlist` becomes `Allowlist(orca=WATCH_ORCA.templates, git=WATCH_READ_GIT.templates, check_orca=partial(check, WATCH_ORCA), check_git=partial(check, WATCH_READ_GIT))`. Update the docstrings of both files: the watcher is one send argv plus two reads, no longer "the one argv". `WATCH_SEND` and `send_runner` do not change.

Acceptance criteria:
- `tests/engine/test_registry_modules.py` (`test_the_coord_watch_spec_values`) now pins `spec.allowlist.orca == WATCH_ORCA.templates` and `spec.allowlist.git == WATCH_READ_GIT.templates`.
- `tests/engine/test_zero_invocation.py` gains cases, in the style of its existing `WATCH_OK` cases: the exact `run-list` argv reaches the shared runner once through `read_runner`; each runner refuses the other's argv (the send argv through `read_runner`, the run-list argv through `send_runner`); `read_runner` refuses `orchestration run-list` with an extra flag or without `--json`, a different subcommand, and a write verb; the read runner is read at call time like `send_runner`.
- `WATCH_READ_GIT` accepts `-C /abs/path remote get-url origin` and refuses a relative root, another subcommand, an extra token and `-c` options; a test in `tests/engine/test_allowlist_asks.py` style (new `tests/engine/test_allowlist_watch.py`) shows it.
- `tests/engine/test_callsite_inventory.py`: `test_the_checked_runners_are_built_over_their_policies...` expects `built("coord_watch/policy.py")` to hold both `send_runner` and `read_runner` (F-02); Task 6 registers the lookup's process call sites.
- `uv run pytest tests/engine -q` passes.

## Task 6: Add the coordinator-Run lookup to the watcher and register its call sites

Depends on: Task 4, Task 5

Add `src/superclaude/cli/coord_watch/target.py` with `find_coordinator_run(ctx)`, returning a `Discovery` (`found`, `missing`, `ambiguous` or `unreadable`) from `superclaude.cli.asks.relay`. It: returns `unreadable` ("not enough time left") when `call_timeout(ctx, ORCA_TIMEOUT_SECONDS)` is below the Orca timeout, as `send_wake` in `src/superclaude/cli/coord_watch/send.py` does, so a tick with under 30 s left ends `run_mismatch` with the lookup message "not enough time left", no send and no state change (F-03); reads the repo name by running `git -C <ctx.root> remote get-url origin` through `subprocess.run` with no shell, a 10 s timeout, `check=False`, and the argv checked against `WATCH_READ_GIT` first, then `repo_name_from_origin`; reads the Runs through `read_runner(["orchestration", "run-list", "--json"])`; and returns `project_run_from_reply(code, out, name)`. `OSError` other than `ArgvRejected`, `subprocess.SubprocessError` and an unusable origin become `unreadable` with a message naming the cause; `ArgvRejected` is re-raised, as in `send_wake` (a bug here, never retried). It never creates or binds a Run and starts nothing else.

Acceptance criteria:
- New `tests/coord_watch/test_target.py` (patch `orca.orca_runner` and `subprocess.run` as `tests/engine/test_callsite_inventory.py` does): found with 5 Runs in the scan; found when the coordinator Run is not among them; missing; ambiguous; `COORD-IronClaude-tools`; another project's `COORD-IronOrca` Run; a malformed Run row; unreadable `run-list` (nonzero exit, not JSON, timeout); unreadable origin (git failure, not a GitHub URL, timeout); not enough time left starts no process; the argv it runs is exactly `["git", "-C", str(root), "remote", "get-url", "origin"]` and `["orchestration", "run-list", "--json"]`.
- `tests/engine/test_callsite_inventory.py` is updated on purpose: `POLICIES` gains `watch_read` and `watch_git`; `CALLS` gains `("coord_watch/target.py", "find_coordinator_run", "read_runner", 1): "watch_read"` and the `subprocess.run` site as `"watch_git"` (with the same drop-the-leading-`git` handling that `"git"` has in `problems()`); a new real-caller test shows the lookup's argvs fit the two policies, and the existing self-test that a path outside the table fails still passes.
- `tests/engine/test_callsite_static.py` is updated on purpose: the watcher literals fit the send policy or the two read policies, the count in `test_every_watcher_literal_argv_fits_the_wake_policy` becomes the real number of argv literals, and `test_the_git_call_is_seen_here_and_is_the_only_one` expects the `relay.py` git call and the `target.py` git call, nothing else.
- `uv run pytest tests/coord_watch tests/engine tests/asks -q` passes. Mutation check: let the lookup return the first Run it sees and the "two Runs" and "other project" tests fail.

## Task 7: Send to the coordinator Run and stop requiring exactly one Run in `scope.runs`

Depends on: Task 6

Edit `src/superclaude/cli/coord_watch/observation.py`: `observe` no longer returns `run_mismatch` when `scope.runs` does not hold exactly one Run (it still requires `scope.runs` to be a list of strings, else `input_unusable`), and the `Observation` it builds has an empty `run` that the module fills. Edit `src/superclaude/cli/coord_watch/module.py`: `process` (the stage whose docstring already says a Run id that cannot be a send target is a Run problem) calls `find_coordinator_run(ctx)` when it holds a valid `Observation`; anything but `found`, or a Run id that does not fully match `RUN_ID_RE`, gives `Unusable(RUN_MISMATCH, <kind>)`; `found` gives the `Observation` with `run` set (`dataclasses.replace`). `output` keeps ending a `RUN_MISMATCH` tick before any state is read or written, and adds the lookup kind and message to the payload (`{"outcome": "run_mismatch", "event_id": None, "detail": ...}`). Event ids and `pending.tick` are unchanged: they take `obs.run` as before. Update the module docstring (reason tokens: `run_mismatch` now means the coordinator Run was not found, was ambiguous or could not be read).

Acceptance criteria:
- `tests/coord_watch/test_observation.py`: `test_no_run_or_several_runs_is_run_mismatch` becomes "any number of Runs, including none, is accepted by `observe`"; a non-list `scope.runs` is still `input_unusable`; the other tests in the file pass with the changed `Observation.run`.
- `tests/coord_watch/test_module.py`: the `world` fixture answers `run-list` and the origin read, and its `calls` list is filtered to sends where the tests mean sends; new tests: a scan with 5 Runs and one `COORD-<Repo>` Run gives no `run_mismatch` and the send goes to that Run (`--to run:<id>`); the coordinator Run absent from `scope.runs` is still found; missing, ambiguous and unreadable each give `run_mismatch` with no send and no `watch.json` written (replacing `test_no_single_valid_run_is_run_mismatch_with_no_send_and_no_state`); an invalid scan with a failing lookup still gives `input_unusable` (the payload checks come first).
- `test_a_send_skipped_for_lack_of_time_is_send_uncertain_and_starts_nothing` (5 s left) is rewritten to assert `run_mismatch`, the pending state unchanged and no send (F-03); the send-skip coverage stays at the sender level in `tests/coord_watch/test_send.py`.
- The tests that run the real module through the engine are updated so they pass and still prove "no model, no extra command": `tests/engine/test_quiet_tick.py` (its fake Orca answers `run-list` with the coordinator Run; its `git` shim answers `remote get-url origin` with a GitHub URL and the two assertions that no shim ran, near lines 152 and 319, allow exactly that one read and nothing else; sends are read from the log with the `run-list` calls filtered out), `tests/engine/test_cli.py` (coord_watch with a stub sweep), and `tests/engine/fake_modules.py` if its stub scan needs it.
- Mutation check: make `process` skip the lookup and use `scope.runs[0]`, and the 5-Run test fails. `uv run pytest tests/coord_watch tests/engine tests/sweep tests/asks -q` passes.

## Phase 3: The quiet fingerprint ignores order and the future note

## Task 8: Normalize a copy of the scan before the quiet fingerprint is taken

Edit `fingerprint` in `src/superclaude/cli/sweep/contract.py` (and add a private helper there). Before `field_values` runs, build a copy of `data` in which `rows` is stably sorted by `row_id`, each row's `notes` list is sorted and has `NOTE_FUTURE` (from `src/superclaude/cli/sweep/classify.py`, which imports only the standard library and `.models`) removed, and `sources` is stably sorted by `(name, unscanned)`. Sort whole rows and whole sources, never each path alone, so two rows that swap their classes still change the hash. Sort keys use only fields in `QUIET_FINGERPRINT_FIELDS`, so a change outside them still cannot change the result. Do not change `QUIET_FINGERPRINT_FIELDS`, `WATCH_CONSUMED_FIELDS` or `field_values`, and do not mutate the input.

Acceptance criteria:
- Tests in `tests/sweep/test_quiet_publication.py` (it already holds the fingerprint tests `test_the_real_to_json_gives_equal_quiet_fingerprints_for_two_scans_at_different_times` and `test_the_fingerprint_reads_only_the_listed_paths`, both still passing): the same scan with `sources` and `rows` reordered and the note "timestamp in the future" moved to another row gives equal fingerprints; two rows swapping their classes give different fingerprints; a row gaining `NOTE_CONTRACT_UNREADABLE` gives a different fingerprint; a changed `sources[].unscanned` text gives a different fingerprint; six shuffled copies of one scan give six equal fingerprints (the LC3 shape).
- A test in `tests/sweep/test_watch_contract.py` or `tests/coord_watch/test_observation.py` pins that `NOTE_FUTURE` is not in the watcher's `UNREAD_NOTES` (`src/superclaude/cli/coord_watch/observation.py`), so dropping it hides nothing the watcher acts on; the pin at `tests/sweep/test_watch_contract.py` that the quiet paths are a subset of the watcher's paths stays green.
- The input is not changed (a test compares it before and after). `uv run pytest tests/sweep tests/engine -q` passes. Mutation check: remove the sort and the reorder test fails.

## Phase 4: The documents say what the code now does

## Task 9: Rewrite the ledger guide for the 7-day rule

Depends on: Task 3

Edit `docs/user-guide/run-ledger.md`. Replace the sentence in the bullet beginning "It is rebuilt from scratch every time" that says "No age cutoff exists ... so the owner can decide on a cutoff" with the rule: each built entry carries `last_active_at` (the latest of the Run's `updated_at` and its Tasks' `created_at` and `completed_at`); the sweep leaves out a Run idle for more than 7 days unless it holds a live worktree or was just added by the hook; an entry without the field follows the `stale_open_tasks_only` flag; and the plain sentence "A Run idle for more than 7 days drops out of sweep reports even with unfinished Tasks". Also update the list of why a Run is kept so it does not promise that a Run with an old unfinished Task stays in the sweep, mention that the sweep header counts the Runs left out, and update the `--dry-run` sentence. Check `docs/user-guide/orchestrator-mode.md` (the `--run` row of the options table, about line 53, and the sweep section that says which Runs it reads); change it only where it describes the ledger fallback as taking every ledger Run.

Acceptance criteria:
- `docs/user-guide/run-ledger.md` no longer contains the sentence "No age cutoff exists", states the 7-day rule, the two exceptions, the fallback for entries without `last_active_at`, and the consequence sentence above.
- `docs/user-guide/orchestrator-mode.md` is changed only if it described the fallback, and says the same thing as the ledger guide when it is.
- `uv run pytest tests/docs tests/sweep tests/run_ledger -q` passes; `make lint` passes.

## Task 10: Update the engine guide for the lookup, the allowlist and the reason token

Depends on: Task 7

Edit `docs/developer-guide/sweep-engine.md`. In the paragraph "The hand-off (issue 1347)" define `run_mismatch` (it is listed but defined nowhere): the coordinator Run named `COORD-<RepoName>` was not found, was ambiguous (two or more), could not be read or there was no time to look (F-03), so nothing is sent; say that the watcher finds that Run itself through `orchestration run-list --json` and `git -C <root> remote get-url origin`, so the number of Runs in the scan no longer matters, and that the lookup also finds a coordinator Run idle for more than 7 days. In the table "Read-only policies, one per caller" change the change-watcher row (or add one) from the one send argv to the send argv plus the two read argvs, naming `WATCH_READ_ORCA`, `WATCH_READ_GIT` and `read_runner` in `src/superclaude/cli/coord_watch/policy.py`. Where the guide says an identity-less tick takes the Run ledger (the cutover step 1 paragraph and the schedule text), add that the ledger fallback leaves out Runs idle for more than 7 days and cite `docs/user-guide/run-ledger.md`. Update any open item that names the Run choice or says the watcher needs exactly one Run.

Acceptance criteria:
- `run_mismatch` is defined in the guide; the allowlist table lists the two new reads; no sentence in the guide still says the watcher needs exactly one Run in `scope.runs` or that the watcher has one argv only.
- The guide still says the wake is not switched on.
- `uv run pytest tests/docs tests/engine -q` passes.

## Task 11: Update the runbook's wake steps and its second blocker

Depends on: Task 7

Edit `docs/developer-guide/sweep-engine-runbook.md`. In the results table row "Wake enabled (G3)", the "second blocker" text (the cron sweep's `scope.runs` holds 14 Runs and the watcher needs exactly one) is replaced by what is now true: the watcher finds the `COORD-<RepoName>` Run itself, and the Run ledger fallback leaves out Runs idle for more than 7 days; X-006 still has to be re-run with `--from coord-watch`, so the wake stays not enabled. In the Cron cutover section, the precondition bullet that says `superclaude sweep ledger` has run gets the 7-day rule in one sentence, and the stage-two steps get one new read-only check, before the owner's go for stage two: "the watcher finds the coordinator Run" (F-01). It is two commands: `git -C <checkout> remote get-url origin` gives the repo name, and `orca orchestration run-list --json` must show exactly one Run whose objective starts with `COORD-<RepoName>`. The match is case-sensitive and the name must end at a character that is not a letter, digit, dot, underscore or hyphen, so `COORD-IronClaude-tools` does not match `IronClaude`. Run no `engine tick` before the owner's go. Do not change any `x006-*` fenced block or the exact send argv.

Acceptance criteria:
- The "Wake enabled" row no longer says the watcher needs exactly one Run; it states the new finding and that X-006 is not yet re-run.
- The new check names two read-only commands and contains no `engine tick` (F-01), and `tests/engine/test_runbook.py` passes (it parses the fenced blocks and the exact send argv).
- The new check starts no send (F-01).
- `uv run pytest tests/docs tests/engine -q` passes; `make lint` and `make verify-sync` pass.
