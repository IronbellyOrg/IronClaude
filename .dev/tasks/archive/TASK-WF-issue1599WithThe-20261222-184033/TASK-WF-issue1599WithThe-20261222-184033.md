---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issue1599WithThe-20261222-184033
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Wake the coordinator when a running worker goes quiet, and refuse detached background jobs

Source: ./source.md
Goal: A running Orca worker whose transcript shows no activity for more than 45 minutes sends the coordinator exactly one change wake (an inspection prompt, never a stall verdict); a Bash call that sets `run_in_background` and also hides its job behind a lone `&` is refused with a message that says how to fix it; the worker contract and the coordinator's liveness text say both; the dashboard reader is checked for the same row-shape blindness and the result is recorded.

## Constraints

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

## Phase 1: Publish the progress value from the sweep

## Task 1: Compute a progress value for running Orca rows

Edit `src/superclaude/cli/sweep/models.py`: add the constants `PROGRESS_ADVANCING = "advancing"`, `PROGRESS_QUIET = "quiet"`, `PROGRESS_UNKNOWN = "unknown"` and `QUIET_AFTER_S = 45 * 60` (a one-line comment says the number is the cap of `Deadline W` in `### Liveness supervision` of `src/superclaude/core/WORKER-CONTRACT.md`), and append the field `progress: str = PROGRESS_UNKNOWN` as the last field of the frozen dataclass `SessionRow` (every construction site passes keywords, so a default at the end breaks none).

Edit `src/superclaude/cli/sweep/classify.py`: add the pure function `progress_of(row, cls, ctx)` next to `_lifecycle` (the module reads no clock, so it uses `ctx.now`). It returns `unknown` unless the row has an Orca observation, its `lifecycle` is `running`, its class is not `C_WAITING` (a worker waiting on a person already wakes the coordinator), and `last_activity` is set and not later than `ctx.now`; otherwise it returns `quiet` when `ctx.now - last_activity` is greater than `QUIET_AFTER_S` seconds and `advancing` when it is not. In `classify_all`, in the loop that builds `ClassifiedRow` (the loop that calls `classify(row, ctx)`), replace the row with `replace(row, progress=progress_of(row, cls, ctx))` after `cls` is final, but only when `forced` is empty: a doubtful transcript join (any forced note) must leave the value `unknown`. Do not change `RULES`, `classify`, `_rule_working`, `_rule_idle` or any class count.

Acceptance criteria:
- A running Orca row joined to a transcript whose last record is exactly 45 minutes old has `progress` `advancing`; one second older it has `quiet`; a newer record on the same row gives `advancing` again.
- A row with no joined transcript, a settled row, a row classed `waiting on a person`, a person-started transcript row (no Orca observation) and a row with a forced join note all have `progress` `unknown`.
- Every existing class, rule, note and summary count in `tests/sweep/test_classify.py` is unchanged (that file keeps passing before its new tests of Task 3 are added); `SessionRow(` at the two construction sites in `classify_all` and in the `row()` helper of `tests/sweep/test_classify.py` still builds.
- `src/superclaude/cli/sweep/classify.py` still imports only the standard library and `.models`.

## Task 2: Publish `progress` in the sweep JSON

Depends on: Task 1

Edit `src/superclaude/cli/sweep/report.py`: add `"progress": r.row.progress` to the `dimensions` dict written by `_row_detail`, and `"progress": None` to the `dimensions` dicts of `pull_request_row` and `inbox_row`, so every row type carries the same five keys. Update the module docstring sentence that lists the dimension keys (`lifecycle`, `health`, `result`, `freshness`) to add `progress`. Do not add a column to the Sessions table and do not change any other report text: the markdown report stays as it is, and the wake text shows the value (Task 5).

Covers: REQ-1599001

Acceptance criteria:
- `to_json` rows of every kind (worker, transcript, pull request, inbox message) hold `detail.dimensions.progress`; for worker rows it is one of `advancing`, `quiet`, `unknown`, and it is `null` for pull request and inbox rows.
- The Sessions table, the class counts and the printed report text for an existing fixture are byte-for-byte unchanged.
- When the branch holds the issue 1614 fix (check with `git log` on `src/superclaude/cli/sweep/probes.py`: the row reader `_list_row_path` reads the top-level `workspace` field), running the shipped `superclaude sweep run` for this checkout, with the Orca identity variables unset and the output in a folder that command accepts, lists the coordinator Run on the `Scope:` line and classes running workers as Orca rows; the `Scope:` line and the command are copied into `./artifacts/t2-scope.md` whose first line is `result: works`. When the fix is absent the file's first line is `result: not run` and its second line says issue 1614 is not on the branch.

