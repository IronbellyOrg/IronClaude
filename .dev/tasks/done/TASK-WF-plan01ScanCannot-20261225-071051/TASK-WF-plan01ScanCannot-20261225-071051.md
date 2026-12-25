---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-plan01ScanCannot-20261225-071051
version: "1"
priority: High
created_date: "2026-12-25"
---

# Crash-recovery scan: the time option and the project path can no longer run a command

Source: ./source.md
Goal: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` accepts for `--since` only a whole number from 1 to 99999 followed by `h` or `d`, stops with exit 2 on anything else, and no longer builds a `sed` program from the project path, each proven by a test that fails on the script as it is today.

## Constraints

- Change only `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` and `tests/unit/test_crash_recovery_bootstrap.py`. The JSON output, the folder-name rule at line 31, the handling of unreadable folders, the git checks and the skill text are a later sub-issue and are not touched.
- Every test runs the script with a temporary home folder (`HOME` under pytest's `tmp_path`), made-up data only, and an explicit environment. No test and no hand check runs the script against the real home folder.
- Nothing is installed on this machine: no `superclaude install`, and nothing under `~/.claude/` is edited. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- The attack value in tests is `PWD[$(touch MARK)]h` and `PWD[$(touch MARK)]d`. The value `a[$(touch MARK)]h` is never used: it creates no file even on the unfixed script.
- The fixed error message never repeats the rejected value.
- While building, run only `tests/unit/test_crash_recovery_bootstrap.py`. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

## Phase 1: Tests that show the two faults

## Task 1: Add the failing tests and the shared test environment

In `tests/unit/test_crash_recovery_bootstrap.py`:

- Add one helper `_scan_env(tmp_path, home)` that returns the environment dictionary now written inline at lines 84-90 (`PATH`, `HOME`, `LC_ALL=C`, `GIT_CONFIG_NOSYSTEM=1`, `GIT_CONFIG_GLOBAL=os.devnull`) plus `GIT_CEILING_DIRECTORIES` set to `tmp_path`. Use it in `test_bootstrap_scan_empty_and_large_inventories` (lines 84-90) and in `test_bootstrap_scan_resolves_session_logs_from_home` (lines 59-60, which today copies the inherited environment).
- Add one helper that runs `bash <script> <project> [extra arguments]` with that environment, `cwd=tmp_path`, captured output and a 30 second timeout.
- Add `test_since_never_runs_a_command`, parametrized over `PWD[$(touch MARK)]h` and `PWD[$(touch MARK)]d`: exit code 2, empty stdout, and no file named `MARK` anywhere under `tmp_path` (`list(tmp_path.rglob("MARK")) == []`). The recursive search matters: the `d` form is evaluated at line 16 of the script, before the `cd` at line 26, and the `h` form at line 60, after it.
- Add `test_since_accepts_leading_zeros`: `08h` gives `since_hours` 8, `010h` gives 10, `09d` gives 216, `99999d` gives 2399976, `3d` gives 72 (R1:F1), each with exit 0.
- Add `test_since_rejects_other_values`, parametrized over `0h`, `00d`, `-5h`, `24`, `1.5h`, `h`, `5H`, `100000h`, `100000d` and `"1h\n"`: each exits 2 with empty stdout and exactly one line on stderr, and that line is identical for all ten values (so it cannot repeat the rejected value). `test_since_never_runs_a_command` also asserts that stderr does not contain the word `touch`.
- Add `test_since_rejects_another_second_argument`: second argument `--since=24h` exits 2 with the same stderr line as a bad value.
- Add `test_project_path_is_never_a_program`: the project folder is named `a|b|;e touch MARK #`, holds `.dev/tasks/to-do/pkg/task.md` written just now, and the scan runs with `--since 72h`. Exit 0, no `MARK` anywhere under `tmp_path`, and `tasks.recent_modified` equals `[".dev/tasks/to-do/pkg/task.md"]`.
- Add `test_since_default_and_window` (a guard that passes before and after): no option, `--since` with no value, and `--since ""` each give `since_hours` 72; a `manifest.json` whose modification time is set two hours back with `os.utime` is in `recent_manifests` with `--since 3h` and absent with `--since 1h`.

