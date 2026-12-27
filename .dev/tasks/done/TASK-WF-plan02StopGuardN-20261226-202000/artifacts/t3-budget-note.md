# Task 3: which test shows which statement

Run: `./artifacts/t3-budget.md` (59 passed in `tests/hooks/test_worker_stop_guard_identity.py`: 33 that existed before, 14 from Task 1, 12 added here). No script change was needed in this task.

## Statement 1: the `orca` path makes the same calls and rows whether or not `orca-ide` is present

- `test_the_orca_path_is_the_same_with_orca_ide_also_present[open_page_one]`
- `test_the_orca_path_is_the_same_with_orca_ide_also_present[open_page_two]`
- `test_the_orca_path_is_the_same_with_orca_ide_also_present[closed_row]`

Each compares the calls `orca` received and every row field except `time` and `elapsed_ms` between a run with only `orca` and a run with both names. In the two open cases `orca-ide` received no call.

One difference in behaviour, stated plainly: in the closed-row case the calls and the row of `orca` are the same, but `orca-ide` is now asked once after the closed row, where before the change no second program was ever started. The test pins exactly one call with the first-page arguments. This is the intended change (a closed row from `orca` is one of the cases in which `orca-ide` is asked), not an unchanged behaviour.

## Statement 2: a single stop blocked with `orca` alone, with the same count of earlier blocks, is still blocked for each `orca-ide` behaviour

- `test_an_open_task_from_orca_blocks_whatever_orca_ide_does[sleeps]`
- `test_an_open_task_from_orca_blocks_whatever_orca_ide_does[ignores_term]`
- `test_an_open_task_from_orca_blocks_whatever_orca_ide_does[exit_3]`
- `test_an_open_task_from_orca_blocks_whatever_orca_ide_does[not_json]`
- `test_an_open_task_from_orca_blocks_whatever_orca_ide_does[absent]`
- `test_a_hanging_orca_ide_never_hides_an_open_task_that_orca_shows` (Task 1; the coordinator's ordered test (a): `orca` answers after about 1.5 seconds)

Each blocks, ends inside five seconds, and `orca-ide` received no call.

## Statement 3: the used-up-budget case is allowed today as well

- `test_a_sleeping_orca_leaves_orca_ide_under_one_second`: with both names the test accepts either outcome and pins the first program's result (`orca_timeout`, 124) when the stop is allowed; with only the sleeping `orca` the stop is allowed.
- `test_an_orca_that_ignores_term_leaves_no_time_to_ask_orca_ide`: when `orca` ignores the stop signal it is killed 3 seconds after its start, under 1 second is left, and `orca-ide` receives no call at all; the stop is allowed with both names and with `orca` alone (`orca_timeout`, 137). This test was added for the wording the coordinator set for the comment and the request text ("about 1 second, or no call at all when the first program ignores the stop signal").
- `test_both_names_sleeping_end_inside_five_seconds_and_allow`: the deadline holds with two sleeping programs.

## The three-stop shared limit (M2)

- `test_three_stops_share_the_limit_of_two_blocks_between_both_names` (written in Task 1 and seen failing there): blocked, blocked, then allowed with `would_block` false, reason `cap_reached` and 2 blocks.
- `test_three_stops_with_orca_alone_block_only_the_third`: the counterpart, allowed, allowed, blocked.

## Other tests of this task

- `test_orca_on_path_is_yes_with_either_name_and_no_with_neither` (written in Task 1, final review F1) is the assertion-only on-path test of this task's fifth bullet.
- `test_script_states_the_limit_of_asking_orca_first`: an ordered addition (coordinator, 20:48 UTC point 3). It checks that the script holds a comment line with both `shortcut:` and `orca-ide`; it checks the comment itself, not a count of such comments.