## Phase 2: Pin the sweep side with tests

## Task 3: Test the progress value in the classifier

Depends on: Task 2

Add tests to `tests/sweep/test_classify.py`, using its existing helpers (`make_ctx`, `orca`, `tail`, `sweep_input`, `run`, `by_id`), beside `test_the_lifecycle_the_change_watcher_reads_leaves_to_json_with_its_row`.

Covers: REQ-1599002

Acceptance criteria:
- A parametrized test pins the boundary: transcript age 44 minutes 59 seconds, exactly 45 minutes and 45 minutes 1 second give `advancing`, `advancing`, `quiet`; a second case with a newer last record gives `advancing` (resumed progress).
- Tests pin `unknown` for no joined transcript, a settled outcome, a terminal-ask row and a transcript-only person row. These tests pin the default and are not part of the failure check below.
- One test runs the same input with an old and a fresh transcript and asserts the class, rule, notes and `summary` counts are equal and, in the same test, that the two rows' `progress` values are `quiet` and `advancing` (quiet changes nothing but `progress`).
- One test reads `to_json` for a row whose transcript is older than 45 minutes and asserts `detail.dimensions.progress` is `quiet` and equals the row's `progress`.
- The tests that assert `advancing` or `quiet` (the boundary cases, the resumed case, the old-and-fresh case and the `to_json` case) each fail when the `replace(row, progress=...)` line of Task 1 is removed (the executor shows this once and records it in `./artifacts/t3-fails-without.md`); the `unknown` tests pass in both states.

## Task 4: Update the pinned dimension shapes and the watcher path pin

Depends on: Task 2

Update every test that pins the four dimension keys: `DETAIL_DIMENSION_KEYS` and the two expected dicts near `test_report.py` lines 2105 to 2136 in `tests/sweep/test_report.py` (and any pull request or inbox row expectation there), and the `dimensions` schema in `tests/sweep/test_cli_contract.py`. In `tests/sweep/test_watch_contract.py`, add the path `rows[].detail.dimensions.progress` next to `LIFECYCLE`: a presence check for every row of the payload, a value check (`advancing`, `quiet`, `unknown` or `None`), and the rename case, written the way the `LIFECYCLE` tests are, with a comment that the path is not in `WATCH_CONSUMED_FIELDS` because `contract.py` is outside this change (issue 1443 precedent) and that `tests/sweep/test_quiet_publication.py::test_on_a_quiet_tick_the_payload_is_this_ticks_scan_and_names_the_newest_pair` already shows a quiet tick hands the watcher the fresh scan. Leave the `TYPES` table of that file alone (it must keep the keys of `WATCH_CONSUMED_FIELDS`).

Covers: REQ-1599002

Acceptance criteria:
- `tests/sweep/` passes as a whole with the five-key dimensions.
- The progress-path tests in `tests/sweep/test_watch_contract.py` fail when `progress` is removed from the dimensions dict in `report.py` and pass with it.
- `src/superclaude/cli/sweep/contract.py` is unchanged and `test_every_watched_field_has_a_reader_type` still passes.

## Phase 3: Compare the progress value in the change watcher

## Task 5: Add progress to the fields the watcher compares

Depends on: Task 2

