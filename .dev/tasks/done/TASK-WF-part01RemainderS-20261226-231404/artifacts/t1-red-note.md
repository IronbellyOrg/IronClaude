# Task 1: the text tests, run before any text changed

Run: `uv run pytest tests/hooks/test_require_orca_worktree_agent.py tests/issue_pipeline/test_brief.py tests/hooks/test_worker_stop_guard_identity.py -q -p no:cacheprovider`, saved as `./artifacts/t1-red.md`. Its last line reads `99 failed, 291 passed, 1 warning in 360.93s (0:06:00)`.

## Tests that failed (99), by name

- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked`: 30 cases. It compares the refusal text with `BLOCK_MESSAGE`.
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name`: 52 cases. It compares the refusal text with `BLOCK_MESSAGE`.
- `tests/hooks/test_require_orca_worktree_agent.py::test_first_name_create_before_a_second_name_call_stays_blocked`: 1 case. It compares the refusal text with `BLOCK_MESSAGE`.
- `tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names`: 15 cases, every case of the new test.
- `tests/hooks/test_worker_stop_guard_identity.py::test_script_states_the_limit_of_asking_orca_first`: 1 case, on its new assert for the words `answers its pages slowly`.

These three tests of the worktree hook file are all the tests that compare with `BLOCK_MESSAGE` (the constant is used at three places in that file). In every one of their failures the exit status check before the text comparison passed: the failure is the text comparison only.

## Changed or new tests that passed

- `tests/hooks/test_worker_stop_guard_identity.py::test_neither_showing_an_open_task_keeps_the_result_of_orca` passes with its new last line `assert calls[IDE] == [ARGS_FIRST]`. This added assert passes at once because the behaviour exists since part 02: the second program is asked once when the first one shows no open task.

Every other test of the three files passed (291 passed in total).

## Notes

- The evidence was saved with the owner name the plan Constraints quote, `TASK-WF-part01RemainderS-20261226-230048`, with the three test files as the only changed files outside `.dev/`. A first capture of the same run (same 99 failed and 291 passed, same tests by name) had used another owner name; the task review found that against the Constraints, so the run was captured again under the quoted name and this file replaced.
- `uv run ruff format --check` and `uv run ruff check` on the three changed test files: no file to change, all checks passed.
- The second line of `BLOCK_MESSAGE` is written as two adjacent string pieces so that no source line is too long; the text it stands for is one line.
