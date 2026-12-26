# Task 5: a change into a .git folder is refused as tampering

- Change: `src/superclaude/hooks/scripts/launch-level-guard.sh`, 10 lines added in the loop over the words of each segment (after the line that adds TAMPER for a word ending `.claude`): for a word that is exactly `cd` or `pushd`, the first later word of the segment that does not start with `-` is put in lower case and compared with `.git`, `.git/*`, `*/.git` and `*/.git/*`. The inner loop stops at the last word of the segment, so nothing past it is read. Bash pattern matching only: no new process, no `sed`, no `tr`. The plugin copy is byte equal (`cmp` status 0).
- Command: `uv run pytest <the eight files of the guard test set> -q -p no:cacheprovider -rf --tb=line`
- Result: 10 failed, 5518 passed. Summary with every failing test id: `./artifacts/t5-test-run.md` (result line 50).

| Group | Count | State |
|---|---|---|
| Task 2 refused rows (`test_cd_into_git_folder_is_tamper`), 7 rows at 4 levels | 28 | all pass now (tamper message) |
| Task 2 allowed rows (`cd`, `cd -` and `pushd` alone included) and the clone row | 24 | pass, as before |
| Task 3 pins and the new version 7 row, wait for Task 6 | 10 | fail, as in `./artifacts/t3-red.md` |
| Every other test | 5466 | pass |

- `tests/hooks/test_launch_level_guard_l2_tokens.py` passes in full (191 tests). The only failing tests of `tests/hooks/test_launch_level_guard.py` are the two version pins.
- No test that passed in `./artifacts/t1-before.md` fails now, apart from the Task 3 pins. The speed tests and the test that counts the `sed` and `tr` calls passed. No existing allowed case became refused, and no test was edited in this task.
- Launch path: `src/superclaude/hooks/hooks.json` line 67 is unchanged.