Edit `src/superclaude/cli/coord_watch/observation.py`: import `PROGRESS_ADVANCING` and `PROGRESS_QUIET` from `superclaude.cli.sweep.models` (the file already imports from that module, so a renamed constant breaks an import in the unit test); add `progress: str = PROGRESS_ADVANCING` as the last field of the frozen dataclass `Row`; add `"progress": self.progress` to `Row.fields()`; append `"progress"` to `FINGERPRINT_FIELDS`; make `_parse_row` read `dims.get("progress")` and store `PROGRESS_QUIET` only when the value is exactly `quiet` and `PROGRESS_ADVANCING` for anything else (absent, `unknown`, `advancing`, `None`, odd types), outside the validity clause so an old payload stays valid; make `observe` pass `progress=` to `Row`; and make `diff_fields` read a baseline record that has no `progress` key as `PROGRESS_ADVANCING` (an absent-key default for that one name), so a baseline file written before this change produces no change for a row that is not quiet. Update the module docstring where it lists the compared fields. Leave `changes.py`, `pending.py`, `state.py` and `module.py` unchanged: a progress-only difference is reported through the existing `class_changed` kind (`kind` is `result_changed` only for a `result`-only difference), whose wake line reads `class_changed <row id> {"progress":"advancing"} -> {"progress":"quiet"}`, and `class_changed` is not a kept obligation (`OBLIGATION_KINDS` in `pending.py`). Because `announce()` in `changes.py` copies `row.fields()` into the `to` value of every `new_row`, `pr_new` and `inbox_new` change, those changes now carry a `progress` key too; Task 6 updates the tests that pin that shape.

Covers: REQ-1599002

Acceptance criteria:
- `FINGERPRINT_FIELDS` is `class, waiting_kind, rule, policy, person_started, result, progress`, and `Row.fields()` holds exactly those names.
- Observing a payload whose row has `detail.dimensions.progress` `quiet` gives `Row.progress == "quiet"`; a payload with the key missing gives `advancing`, and `observe` returns a usable `Observation` for it.
- `diff_fields` of a stored record without a `progress` key against an `advancing` row is `[]`, and against a `quiet` row is `["progress"]`.
- `changes.py`, `pending.py`, `state.py` and `module.py` are unchanged, and the callers of `diff_fields` and `fold` (`detect` in `changes.py`, the tests in `tests/coord_watch/test_observation.py`) keep working.
- Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/module.py:1

## Task 6: Test the quiet-flip wake and update the pinned change shapes

Depends on: Task 5

Update `tests/coord_watch/test_observation.py`: the exact-tuple pin of `FINGERPRINT_FIELDS` (the test `test_cleaned_is_not_a_fingerprint_field_and_a_row_without_it_is_valid`) gets `"progress"` appended; add parse tests (`quiet`, `advancing`, `unknown`, absent key, odd value) through `observe`, and `diff_fields` tests for a record with and without a `progress` key. Update `tests/coord_watch/test_changes.py`: the exact `new_row` dictionary asserted near lines 119 to 131 (`result.changes[0] == {...}` with the six keys) gets `"progress": "advancing"` in its `to` value, and every other exact `fields()` or `to` expectation in that file, in `tests/coord_watch/test_pending.py` and in `tests/coord_watch/test_module.py` that fails only because of the new key gets the same update (the executor finds them by running the folder). Then add the new tests to `tests/coord_watch/test_changes.py` using its `row`, `obs`, `seeded`, `run` and `at` helpers (the `row()` helper gets a `progress` keyword that defaults to `advancing`).

Covers: REQ-1599002

Acceptance criteria:
- A seeded `working` row observed `quiet` creates a candidate and sends nothing on the first observation, sends exactly one `class_changed` change (its `from` is `{"progress": "advancing"}` and its `to` is `{"progress": "quiet"}`) on an observation at least `HYSTERESIS_S` later, and sends nothing on a third observation with the value unchanged (the quiet-flip wake test).
- A row that returns to `advancing` before confirmation sends nothing (revert), and one that returns after the wake sends one `class_changed` back to `advancing` and nothing more while the value is unchanged.
- A baseline record written without a `progress` key (built by deleting the key from a `fold` record) against an `advancing` row sends nothing.
- The existing new-row test near `test_changes.py` line 119 passes with `"progress": "advancing"` in the expected `to` value.
- The new tests fail when `"progress"` is removed from `FINGERPRINT_FIELDS` and pass with it (recorded once in `./artifacts/t6-fails-without.md`); the whole of `tests/coord_watch/` passes.

## Phase 4: Add the background-call gate

## Task 7: Write the gate script

