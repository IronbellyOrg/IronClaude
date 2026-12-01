---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planWorkPackageW-20261201-051229
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# W1 (issue 950): ship the log-only skeleton of the worker-stop hook

Source: ./source.md
Goal: A `Stop` hook script exists, is installed and registered by `superclaude install`, and for a session that has an Orca terminal handle appends one log row of the facts later work packages need, while it never blocks a stop, never calls Orca, writes nothing for a session without a handle, and lets a mode file set to `off` beat an environment value `enforce`; tests pin all of it.

## Constraints

- Scope is work package W1 of `.dev/issues/950/worker-design/design-report.md` (row W1, line 247; components K1, K2, K3 and K10; installer and test changes of section 7.1). Seven files change: the new `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, and the new `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_registration.py`. No other file is edited, staged, committed or pushed. Nothing under `.claude/` is staged: `make sync-dev` writes there, and that folder is ignored by git.
- Out of scope, named by the owner: W0 (fixtures), W2 (identity, K4 and K5), W3 (delivery, K6 and exceptions E5 to E7), W4 (state store, cap, block causes, emitter, K8, K9, K11, and the `cap_reached` row writer), W8 (the sweep read), W10 (direct send), the StopFailure retry hook, and the allow row E9 of owner answer 5. Also out of scope: `plugins/superclaude/hooks/`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/hooks/scripts/launch-level-guard.sh`, which stay byte for byte unchanged.
- Log-only means: the script writes nothing to stdout, exits 0 on every path, makes no Orca call and sends no Orca message (it may only test whether `orca` is on `PATH` with `command -v`, never run it), and never blocks, even when the resolved mode is `enforce`. The mode is resolved and logged only. A mode file holding `off` beats an environment value `enforce` (owner answer 6; `merged-requirements.md:394`). Only the owner flips to `enforce` (answer 1).
- The only writes the script makes are under `~/.claude/state/worker-stop/`: `decisions.jsonl` and one rotated prior file. It never writes the mode file and never touches `~/.claude/state/launch-level/`. A Stop with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true, with an `agent_id`, or with mode `off` writes nothing, and the state folder is not created.
- The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, with one exception (B3): the validated value of `CLAUDE_CODE_SESSION_ID` in `env_session_id`; and no transcript text, token or report content (requirements line 243).
- Differences from the design report, stated so the owner can reject them. First, the coordinator's brief says the hook "logs would-block decisions"; W1 has no identity or delivery resolver (K4 to K8 belong to W2, W3 and W4), so it cannot decide a would-block: every W1 row has decision `allow` and the five signals `unknown`, and the `would-block` value of the `decision` field first appears with W4. Second, there is no dispatch ID in W1, so the per-event-key rule of design section 5 is not built: one row is written per handled Stop. Third, the closed reason codes of design section 4.2 have no code for a missing `jq`; W1 adds `jq_missing`. Fourth, the design names no file for the rotated prior log; W1 uses `decisions.jsonl.1`. Fifth, the handle test runs before the mode test and the mode test before the payload test (the design lists the payload tests first); the observable result is the same, and the common non-worker Stop spends no process start.
- Open points for the owner, not decided here: whether the new hook belongs in the checked-in subset mirror `plugins/superclaude/hooks/` (the design's file list does not name it; which check, if any, requires it is UNVERIFIED); and whether a per-eval HOME can inherit `ORCA_TERMINAL_HANDLE`: `deploy_hooks_to` installs the hook into every eval HOME and `src/superclaude/cli/eval` has no `ORCA_` reference, so an eval started from an Orca terminal would log into its own eval HOME (design report line 210 says eval HOMEs are unaffected; UNVERIFIED).
- Run Python through `uv run`. Do not run the verify-sync tests under xdist (`tests/cli/test_verify_sync_hooks.py:1-30`). The executor does not stage `.dev/tasks`; the coordinator does.

## Phase 1: Write the log-only script

## Task 1: Create the script with its fail-open envelope, cheap filters and mode resolver

Create `src/superclaude/hooks/scripts/worker-stop-guard.sh` (git mode 100755, like every sibling in that folder). Copy the layout of `src/superclaude/hooks/scripts/launch-level-guard.sh` lines 1 to 16 and 146 to 167: first line `#!/bin/bash`, a header comment that says the script is the W1 log-only skeleton of issue 950, never blocks and never calls Orca, a line `# worker-stop-guard-version: 1` within the first 10 lines, then `export LC_ALL=C`, `set -u -o pipefail`, `set -f`, `umask 077`, and an `EXIT` trap that turns every exit status into 0 (this hook never fails a stop and prints nothing on stdout).

The script, in this order: records its start time from `EPOCHREALTIME` when the shell sets it; reads stdin once with `cat`; exits 0 when `ORCA_TERMINAL_HANDLE` is empty or unset; resolves the mode; exits 0 when the mode is `off`; then, when `jq` exists, parses the payload and exits 0 when `stop_hook_active` is the boolean `true` or `agent_id` is a non-empty string. When `jq` is missing it does not parse and goes on. After the filters it exits 0 without writing (Task 2 adds the log).

Mode resolver, first hit wins (requirements lines 213 to 226): the file `$HOME/.claude/state/worker-stop/mode`, a regular file, first line with trailing spaces and newline removed, holding exactly `off` gives `off` with source `file`; otherwise the variable `SUPERCLAUDE_WORKER_STOP_GUARD` set to `off`, `log` or `enforce` gives that mode with source `env`; set to anything else gives `log`, source `env`, reason `mode_invalid`; otherwise the same file holding `log` or `enforce` gives that mode with source `file`; any other or unreadable file content gives `log`, source `file`, reason `mode_invalid`; with no file and no variable the result is `log` with source `default`. The resolver reads the file with shell builtins, writes nothing, and the script never writes the mode file.

Acceptance criteria:
- The file exists at that path with git mode 100755, first line `#!/bin/bash`, the `worker-stop-guard-version: 1` line in the first 10 lines, and `bash -n` on it succeeds.
- The script text contains neither `launch-level` nor `orca orchestration`, and never runs `orca` (the only `orca` token it may hold is in a `command -v` test added by Task 2).
- Run with a temporary `HOME`, `jq` present and empty `ORCA_TERMINAL_HANDLE`: exit 0, empty stdout, and `$HOME/.claude/state` does not exist afterwards. The same for `ORCA_TERMINAL_HANDLE=term_x` with `stop_hook_active` true and with `agent_id` set. With a mode file holding `off` while `SUPERCLAUDE_WORKER_STOP_GUARD=enforce` (B2): exit 0, empty stdout, no `decisions.jsonl` exists afterwards, nothing new was created under `$HOME/.claude/state`, and the mode file is unchanged.
- An unreadable mode file, a file holding `OFF` or `bogus`, and an invalid variable value all resolve to `log`, never to `off` and never to `enforce`.
- `src/superclaude/hooks/scripts/launch-level-guard.sh` is unchanged.

## Task 2: Add the decision log, the facts it records and its rotation

Depends on: Task 1

In `src/superclaude/hooks/scripts/worker-stop-guard.sh`, after the filters of Task 1, append one JSON object per handled Stop to `$HOME/.claude/state/worker-stop/decisions.jsonl`. Create the folder with mode 0700 and the file with mode 0600 only at this point. Refuse, and still exit 0 with no write, when the folder or the log file is a symbolic link. A failed write is ignored.

Row, built with `jq -n --arg ...` as one line: `version` (the number 1), `time` (UTC, ISO-8601), `session_id` and `payload_session_id` (the payload value when it matches `^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$`, else null), `task_id` and `dispatch_id` (null), `mode`, `mode_source`, `mode_file_mtime` (epoch seconds from `stat -c %Y`, null when the file or `stat` is missing), `signals` with `identity`, `settled`, `fenced`, `pending_ask` and `interrupt` all the string `unknown`, `decision` the string `allow`, `reason_code`, `blocks` (null), `elapsed_ms` (integer from `EPOCHREALTIME`, null when unset), `orca_exit` and `ask_message_id` (null), `env_session_id` (the variable `CLAUDE_CODE_SESSION_ID` under the same pattern, else null). The facts later work packages need (design report line 247): `hook_event_name` (the payload string when it is at most 32 characters of letters, else null), `payload_keys` (the sorted top-level field names of the payload, each matching `^[A-Za-z0-9_]{1,64}$`, at most 64), `orca_on_path` (`yes` or `no`, from `command -v orca`; the script never runs `orca`), `env_orca` and `env_claude_code` (the sorted names of exported variables starting `ORCA_` and `CLAUDE_CODE_`, same name pattern, at most 64 each; names only, never values; from the shell builtin `compgen -e`).

`reason_code` is `ok`; `payload_malformed` when `jq` cannot parse the payload or `stop_hook_active` is missing or not a boolean; `mode_invalid` when Task 1 reported it (it takes precedence over `ok`); `jq_missing` when `jq` is absent. With `jq` absent the row is built with `printf` from fixed strings only: `version`, `time`, `mode`, `mode_source`, `decision`, `reason_code` and `orca_on_path`.

Rotation: before the append, when the log is at least 1048576 bytes (`stat -c %s`), move it to `decisions.jsonl.1` with `mv -f`, which replaces an older prior file, so at most one prior file exists.

Acceptance criteria:
- With a handle, mode `log` and a valid payload (`session_id`, `transcript_path`, `stop_hook_active` false, `hook_event_name` `Stop`), one run appends exactly one line that parses as JSON with every field named above; `decision` is `allow`, all five signals are `unknown`, `payload_keys` equals the payload's field names, and stdout is empty with exit 0.
- No payload value other than `session_id` and `hook_event_name`, and no environment variable value other than the validated `CLAUDE_CODE_SESSION_ID` value in `env_session_id` (B3), appears anywhere in the log: a test run with `transcript_path` set to a marker string and `ORCA_AGENT_HOOK_TOKEN` set to a marker string finds neither marker in the log.
- Mode `enforce` (variable) with a would-be worker stop still prints nothing and exits 0.
- A log of 1048576 bytes or more is moved to `decisions.jsonl.1` and the new `decisions.jsonl` holds one row; a symbolic-linked log file or folder causes no write and exit 0.
- The script text holds no call of `orca` other than `command -v orca`, and the text `launch-level` is still absent.

## Phase 2: Register and install the hook

## Task 3: Register the Stop event, list the script and keep the existing Stop test green

Depends on: Task 2

Three edits. In `src/superclaude/hooks/hooks.json` add a top-level event `Stop` after `SubagentStop` (which ends at line 190) holding one registration with no matcher: type `command`, command `~/.claude/hooks/worker-stop-guard.sh`, timeout 5, with no `async` and no `onFailure` key. In `src/superclaude/cli/install_hooks.py` append `"worker-stop-guard.sh"` to `_FRESHNESS_SCRIPTS` after `"run-ledger-record.sh"` (line 98, the list ends at line 99), with a comment that it is the issue 950 `Stop` hook, log-only, silent and exit 0. `_merge_settings` (line 303) and `_copy_scripts` (line 256) need no change: the merge loops over every event key of the source file (line 386) and treats a registration as framework-owned by its command string only (lines 128 to 134).

In `tests/cli/test_install_hooks.py`, function `test_launch_identity_real_install_preserves_policies_and_is_idempotent` (line 961): the assertion at line 999, `settings["hooks"]["Stop"] == [user_stop]`, fails once `Stop` is registered. Replace it with three assertions: the first entry of `settings["hooks"]["Stop"]` equals `user_stop`; exactly one registration of that list has the command `~/.claude/hooks/worker-stop-guard.sh`; the list has length 2. The loop already runs twice for `force` false and true and compares the second settings with the first, so idempotence stays pinned. (B1) The fixture `fake_source_hooks` (lines 89 to 108) writes 18 stub scripts and has none for the new script, so `_copy_scripts` would report "source missing" and `install_hooks` would return False for the 16 tests that take it: add `"worker-stop-guard.sh"` to its list of stub names right after `"run-ledger-record.sh"`. This fixture edit and the line 999 assertion are the only edits to existing test code in the file.

Acceptance criteria:
- `hooks.json` parses; its `Stop` list holds exactly the one registration above; every other event key of the parsed file equals the same key at `HEAD`.
- `_FRESHNESS_SCRIPTS` contains `worker-stop-guard.sh` once, and the file `src/superclaude/hooks/scripts/worker-stop-guard.sh` exists, so `_copy_scripts` reports no missing source.
- `uv run pytest tests/cli/test_install_hooks.py` passes with the rewritten assertion for both `force` values.
- The tests that touch `Stop`, iterate real source events or use `fake_source_hooks` keep passing with their bodies unedited (B1: the fixture list gains the one name): `test_case_3_unrelated_events_preserved` (line 188; asserts only index 0 of the user entry against the fake source), `test_launch_level_guard_real_install_registers_both_events_and_is_idempotent` (line 1145; asserts `hooks["Stop"][0] == user_stop` at line 1184 and `reg in hooks[event]` for every real event at line 1189), and `tests/cli/eval/test_hook_adapter.py`, whose SHA256 test at line 129 compares the deployed `hooks.json` with the source file.
- `uv run ruff check src/superclaude/cli/install_hooks.py tests/cli/test_install_hooks.py` reports nothing.

## Phase 3: Pin the behaviour of the script

## Task 4: Test the script text, the filters, the fail-open envelope and the mode rules

Depends on: Task 2

Create `tests/hooks/test_worker_stop_guard.py`. Copy the technique of `tests/hooks/test_launch_level_guard.py` (lines 112 to 145 and 244 to 273): a local helper `_run` that runs the real script with `bash`, one JSON payload on stdin, `HOME` inside `tmp_path`, `CLAUDE_CONFIG_DIR` unset, and a `PATH` that holds only a private folder of symbolic links to the tools the script uses (look them up with `shutil.which`, assert each exists, and link `jq` only when the case wants it). Import nothing from the guard's test module. The case names below are the test names.

Cases: `test_script_is_executable_with_version_line_and_passes_bash_n`; `test_script_text_never_names_launch_level_or_orca_orchestration`; `test_no_handle_writes_nothing` (exit 0, empty stdout, `.claude/state` absent); `test_stop_hook_active_true_writes_nothing`; `test_agent_id_writes_nothing`; `test_file_off_beats_env_enforce_and_writes_nothing` (answer 6); a parametrized `test_mode_resolution` over file value, variable value, resulting `mode`, `mode_source` and `reason_code` read from the one logged row (cases: no file and no variable gives `log` and `default`; variable `enforce` gives `enforce`; file `enforce` gives `enforce`; variable `enforce` with file `log` gives `enforce` from `env`; file `bogus` gives `log` and `mode_invalid`; file `OFF` gives `log`; variable `bogus` gives `log` and `mode_invalid`; variable `off` writes nothing); `test_enforce_mode_never_blocks` (stdout empty, exit 0); `test_internal_failure_exits_zero_with_empty_stdout` (a copy of the script with one known line replaced by `exit 7`, as `_faulty_copy` does at line 248 of the guard's tests, and a run where `.claude/state` is a regular file); `test_malformed_stdin_logs_payload_malformed_and_allows`; `test_missing_stop_hook_active_logs_payload_malformed`; `test_no_jq_with_handle_logs_jq_missing_row`; `test_no_jq_without_handle_writes_nothing`.

Acceptance criteria:
- `uv run pytest tests/hooks/test_worker_stop_guard.py -k "no_handle or file_off or mode_resolution or never_blocks or internal_failure or no_jq"` selects at least those tests and all pass.
- Every test that runs the script asserts exit code 0 and empty stdout.
- Removing the handle test from the script (a throwaway copy with that line deleted) makes `test_no_handle_writes_nothing` fail, and a throwaway copy that lets the variable beat a file `off` makes `test_file_off_beats_env_enforce_and_writes_nothing` fail; the reviewer can see both tests assert on the absence of `decisions.jsonl` and, for the no-handle case, of `.claude/state`.
- `uv run ruff check tests/hooks/test_worker_stop_guard.py` reports nothing.

## Task 5: Test the log row, its privacy limits, rotation and the write guards

Depends on: Task 4

In `tests/hooks/test_worker_stop_guard.py` add the log tests, named as follows: `test_row_has_every_field_and_decision_allow_with_unknown_signals`; `test_payload_keys_are_names_only_and_values_never_logged` (payload with `transcript_path` and `last_assistant_message` marker strings; neither appears in the log file); `test_env_names_logged_values_never` (variables `ORCA_TERMINAL_HANDLE`, `ORCA_AGENT_HOOK_TOKEN` set to a marker, `CLAUDE_CODE_SESSION_ID`, `CLAUDE_CODE_FOO` set to a marker: the four names appear in `env_orca` and `env_claude_code`, no marker appears); `test_orca_on_path_yes_and_no_without_running_orca` (a fake executable `orca` in the private `PATH` that would create a marker file when run: `orca_on_path` is `yes` and the marker file never appears); `test_invalid_session_id_is_logged_as_null`; `test_two_stops_write_two_rows`; `test_elapsed_ms_is_a_non_negative_integer_or_null`; `test_state_folder_0700_and_log_0600`; `test_log_rotates_at_one_mebibyte_and_keeps_one_prior_file` (a pre-seeded log of 1048576 bytes, then a second pre-seeded prior file that is replaced); `test_symlinked_log_file_is_not_written` and `test_symlinked_state_folder_is_not_written` (a victim file stays unchanged, exit 0); `test_hook_never_writes_the_mode_file`; `test_hook_never_touches_launch_level_state` (a sentinel under `.claude/state/launch-level/` stays unchanged).

Acceptance criteria:
- `uv run pytest tests/hooks/test_worker_stop_guard.py` passes with all tests of Tasks 4 and 5.
- Each privacy test searches the whole log text for its marker strings and also asserts the corresponding names are present, so a test that finds nothing because the row is empty fails.
- The rotation test asserts the prior file holds the old rows and the new log holds exactly one row.
- `uv run ruff check tests/hooks/test_worker_stop_guard.py` and `uv run ruff format --check tests/hooks/test_worker_stop_guard.py` report nothing.

## Phase 4: Pin the installation and the registration

## Task 6: Test coexistence with an Orca-shaped user Stop hook

Depends on: Task 3

In `tests/cli/test_install_hooks.py`, after `test_launch_level_guard_real_install_registers_both_events_and_is_idempotent` (line 1145 to 1203), add `test_worker_stop_guard_coexists_with_orca_shaped_user_stop_hook`, parametrized over `force` false and true. The isolated home (never the real `~/.claude`, as the neighbouring tests assert) starts with one user `Stop` registration shaped like the Orca one at `~/.claude/settings.json` lines 99 to 105: a single `command` hook whose command text is a long `sh` snippet that contains `.orca/agent-hooks/claude-hook.sh`, timeout 10. Run `install_hooks` for the real source file: the `Stop` list is the user entry first and the framework entry second, the user entry is byte for byte unchanged, and a second install and a third install with `force` true leave the settings file byte for byte equal. Add a second test, `test_worker_stop_guard_installs_alone_when_no_user_stop_hook`: with no prior `Stop` key the list holds exactly the framework registration. Both tests also assert that `<home>/.claude/hooks/worker-stop-guard.sh` has the same bytes as the source script and is executable.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_hooks.py -k worker_stop_guard` selects the two new tests (three runs with the parameter) and all pass.
- No existing test of the file is renamed or edited by this task; the line 217 and line 1184 assertions still pass.
- `uv run ruff check tests/cli/test_install_hooks.py` and `uv run ruff format --check tests/cli/test_install_hooks.py` report nothing.

## Task 7: Pin the registration and the verify-sync coverage, then check the whole package

Depends on: Task 6

Create `tests/hooks/test_worker_stop_guard_registration.py`, modeled on `tests/hooks/test_launch_level_guard_registration.py` but reading only `src/superclaude/hooks/hooks.json`: `test_stop_registered_once_with_timeout_5_and_no_matcher` (exactly one registration under `Stop` with command `~/.claude/hooks/worker-stop-guard.sh`, timeout 5, no `matcher`, no `async`), `test_worker_stop_guard_is_registered_on_no_other_event`, `test_no_on_failure_key_anywhere` for the file, and `test_script_is_listed_in_freshness_scripts` (imports `_FRESHNESS_SCRIPTS`). In `tests/cli/test_verify_sync_hooks.py` add one case in the style of `test_V3_missing_from_freshness_scripts` (line 155) that removes `worker-stop-guard.sh` from the list with `_temporarily_mutate_freshness_list(remove=("worker-stop-guard.sh",))` and asserts a non-zero exit and the text `MISSING from _FRESHNESS_SCRIPTS` with the script name.

Acceptance criteria:
- `uv run pytest tests/hooks/test_worker_stop_guard_registration.py` and the new case of `tests/cli/test_verify_sync_hooks.py` pass.
- After `make sync-dev`, `make verify-sync` exits 0 and its "Installer Registration" section reports that `_FRESHNESS_SCRIPTS` matches the source scripts. `make sync-dev` is run first because `.claude/hooks/` does not exist in a fresh worktree; nothing under `.claude/` is staged.
- `uv run pytest tests/cli tests/hooks` passes (without xdist); the same folders passed before the change, except the one rewritten assertion of Task 3.
- `uv run ruff check` and `uv run ruff format --check` report nothing for `src/superclaude/cli/install_hooks.py` and the four test files this plan creates or edits.
- A listing of changed and new files (`git status --short`, ignoring `.dev/`) names exactly the seven files of Constraints bullet 1; `src/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/core/WORKER-CONTRACT.md` and everything under `plugins/` are absent from it.
- A Stop with no handle writes nothing: shown by `test_no_handle_writes_nothing`, which the full `tests/hooks` run includes.