Run the file once on the unfixed script and save the output, with the line `bash --version` prints first, to `./artifacts/t1-failing-run.log`.

Acceptance criteria:
- `uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q` on the unfixed script fails `test_since_never_runs_a_command` (both forms), `test_since_accepts_leading_zeros`, `test_since_rejects_other_values`, `test_since_rejects_another_second_argument` and `test_project_path_is_never_a_program`, and passes `test_since_default_and_window` and the three tests that existed before.
- `./artifacts/t1-failing-run.log` holds the bash version and that run. For both forms of `test_since_never_runs_a_command` the failure shown is the finding's own: the exit code is not 2 or a `MARK` file exists. For `test_project_path_is_never_a_program` the failure shown is a `MARK` file. A failure caused by a broken fixture, an import error or a timeout does not count. If a test named above does not fail on the unfixed script, the log says so plainly and the test is listed as a guard, not as proof.
- No file named `MARK` is left outside pytest's temporary folders (check: none in the repository root or in `tests/`).
- `test_bootstrap_scan_resolves_session_logs_from_home` no longer copies `os.environ`.

## Phase 2: The two fixes

## Task 2: Check the `--since` value against one pattern before any use

Depends on: Task 1

In `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, replace the option block at lines 12-19:

- When the second argument is empty or absent, keep 72 hours.
- When the second argument is exactly `--since`, take the third argument, with an absent or empty one meaning `72h`, and match it with `[[ "$RAW" =~ ^0*([1-9][0-9]{0,4})([hd])$ ]]`. On a match set `SINCE_HOURS` from the first group (times 24 for `d`), so the arithmetic at lines 16, 60 and 126 only ever sees digits. On no match print one fixed line on stderr (for example `bootstrap_scan.sh: --since needs a whole number from 1 to 99999 followed by h or d, for example 72h`) and `exit 2`. The line never contains the rejected value.
- When the second argument is anything else (for example `--since=24h`), print the same line and `exit 2`.
- The check stays above the project-folder test at line 21 and above the `cd` at line 26.
- Update the usage comment at line 3 to name the accepted form.

Behaviour change to keep: a value without a unit, such as `24`, used to fall back to 72 hours silently and now stops with the message.

Acceptance criteria:
- `uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q` passes `test_since_never_runs_a_command` (both forms), `test_since_accepts_leading_zeros`, `test_since_rejects_other_values`, `test_since_rejects_another_second_argument` and `test_since_default_and_window`; the three earlier tests still pass. The output is saved to `./artifacts/t2-test.log`.
- In the script, no text from the command line reaches `$(( ))` or `-mmin` without passing the pattern: `SINCE_HOURS` is assigned only from the constant 72 or from the pattern's first group.
- The stderr line for a refused value is the same for every refused value and for a wrong second argument.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:10

## Task 3: Search recent task files by relative path, without a `sed` built from the project path

Depends on: Task 2

In `task_state` of `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` (line 126), run the `find` on the relative path `.dev/tasks/to-do` (the script has changed into the project at line 26) and remove the `sed "s|$ABS_PROJECT/||"` step. Everything else on the line stays: `-maxdepth 2 -name "*.md"`, the `-mmin` window, `2>/dev/null` and `head -5`. The counts at lines 123-124 keep using `todo_dir` and `done_dir`. The listed paths keep their present form, `.dev/tasks/to-do/<package>/<file>.md`.

Acceptance criteria:
- `uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q` passes every test in the file, `test_project_path_is_never_a_program` included. The output is saved to `./artifacts/t3-test.log`.
- `grep -n 'sed "s|\$ABS_PROJECT' src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` finds nothing, and no other line of the script places `$ABS_PROJECT`, `$PROJECT` or `$RAW` inside a `sed`, `awk` or arithmetic expression.
- `make lint` passes, and `make sync-dev && make verify-sync` passes; nothing under `.claude/` is staged.
- `git diff --name-only` lists only `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` and `tests/unit/test_crash_recovery_bootstrap.py` outside `.dev/`.
- `./artifacts/t3-notes.md` states whether the script's line count changed, because `docs/developer-guide/session-memory.md` line 80 cites lines 153-154 of the script and lies outside the files this plan may change; when the count changed, the note names that document as a follow-up for the coordinator.