Create `src/superclaude/hooks/scripts/block-detached-background.sh` (mode 755; the executor runs `chmod 755` on it), a PreToolUse(Bash) gate in the style of `src/superclaude/hooks/scripts/block-bare-python.sh` and `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: same decision contract (allow exit 0; block one message on stderr and exit 2; never exit 1; fail open on a missing `jq` or `awk`, input that is not JSON, a tool other than Bash, an empty command, or any scanner error), the input read once with `INPUT="$(cat ...)"`, and `jq` extracting `.tool_input.command` and `.tool_input.run_in_background`. The gate acts only when `run_in_background` is the boolean `true`. One small stateful `awk` scanner reads the command on stdin (never through `awk -v` or the environment) and reports a detached job when it finds a lone `&`: an unquoted, unescaped `&` that is not `&&`, not followed by `>` (`&>`, `&>>`), and not preceded by `>`, `<` or `|` (so `2>&1`, `>&2`, `<&0` and `|&` are not lone). The scanner tracks single quotes, double quotes with backslash escapes, `$'...'`, an unquoted backslash escape and a `#` comment that starts a word. A command that also has `wait` as the first word of a simple command (at the start, or after a newline, `;`, `&`, `&&`, `||`, `|`, `(` or `{`) is allowed (the jobs are joined, not detached); that exemption is for the whole command, wherever the `wait` stands. Write the known ceilings in the header comment, each in the form `shortcut: <the limit>, <when to upgrade>`: heredoc bodies and command-substitution bodies are scanned as ordinary text (a false block is possible), a `wait` command word anywhere in the command exempts the whole command (a `wait` that comes before the `&` still exempts it), a command run through `bash -c` or `eval` is not scanned. The block message is exactly these two lines on stderr: `DETACHED BACKGROUND JOB BLOCK: this call sets run_in_background and also puts a job behind a lone `&`, so the tracked task ends at once and nothing watches the job (WC-10).` and `Make the long command itself the background task: remove the `&` (and any setsid or nohup wrapper), keep run_in_background true, and write its output to a file that you read with a bounded wait (a time limit and a check that the process still runs).`

Acceptance criteria:
- The script exists with mode 755, passes `bash -n`, and starts with `#!/usr/bin/env bash`.
- Fed `{"tool_name":"Bash","tool_input":{"command":"nohup sleep 100 > out.log 2>&1 &","run_in_background":true}}` it prints the two-line message on stderr and exits 2; fed the same command with `run_in_background` false or absent it exits 0 with no output.
- Fed a background call whose only ampersands are `&&`, `2>&1`, `&>file`, `|&`, a quoted `'a & b'` or `"a & b"`, an escaped `\&`, a comment `# a &` or `$'a&b'`, it exits 0; fed `sleep 1 & wait` with `run_in_background` true it exits 0; fed `echo wait &` it exits 2.
- The header comment states the ceilings, and its `wait` ceiling matches the exemption described in this task (the whole command is exempt when `wait` is a command word anywhere in it).
- It reads no runtime id (session, dispatch or Run): its only input is the tool JSON on standard input.
- Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:342

## Task 8: Register the gate and list it for the installer

Depends on: Task 7

Edit `src/superclaude/hooks/hooks.json`: insert one `PreToolUse` registration `{"matcher": "Bash", "hooks": [{"type": "command", "command": "~/.claude/hooks/block-detached-background.sh", "timeout": 3}]}` directly after the `require-orca-worktree-agent.sh` registration, so the `launch-level-guard.sh` registration stays second to last and `launch-job-identity.sh` stays last. Edit `src/superclaude/cli/install_hooks.py`: add `"block-detached-background.sh"` to `_FRESHNESS_SCRIPTS` after `require-orca-worktree-agent.sh`, with a comment in the style of its neighbours (PreToolUse(Bash) gate, exit 2, fails open). Do not add the script to `plugins/superclaude/hooks/` (the plugin copy is a hand-kept partial copy and the newer `ask-format-check.sh` is not in it either). Then, only when the plan approval the executor received names `tests/cli/test_install_hooks.py` as an allowed exception, add the name `"block-detached-background.sh"` to the script-name list of the installer fixture in that file (the list that ends with `"ask-format-check.sh"`): this one line is outside the allowed test folders and is needed because `_copy_scripts` in `src/superclaude/cli/install_hooks.py` reports a failed copy for a listed script that has no source file. When the approval does not name it, make no edit to that file, stop after the two edits above and end the message with a `DECISION NEEDED:` line that names `tests/cli/test_install_hooks.py`, the one line and the reason. Run `make sync-dev` so `.claude/hooks/` gets the copy (never staged).

