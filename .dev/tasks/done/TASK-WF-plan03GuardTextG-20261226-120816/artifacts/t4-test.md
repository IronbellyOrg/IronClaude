# Task 4: a gh word counts for rule H5 only in command position

- Change: `src/superclaude/hooks/scripts/launch-level-guard.sh`, one line became two (the line that set `LL_SGH=1 LL_GG= LL_GA= LL_HV=0`). `LL_SGH` is now set to 1 only when the gh word is the command-position word (`[ "$LL_CP" != "$i" ] || LL_SGH=1`); the three resets `LL_GG= LL_GA= LL_HV=0` stand on their own line and run for every gh word. The plugin copy is byte equal (`cmp` status 0).
- Command: `uv run pytest <the eight files of the guard test set> -q -p no:cacheprovider -rf --tb=line`
- Result: 38 failed, 5490 passed. Summary with every failing test id: `./artifacts/t4-test-run.md` (result line 162).

| Group | Count | State |
|---|---|---|
| Task 1 rows (`test_gh_named_cases[gh-gh_word_outside_command_position-*]`), 5 rows at 4 levels | 20 | all pass now (the 8 that failed in `./artifacts/t1-red.md` included, the row with two gh words included) |
| Task 2 refused rows (`test_cd_into_git_folder_is_tamper`), wait for Task 5 | 28 | fail, as in `./artifacts/t2-red.md` |
| Task 3 pins and the new version 7 row, wait for Task 6 | 10 | fail, as in `./artifacts/t3-red.md` |
| Every test that passed in `./artifacts/t1-before.md` and is not a Task 3 pin | 5446 | pass (5455 before, less the 9 existing tests whose pins Task 3 moved) |

- `tests/hooks/test_launch_level_guard.py`: the only failing tests of this file are the two version pins of Task 3.
- No existing allowed case became refused: no test outside the three groups above failed, and no test was edited in this task. The speed tests passed.
- Launch path: `src/superclaude/hooks/hooks.json` line 67 still starts the guard the same way; this task did not touch that file.
