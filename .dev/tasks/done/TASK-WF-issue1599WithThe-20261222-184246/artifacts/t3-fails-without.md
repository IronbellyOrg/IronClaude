Check: the new tests of Task 3 with the `replace(row, progress=progress_of(...))` line of Task 1 disabled (the guard `if not forced:` changed to `if False and not forced:` for one run, then restored).

Command: uv run pytest tests/sweep/test_classify.py -q -p no:cacheprovider -k "progress or quiet"
Result with the line disabled: 6 failed, 4 passed.
Failed: test_a_running_orca_row_is_quiet_only_after_more_than_45_minutes (all four cases: 44m59s, exactly-45m, 45m01s, newer-record-resumes-progress), test_a_quiet_row_differs_from_a_fresh_one_only_in_its_progress, test_the_progress_of_a_row_leaves_to_json_with_its_row.
Passed: the `unknown` tests (they pin the default) and the existing lifecycle test.
Result with the line in place: 10 passed.
