model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Attempt 2 meets it (review-2.md:5): the test run passed (extras-2.log:7). The only open finding is F2.1 (review-2.md:10). The loop that checks for missing flags splits `${TAKES[$VERB]}` without quotes (attempt-2.diff:75). The flag lists hold the names `shell?`, `source?` and `path-first?` (attempt-2.diff:60-61), and bash reads the `?` in them as a file-name wildcard. So when the caller's folder holds a file named `shells` or `sources`, a valid call dies with "missing --shells" and exit 2. No test ran the script from such a folder: `Live.run` sets no working folder (attempt-2.diff:365-372). | Keep attempt 2's script. Turn off file-name wildcards for the whole local script by changing `set -u -o pipefail` (attempt-2.diff:57) to `set -f -u -o pipefail`. Run every test from a folder that holds decoy files named `shells`, `sources` and `path-firsts`. |
| T4.AC2 | Met in attempt 2 (review-2.md:6). The only `orca terminal create` call is in the `--shell` branch (attempt-2.diff:213-214). The session start uses `--surface terminal` (attempt-2.diff:217). | No change. |
| T4.AC3 | Met in attempt 2 (review-2.md:7). Every name comes from flags (attempt-2.diff:83). The header says the script holds no name and reads no secret (attempt-2.diff:23-24). | No change. |
| T4.AC4 | Attempt 1 had 278 lines (review-1.md:8). Attempt 2 cut that to 233, and the reviewer accepted it (review-2.md:8, attempt-2.diff:19). | The fix edits one existing line and adds none, so the script stays at 233 lines. Record that count in `t4-size.md`. |
| T4.AC5 | Met (review-2.md:9). The script reads no runtime id at start (attempt-2.diff:20-57). | No change. |

differs-by: Neither earlier attempt turned off file-name wildcards for the script. Attempt 3 adds `-f` to the existing `set` line (attempt-2.diff:57), and the tests run from a folder that holds files matching the optional flag names, so this bug cannot come back unseen. The reviewer offered a `read -ra` array as another fix, but that adds lines and fixes only one loop.

steps:
1. Start from the task's start snapshot. Apply attempt-2.diff in full: the script, the new test file, the `live-session.sh` entry in the e2e install test and the G01 presence-loop line (attempt-2.diff:1-555). Review-1 findings F1.1 to F1.3 are already fixed in it (review-2.md:2-4).
2. In the script, change only the line at attempt-2.diff:57 to `set -f -u -o pipefail`. Add the reason as a comment on the same line, for example `# no file-name expansion: the flag names hold ?`, so the line count stays at 233. Nothing in the local script relies on file-name expansion. Every path is quoted, and the `$(compgen ...)` loops (attempt-2.diff:145, 152) run in the separate `bash -s` on the workspace, which does not inherit `-f`. Leave the `TAKES` names and the loop (attempt-2.diff:60-62, 75-78) as they are.
3. In the test file's `Live.__init__` (attempt-2.diff:344-363), create empty files `shells`, `sources` and `path-firsts` in `tmp`. In `Live.run` (attempt-2.diff:365-372), pass `cwd=self.tmp`. Three existing tests then cover the bug with no new test. `test_open_launches_a_terminal_session_and_saves_the_screen` runs `open` without `--shell`. `test_check_reports_the_block_exit_and_refuses_when_the_block_never_ran` runs `check` without `--source`. `test_setup_writes_no_settings_file_when_nothing_is_exported` runs `setup` without `--path-first`. Before the fix, each of these hits "missing --…" with exit 2. After it, each passes.
4. Run `bash -n` on the script and `uv run ruff check` on the two test files. Run the T4.AC1 pytest command and write its output to `./artifacts/t4-tests.log`.
5. Run the two T4.AC2 grep commands and confirm each prints nothing. Write the `wc -l` result (233) to `./artifacts/t4-size.md`.
6. Edit `src/superclaude/` only, run `make sync-dev` before any test that reads `.claude/`, and never stage `.claude/` copies.

I did not check two things. I did not run the decoy-file tests myself (I can only read files), so step 3's before and after results come from reading the code, not from a run. I also did not look for other unquoted expansions outside the lines cited above. The risk is that `set -f` applies to the whole script: if a later edit adds a local wildcard such as `*.log`, it will silently stop expanding.

Files:
- /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-2.diff
- /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/review-2.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/extras-2.log
