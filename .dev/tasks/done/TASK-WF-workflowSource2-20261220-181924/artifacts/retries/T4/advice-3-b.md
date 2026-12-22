model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path: none verified on this install; launched on opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Attempt 1 failed because `check` exited 0 even when ssh never ran (review-1.md:7). Attempt 2 fixed that and was marked met (review-2.md:5). But attempt 2's flag check loop splits `${TAKES[$VERB]}` without quotes (attempt-2.diff:75), so bash treats the optional names `source?`, `shell?` and `path-first?` (attempt-2.diff:60-62) as file patterns. Started from a folder holding a file named `sources` or `shells`, a valid verb stops with exit 2 and prints no `LIVE` line (review-2.md:10). The tests passed (extras-2.log:7) only because the test runs start in a folder with no such files. | Keep attempt 2's marker and tests. Turn off file-pattern expansion for the whole script. Run every test from a folder that holds the three trap files, so a regression fails in the existing tests. |
| T4.AC2 | Not missed: met in both reviews (review-1.md:3, review-2.md:6). `orca terminal create` is reached only behind `--shell` (attempt-2.diff:213-219). | No change. |
| T4.AC3 | Not missed: met (review-2.md:7). The header says every name comes from the caller and no secret is read (attempt-2.diff:23-25). | No change. |
| T4.AC4 | Attempt 1 had 278 lines (review-1.md:8). Attempt 2 cut it to 233 (attempt-2.diff:19) and was marked met (review-2.md:8). | The fix adds zero lines: one letter added to the existing `set` line (attempt-2.diff:38). The count stays 233. |
| T4.AC5 | Not missed: met (review-2.md:9). | No change. |

differs-by: Neither attempt turned off bash's file-name pattern expansion. Attempt 3 does it once for the whole script with `set -f`, on the existing `set` line (attempt-2.diff:38). It does not rewrite the one loop. The `?` marking and its comment (attempt-2.diff:59) stay as they are and become true from any starting folder. The test helper starts every run from a folder holding `shells`, `sources` and `path-firsts`, so the existing open, check and setup tests catch the bug if it comes back, without adding a test.

steps:
1. Start from the start snapshot and reapply the whole attempt-2 change: `git apply .dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-2.diff`. Review 2 found every AC met and F1.1 to F1.3 resolved (review-2.md:2-9). The only open finding is F2.1.
2. In live-session.sh, change `set -u -o pipefail` (attempt-2.diff:38) to `set -f -u -o pipefail # -f: the ? names in TAKES are never file patterns`. Keep it on one line.
   - Leave the loop at attempt-2.diff:75 unquoted. It needs the word split, and `-f` stops the pattern step.
   - Nothing else changes. The script relies on no file patterns anywhere. Its patterns are `case` and `[[ == ]]` patterns (attempt-2.diff:69, 76, 143, 172-175) and `${var##pattern}` trims (attempt-2.diff:102-103), and `set -f` affects none of them.
   - The common.sh helpers it calls, `usage_error` and `clip` (common.sh:71-75, 208-210), use no file patterns.
   - The workspace-side `bash -s` is a separate process and does not inherit `-f`.
3. In tests/skills/test_release_testing_live_session.py, change only the `Live` class:
   - In `__init__` (attempt-2.diff:344-363), create the empty files `shells`, `sources` and `path-firsts` in `tmp`.
   - In `run` (attempt-2.diff:365-372), pass `cwd=self.tmp` to `subprocess.run`.
   - Every path the tests pass is already absolute (attempt-2.diff:396-400, 505-507, 517-519). `test_open...` (no `--shell`), `test_check...` (no `--source`) and the setup tests (no `--source`, one without `--path-first`) now cover F2.1. Add no new test function.
4. Red, then green: take `-f` out for one run. The open, check and setup tests must fail with exit 2 and "missing --shells", "missing --sources" or "missing --path-firsts". Put `-f` back and they pass. Never commit or stage the red state.
5. Run `make sync-dev`. Then run the T4.AC1 pytest command and save its output to `./artifacts/t4-tests.log`. Also run `bash -n` on the script and `uv run ruff check` on the two test files (as in extras-2.log:1-5).
6. Write `wc -l` of the script (expected 233) to `./artifacts/t4-size.md`. Run the two T4.AC2 greps (both must print nothing), and check that `orca terminal create` appears only in the `--shell` branch.
7. Stage `.dev/tasks` and the `src/`, `tests/` and `docs/` changes. Never stage `.claude/`. Do not commit unless asked.

I did not run anything. The claims that `set -f` leaves the script's other patterns alone and that the three trap files reproduce F2.1 inside the tests come from reading attempt-2.diff, and step 4 checks both. Risk: `set -f` applies to the whole script, so any future edit that relies on a file pattern (for example `rm "$dir"/*`) would quietly match nothing.
