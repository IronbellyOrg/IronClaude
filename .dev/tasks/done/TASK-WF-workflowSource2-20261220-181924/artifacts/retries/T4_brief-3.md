pick: advice-3-c.md; runner-up: none; reason: critique adviser
## Task 4: Add `scripts/live-session.sh`, its tests and its two script-list entries
Acceptance criteria:
- T4.AC1: `uv run pytest tests/skills/test_release_testing_live_session.py tests/skills/test_release_testing_e2e_install.py tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_promote.py -q` passes (evidence `./artifacts/t4-tests.log`); every verb ends with one `LIVE` line, and a failed or refused verb exits non-zero.
- T4.AC2: `grep -n 'claude -p\|--print\|surface chat' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` prints nothing; the only `orca terminal create` call is behind `--shell`; `grep -nw 'integration\|master\|main' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` prints nothing.
- T4.AC3: The script holds no default workspace, environment or repository name (the caller passes them) and reads no secret.
- T4.AC4: The script is about 200 lines; its line count is written in `./artifacts/t4-size.md`.
- T4.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:1
Steps:
1. Start from the task's start snapshot and reapply the whole attempt-2 change: the script, the new test file, the e2e install list entry and the G01 presence-loop line (attempt-2.diff:1-555). Attempt 1's findings are already fixed in it (review-2.md:2-4), and F2.1 is the only open finding (review-2.md:10).
2. In live-session.sh, change only the line at attempt-2.diff:38 to `set -f -u -o pipefail # -f: the ? names in TAKES must never match files`. Keep it on one line so the count stays 233. I checked that this is safe:
   - The only unquoted local expansion that could hold a wildcard is the loop at attempt-2.diff:75. It still splits into words under `-f`; it just stops matching file names.
   - The script's other patterns are `[[ ]]`, `case` and `${var##...}` patterns (attempt-2.diff:69, 76, 102-103, 172-175). The `sed` and `pkill` arguments are quoted (attempt-2.diff:124-125). `-f` changes none of these.
   - The two common.sh helpers the script calls, `usage_error` and `clip`, use no file-name wildcards (src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:71-75, 208-210).
   - The `$(compgen ...)` loops (attempt-2.diff:145, 152, 167-168) run in the separate `bash -s` on the workspace, which does not inherit `-f`.
3. In the test file, change only the `Live` class:
   - In `__init__` (attempt-2.diff:344-363), create empty files `shells`, `sources` and `path-firsts` in `tmp`.
   - In `run` (attempt-2.diff:365-372), pass `cwd=self.tmp` to `subprocess.run`. Every path the tests pass is already absolute (attempt-2.diff:396-400, 505-507, 517-519).
   - With that, three existing tests cover F2.1, and no new test function is needed. `test_open_launches_a_terminal_session_and_saves_the_screen` runs `open` without `--shell` (attempt-2.diff:516-528). `test_check_reports_the_block_exit_and_refuses_when_the_block_never_ran` runs `check` without `--source` (attempt-2.diff:502-513). `test_setup_writes_no_settings_file_when_nothing_is_exported` runs `setup` without `--path-first` (attempt-2.diff:487-492).
4. Confirm the tests fail without the fix, then pass with it. Take `-f` out for one local run: those three tests must fail with exit 2 and a "missing --shells", "missing --sources" or "missing --path-firsts" message. Put `-f` back and they pass. Never stage the failing state.
5. Run `make sync-dev`, `bash -n` on the script and `uv run ruff check` on the two test files (as in extras-2.log:1-5). Then run the T4.AC1 pytest command and save its output to `./artifacts/t4-tests.log`.
6. Run the two T4.AC2 grep commands and confirm each prints nothing. Write the `wc -l` count (expected 233) to `./artifacts/t4-size.md`.
7. Stage `.dev/tasks` and the `src/`, `tests/` and `docs/` changes. Never stage `.claude/` copies. Do not commit unless asked.
differs-by: Neither earlier attempt turned off bash's file-name wildcard expansion. Attempt 3 adds `-f` to the existing `set -u -o pipefail` line (attempt-2.diff:38, not :57, which is `done`). It keeps the `?` markers and the unquoted loop (attempt-2.diff:59-62, 75-78), and it makes the test helper start every run from a folder of decoy files, so the existing open, check and setup tests catch the bug if it returns.
