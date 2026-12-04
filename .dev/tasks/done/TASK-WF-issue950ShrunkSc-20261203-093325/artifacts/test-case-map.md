# Task 6 case map (plan case to test in tests/hooks/test_worker_stop_guard_identity.py)

| Plan case | Test |
|---|---|
| open row gives identity yes with the fixture ids, identity_reason open_dispatch | test_open_row_for_the_handle_is_a_worker |
| a completed row and a failed row give row_not_open | test_closed_row_is_not_a_worker (two handles) |
| a handle with no row gives no_row; an open row of another handle is ignored | test_handle_with_no_row_is_unknown_and_other_open_rows_are_ignored |
| the newest row decides (both orders) | test_the_newest_row_for_a_handle_decides |
| handle found on page 2, second call carries --cursor | test_handle_found_on_page_two_carries_the_cursor |
| a fourth page is never requested, result no_row | test_a_fourth_page_is_never_requested |
| orca, timeout and head missing each give tool_missing with no call | test_a_missing_tool_makes_no_call (three tools) |
| exit non-zero gives orca_exit_nonzero with orca_exit 3 | test_orca_exit_status_is_logged |
| garbage output gives orca_json_bad | test_garbage_output_is_not_accepted |
| ok false and result.workers missing give orca_json_bad | test_ok_false_and_missing_workers_are_not_accepted |
| a bad taskId or dispatchId gives orca_json_bad | test_a_matching_row_with_a_bad_id_is_not_accepted |
| a sleeper gives orca_timeout (124) inside 5 s | test_a_slow_orca_ends_inside_five_seconds |
| a fake that ignores TERM gives orca_timeout (137) inside 5 s | test_an_orca_that_ignores_term_is_killed_inside_five_seconds |
| no handle makes no call and writes nothing | test_no_handle_writes_nothing_and_calls_nothing |
| mode off, stop_hook_active true and agent_id make no call | test_mode_off_stop_hook_active_and_agent_id_call_nothing |
| no jq makes no call | test_without_jq_nothing_is_called |
| a malformed payload keeps reason_code payload_malformed and makes no call | test_a_malformed_payload_keeps_its_w1_reason_and_calls_nothing |
| enforce mode prints nothing and allows | test_enforce_mode_still_prints_nothing_and_allows |
| a transcript holding a preamble changes nothing (R-3) | test_a_transcript_with_a_preamble_changes_nothing |
| the script text holds no transcript_path | test_script_text_has_no_transcript_reading |
| every call has exactly the worker-list arguments (plus --cursor on later pages) | calls asserted in test_open_row_for_the_handle_is_a_worker, test_handle_found_on_page_two_carries_the_cursor and the `call[:2]` check in the transcript test |
| orca_exit set where a call ran and null where none | tool_missing test (None), exit, garbage, timeout tests (3, 0, 124, 137) |
| reason_code stays ok for an ok payload | open, closed and no_row tests |

Note: the verb allow-check on the script text (only worker-list after `orca orchestration`) is in the W1 text test that Task 7 rewrites.
