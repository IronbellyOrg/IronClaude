# Task 3: the version pins moved to 8, against the unchanged guard and constant

- Guard and constant: unchanged (HEAD 71565a9fd, both at version 7).
- Command: `uv run pytest tests/hooks/test_launch_level_guard.py tests/skills/test_issue_orca_worktree.py -q -p no:cacheprovider -rf --tb=line`
- Result: 18 failed, 4909 passed. Summary with every failing test id: `./artifacts/t3-red-run.md` (result line 82).
- In `./artifacts/t1-before.md` every test of these two files passed, so every test not named below gives the result it gave before.

Failing tests, 18 in all:

| Group | Count | Test ids |
|---|---|---|
| Pins changed by this task, guard test file | 2 | `test_script_is_executable_with_version_line`, `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` |
| Pins changed by this task, launcher test file | 7 | `test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line]`, `[wrong-version-line-one]`, `[wrong-version-line-three]`, `[wrong-version-line-four]`, `[wrong-version-line-five]`, `[wrong-version-line-six]`, and `test_ir4_rejects_pre_integration_guard_version` |
| New row of this task | 1 | `test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-seven]` (the launch succeeds, because the launcher still expects version 7) |
| New rows of Task 1 (wait for Task 4) | 8 | `test_gh_named_cases[gh-gh_word_outside_command_position-0-<level>]` and `-1-<level>]` for W, WA, F, FS |

- No test was removed or skipped. The pre-push stamp tests are untouched: the diff of the two files changes no line that names the pre-push hook.
- Changed lines of this task: `tests/hooks/test_launch_level_guard.py` 3 lines changed (the two expected version lines and the tuple of old versions); `tests/skills/test_issue_orca_worktree.py` 7 lines changed (six expected refusal texts and the assertion near line 2508) and 6 lines added (the new row).
- Lint: `uv run ruff check` and `uv run ruff format --check` on both files ended with status 0 (`./artifacts/t3-lint.md`).