Acceptance criteria:
- `src/superclaude/hooks/hooks.json` parses as JSON, holds exactly one registration whose command is `~/.claude/hooks/block-detached-background.sh`, with matcher `Bash` and timeout 3, on `PreToolUse` only.
- `_FRESHNESS_SCRIPTS.count("block-detached-background.sh") == 1`, and every script file under `src/superclaude/hooks/scripts/` is in the list (the check that `make verify-sync` runs under `=== Installer Registration ===` passes).
- With the exception approved: `tests/cli/test_install_hooks.py` passes with the extra fixture name and is the only file outside the allowed list that changed; without it: that file is unchanged and the stop message above is the executor's last output of the task.
- `plugins/superclaude/hooks/hooks.json` is unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:342

## Phase 5: Test and pin the gate

## Task 9: Test the gate script

Depends on: Task 7

Create `tests/hooks/test_block_detached_background.py` in the style of `tests/hooks/test_require_orca_worktree_agent.py` (the real script run with a JSON payload on standard input and `HOME` inside `tmp_path`; a `BLOCKED` and an `ALLOWED` table of commands; the exact message pinned).

Covers: REQ-1599002

Acceptance criteria:
- Blocked cases (all with `run_in_background` true): a trailing `&`, `setsid nohup cmd > f 2>&1 &`, `( cmd ) &`, `cmd & other`, newline-separated `cmd &` on a later line, `{ cmd; } &`, a lone `&` after a `&&` chain, and `echo wait &`; each exits 2 with the exact two-line message.
- Allowed cases: the same commands with `run_in_background` false or absent; `a && b`, `cmd 2>&1`, `cmd >&2`, `cmd &> f`, `a |& b`, quoted and escaped ampersands, a comment, `$'a&b'`, and `sleep 1 & wait`; each exits 0 with empty stderr.
- Fail-open cases exit 0: input that is not JSON, empty input, a tool name other than Bash, no `command`, and a `PATH` with no `jq`.
- The gate test fails when the script's lone-ampersand detection is disabled (recorded once in `./artifacts/t9-fails-without.md`) and passes with the script as written.

## Task 10: Test the gate registration and update the pinned Bash command sets

Depends on: Task 8, Task 9

Add the registration tests to `tests/hooks/test_block_detached_background.py` in the style of `tests/hooks/test_ask_format_check_registration.py`: one `PreToolUse` entry with matcher `Bash` and timeout 3, no entry on another event, the script in `_FRESHNESS_SCRIPTS` once, and file mode 755. Update `test_existing_bash_registrations_stay_and_identity_hook_stays_last` in `tests/hooks/test_launch_level_guard_registration.py`: the expected command set for the `src` file gains `~/.claude/hooks/block-detached-background.sh` while the `plugin` file's set stays as it is (make the expected set depend on the parametrized name); the assertions that `launch-job-identity.sh` is last and the guard is second to last stay. Update the second pin of the Bash command set, in `tests/hooks/test_freshness_subagent_start_policy.py` (the `bash_commands == {...}` assertion near lines 106 to 116 and the comment above it, which names the three registered Bash gates): add `~/.claude/hooks/block-detached-background.sh` to the expected set and name the new gate in the comment.

Covers: REQ-1599002

Acceptance criteria:
- `tests/hooks/` passes as a whole, including `tests/hooks/test_launch_level_guard_registration.py` for both the `src` and the `plugin` parameter and `tests/hooks/test_freshness_subagent_start_policy.py`.
- The registration test fails when the `hooks.json` entry of Task 8 is removed and passes with it.
- `tests/cli/test_install_hooks.py` (when the Task 8 exception was approved) and `tests/hooks/test_ask_format_check_registration.py` still pass.

## Phase 6: Say it in the contract and check the dashboard reader

## Task 11: Check the dashboard reader for the same row-shape blindness

