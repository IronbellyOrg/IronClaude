model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Attempt 2 passed its tests (extras-2.log:7) and was marked met (review-2.md:5), but it breaks "every verb ends with one LIVE line". The loop that checks for missing flags splits the flag list without quotes (attempt-2.diff:75). That list holds the optional names `source?`, `path-first?` and `shell?` (attempt-2.diff:60-61), and bash reads `?` as a file-name wildcard. So when the caller's folder holds a file named `shells` or `sources`, a valid call stops with "missing --shells" or "missing --sources" and exit 2, and prints no LIVE line (review-2.md:10). The design lists those flags as optional (.dev/issues/1479/design.md:48-50). The tests missed it because `Live.run` sets no working folder (attempt-2.diff:365-372). | Turn off file-name wildcards for the whole local script on the existing `set` line (attempt-2.diff:38), not just in the one loop. Run every test from a folder that holds decoy files named `shells`, `sources` and `path-firsts`. |
| T4.AC2 | Not missed: met (review-2.md:6). The only `orca terminal create` call is in the `--shell` branch (attempt-2.diff:213-215). The session start uses `--agent claude` and `--surface terminal` (attempt-2.diff:217-218). | No change. |
| T4.AC3 | Not missed: met (review-2.md:7). The workspace and environment names come only from flags (attempt-2.diff:83). The header says no name is held and no secret is read (attempt-2.diff:23-24). | No change. |
| T4.AC4 | Not missed: attempt 2's 233 lines (attempt-2.diff:19) were accepted (review-2.md:8). | The fix changes one existing line and adds none, so the count stays 233. Record it in `./artifacts/t4-size.md`. |
| T4.AC5 | Not missed: met (review-2.md:9). Nothing before the flag loop reads a runtime id (attempt-2.diff:20-57). | No change. |

differs-by: Neither earlier attempt turned off bash's file-name wildcard expansion. Attempt 3 adds `-f` to the existing `set -u -o pipefail` line (attempt-2.diff:38, not :57, which is `done`). It keeps the `?` markers and the unquoted loop (attempt-2.diff:59-62, 75-78), and it makes the test helper start every run from a folder of decoy files, so the existing open, check and setup tests catch the bug if it returns.

steps:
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

Both earlier answers already suggested `set -f`; they failed only on their citations. I checked the idea against the code and kept it. The reviewer's other fix (reading the names into an array with `read -ra`) adds a line and protects only that one loop. I did not run anything: I can only read files, so step 4's fail-then-pass check is what actually proves the fix. One risk: `set -f` covers the whole local script, so a later edit that relies on a wildcard such as `*.log` would quietly match nothing.

Files:
- /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-2.diff
- /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/review-2.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/extras-2.log
- /home/coder/workspaces/worktrees/IronClaude/issue-1479/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
- /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/issues/1479/design.md
