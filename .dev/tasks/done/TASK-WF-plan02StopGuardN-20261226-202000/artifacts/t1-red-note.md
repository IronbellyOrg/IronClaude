# Task 1: the new tests before any script change

Run: `./artifacts/t1-red.md` (11 failed, 36 passed). The script `src/superclaude/hooks/scripts/worker-stop-guard.sh` was unchanged at that run. The 33 tests that existed before all passed; the test file diff is additions only.

## New tests that failed (11), each needs `orca-ide` to be called or counted

- `test_only_orca_ide_with_an_open_task_blocks`
- `test_orca_ide_open_task_blocks_when_orca_does_not_show_it[exit_3]`
- `test_orca_ide_open_task_blocks_when_orca_does_not_show_it[not_json]`
- `test_orca_ide_open_task_blocks_when_orca_does_not_show_it[no_row]`
- `test_orca_ide_open_task_blocks_when_orca_does_not_show_it[closed_row]`
- `test_orca_ide_open_task_blocks_when_orca_does_not_show_it[three_slow_pages]`
- `test_orca_ending_with_status_124_still_lets_orca_ide_block`
- `test_only_orca_ide_failing_is_logged_and_allowed`
- `test_only_orca_ide_in_log_mode_logs_would_block_and_prints_nothing`
- `test_orca_on_path_is_yes_with_either_name_and_no_with_neither`
- `test_three_stops_share_the_limit_of_two_blocks_between_both_names`

## New tests that passed already (3), and why

- `test_neither_showing_an_open_task_keeps_the_result_of_orca`: the row holds the first program's result today as well.
- `test_a_hanging_orca_ide_never_hides_an_open_task_that_orca_shows`: today only `orca` is asked. This is test (a) that the coordinator ordered (message of 19:33 UTC, point 2a); it is not in the plan text and is named as an ordered addition. It pins that an open task shown by `orca` after about 1.5 seconds still blocks while `orca-ide` would hang.
- `test_three_stops_with_orca_alone_block_only_the_third`: the counterpart of the three-stop test, which describes today's behaviour.

## Points taken from the plan reviews

- Final review F1: `test_orca_on_path_is_yes_with_either_name_and_no_with_neither` is the small on-path test that the plan places in Task 3. It was written and run here so that it is seen to fail first.
- Final review F2: `test_orca_ending_with_status_124_still_lets_orca_ide_block` asserts that the logged row carries the second program's result (`open_dispatch`, exit 0), not a timeout value.
- Review 2 F2: the evidence commands use the name of this package folder as `--owner` (the owner is only the name of the folder that keeps the raw output), not the name of the first package folder that the plan text gives.
- The pytest command carries `-p no:cacheprovider` so that the run leaves no cache folder behind.