Read `src/superclaude/cli/observe/parse.py` (the verified-key table that reads `resource.worktreeId`, `projection.workspace.id` and the other `resource` and `projection` keys) and `src/superclaude/cli/observe/adapter.py` (the `WORKER_LIST_TEMPLATE` argv, which has no `--full`), and read the top-level keys of one current worker-list row from the installed Orca with a read-only call (`orca orchestration worker-list --json --limit 1`, then `jq` on the first worker's keys). Change no source file: the dashboard reader is outside the allowed files and the source says this task is a check only.

Acceptance criteria:
- `./artifacts/t11-dashboard-reader.md` has the first line `dashboard reader result: blind`, `dashboard reader result: not blind` or `dashboard reader result: not run`, then the keys the current Orca row carries, the keys `parse.py` reads, and the `parse.py` and `adapter.py` line ranges read; `not run` names the reason (for example Orca not available) and carries no key list.
- When the result is `blind`, the file ends with one sentence naming the follow-up for the coordinator to file (the executor files nothing and posts nothing).
- No file under `src/` or `tests/` changes in this task.

## Task 12: State the rules in the worker contract

Depends on: Task 8

Edit `src/superclaude/core/WORKER-CONTRACT.md` (installed to `~/.claude/WORKER-CONTRACT.md`, the one source). First, append one sentence to the end of the WC-10 bullet (`- **WC-10. Liveness during long waits.**`), leaving its existing sentences word for word (`tests/skills/test_worker_contract.py` pins `at the cadence its preamble sets` and `split into waits of at most 4 minutes`): a Bash call that starts a long job makes the job itself the background task (`run_in_background` true) and never hides it behind a lone `&` inside the command, because the tracked task then ends at once and nothing is left to watch; the detached-background gate hook refuses that form. Second, add one bullet under `**The sweep.**` in `### Liveness supervision`, after the `Starting values` bullet: when a worker says it waits on a background run, the coordinator checks on each later wake that the process still runs and when the output file the worker named last changed (a `stat` of that file and a process check), not the screen text; the same bullet says this read-only check of that output file is the one stated exception to the sentence of WC-11 that the liveness `stat` reads only the worker's own contract path and report directory, that the exception covers only the output file the worker said it waits on and the process check, and that it is an L1 probe (read-only) (G1); a `[SWEEP-CHANGE]` wake whose change shows `progress` moving to `quiet` is an inspection prompt for that check (one L1 probe), never a stall verdict, because only Orca's stall proofs make a worker stalled; a wake that shows `progress` moving back to `advancing` needs no action. Do not edit `### WC-16. Coordinator loop`, the 45-minute cap sentence or any other text. Then run `make sync-dev`, and run the repository's lint, verify-sync and the tests named in the acceptance criteria.

Covers: REQ-1599003, REQ-1599004

Acceptance criteria:
- `git diff` on `src/superclaude/core/WORKER-CONTRACT.md` shows only the one appended WC-10 sentence and the one new bullet; `tests/skills/test_worker_contract.py` passes unchanged.
- The new WC-10 sentence and the new Liveness bullet contain no backticked span that ends in `.sh`, `.py`, `.js`, `.ts`, `.rb` or `.pl`, so `tests/skills/test_worker_contract.py` passes unchanged (F1).
- The new Liveness bullet names the read-only output-file check as the one stated exception to the WC-11 sentence that the liveness `stat` reads only the worker's own contract path and report directory, limited to the output file the worker named and the process check, so WC-11 (unedited) and the new bullet do not contradict (G1).
- The repository's lint target and its verify-sync target (which names the installer list check) pass after `make sync-dev`, and the tests of `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`, `tests/cli/test_install_hooks.py` and `tests/skills/test_worker_contract.py` pass; the launch prompt's regression gate saves their output under `.dev/issues/1599/`, so this task writes no log file.
- The paths changed in the working tree (`git status --short`, ignoring `.dev/`) are only the files this plan names, plus the one `tests/cli/test_install_hooks.py` line of Task 8 when the plan approval allowed it.
- This plan makes no commit, push or pull request: the pull request goes through `/sc:pr-submit --monitor 3` under the launch prompt's submit steps, after the coordinator's go, and its URL starts with the fork's pull request address.
- The executor's completion message to the coordinator (the `worker_done` body and the final chat message, never the three-line result file) says which of the submit steps ran and gives the D3 sentence: drop the coordinator's own timed sweep only after a quiet wake has reached it in a live run, until then it stays.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:49
