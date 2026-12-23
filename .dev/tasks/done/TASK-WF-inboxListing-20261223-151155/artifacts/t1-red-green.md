# Task 1: red and green runs

Tests of the new behaviour are the FAILED names below. The PASSED names in a red run are refusal and failure guards, controls and unchanged-behaviour tests that already hold on the old source.

## Red run: new tests against the old source (HEAD 7e11ea76a, source files unchanged)

$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep/test_inbox_source.py tests/engine/test_allowlist_inbox.py tests/engine/test_callsite_static.py --continue-on-collection-errors -q -p no:cacheprovider -rfEp
_ test_a_failed_inbox_source_never_blocks_the_first_seed_or_makes_a_message_gone _
tests/sweep/test_inbox_source.py:660: in test_a_failed_inbox_source_never_blocks_the_first_seed_or_makes_a_message_gone
FAILED tests/sweep/test_inbox_source.py::test_a_consuming_or_other_command_starts_no_process[argv5]
FAILED tests/sweep/test_inbox_source.py::test_the_one_allowed_command_is_a_peek_of_the_coordinator_run_with_a_deadline
FAILED tests/sweep/test_inbox_source.py::test_a_complete_read_gives_the_messages_sorted_by_id_and_a_read_source
FAILED tests/sweep/test_inbox_source.py::test_an_empty_inbox_is_a_complete_read
FAILED tests/sweep/test_inbox_source.py::test_a_message_from_the_watcher_or_the_ask_relay_is_left_out
FAILED tests/sweep/test_inbox_source.py::test_a_handled_message_is_left_out
FAILED tests/sweep/test_inbox_source.py::test_each_message_is_one_line[the subject-line one\nline two-the subject]
FAILED tests/sweep/test_inbox_source.py::test_each_message_is_one_line[   -\n\n  first real line \nsecond-first real line]
FAILED tests/sweep/test_inbox_source.py::test_each_message_is_one_line[--] - ...
FAILED tests/sweep/test_inbox_source.py::test_each_message_is_one_line[subject3--expected3]
FAILED tests/sweep/test_inbox_source.py::test_a_refused_report_status_from_a_worker_is_kept_as_one_line_with_its_subject
FAILED tests/sweep/test_inbox_source.py::test_the_lookup_starts_only_when_the_budget_holds_its_time_and_the_peek[45s-left]
FAILED tests/sweep/test_inbox_source.py::test_the_read_never_marks_a_message_read
FAILED tests/sweep/test_inbox_source.py::test_acknowledging_a_message_between_two_reads_is_not_a_change
FAILED tests/sweep/test_inbox_source.py::test_a_message_announced_once_gives_no_further_change_while_unread_or_after
FAILED tests/sweep/test_inbox_source.py::test_the_own_wake_never_comes_back_as_a_new_inbox_message
FAILED tests/sweep/test_inbox_source.py::test_a_failed_inbox_source_never_blocks_the_first_seed_or_makes_a_message_gone
FAILED tests/sweep/test_inbox_source.py::test_the_sweep_module_adds_the_source_and_the_rows_to_its_payload
FAILED tests/sweep/test_inbox_source.py::test_a_fake_orca_executable_is_peeked_and_the_mailbox_is_left_alone
FAILED tests/engine/test_allowlist_inbox.py::test_the_one_template_passes - s...
FAILED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[the old peek]
FAILED tests/engine/test_allowlist_inbox.py::test_the_template_is_a_peek_and_never_a_consuming_read
FAILED tests/engine/test_allowlist_inbox.py::test_the_run_id_pattern_is_the_sweeps
ERROR tests/engine/test_callsite_static.py
PASSED tests/sweep/test_inbox_source.py::test_a_consuming_or_other_command_starts_no_process[argv0]
PASSED tests/sweep/test_inbox_source.py::test_a_consuming_or_other_command_starts_no_process[argv1]
PASSED tests/sweep/test_inbox_source.py::test_a_consuming_or_other_command_starts_no_process[argv2]
PASSED tests/sweep/test_inbox_source.py::test_a_consuming_or_other_command_starts_no_process[argv3]
PASSED tests/sweep/test_inbox_source.py::test_a_consuming_or_other_command_starts_no_process[argv4]
PASSED tests/sweep/test_inbox_source.py::test_a_consuming_or_other_command_starts_no_process[argv6]
PASSED tests/sweep/test_inbox_source.py::test_a_consuming_or_other_command_starts_no_process[argv7]
PASSED tests/sweep/test_inbox_source.py::test_a_consuming_or_other_command_starts_no_process[argv8]
PASSED tests/sweep/test_inbox_source.py::test_a_command_outside_the_template_starts_no_process_through_the_source
PASSED tests/sweep/test_inbox_source.py::test_the_source_name_is_the_one_the_watcher_looks_for
PASSED tests/sweep/test_inbox_source.py::test_the_senders_left_out_are_the_wake_and_the_ask_relay
PASSED tests/sweep/test_inbox_source.py::test_a_row_without_a_boolean_handled_is_unscanned[missing]
PASSED tests/sweep/test_inbox_source.py::test_a_row_without_a_boolean_handled_is_unscanned[a string]
PASSED tests/sweep/test_inbox_source.py::test_a_row_without_a_boolean_handled_is_unscanned[a number]
PASSED tests/sweep/test_inbox_source.py::test_a_row_without_a_boolean_handled_is_unscanned[null]
PASSED tests/sweep/test_inbox_source.py::test_a_missing_ambiguous_or_unreadable_coordinator_run_is_unscanned_and_peeks_nothing
PASSED tests/sweep/test_inbox_source.py::test_an_origin_that_is_not_a_github_address_peeks_nothing
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[-1-runtime_unavailable-orca exited 1: runtime_unavailable]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[-2--orca exited 2]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[not json-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[[]-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[{"ok": false, "error": {"code": "x"}}-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[{"ok": true, "result": []}-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[{"ok": true, "result": {"messages": {}}}-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[stdout7-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[stdout8-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[stdout9-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[stdout10-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[stdout11-0--malformed]
PASSED tests/sweep/test_inbox_source.py::test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[{"id": "x", "ok": true, "result": {"messages": ["msg_1"]}}-
PASSED tests/sweep/test_inbox_source.py::test_orca_missing_from_the_machine_is_an_unscanned_source
PASSED tests/sweep/test_inbox_source.py::test_a_slow_peek_ends_at_its_own_deadline_and_the_sweep_budget_survives
PASSED tests/sweep/test_inbox_source.py::test_a_timeout_that_the_budget_cut_is_reported_as_the_budget
PASSED tests/sweep/test_inbox_source.py::test_a_lookup_that_cannot_finish_inside_the_budget_starts_no_process
PASSED tests/sweep/test_inbox_source.py::test_the_lookup_starts_only_when_the_budget_holds_its_time_and_the_peek[35s-left]
PASSED tests/sweep/test_inbox_source.py::test_a_spent_budget_starts_no_process
PASSED tests/sweep/test_inbox_source.py::test_a_tick_with_too_little_time_left_looks_up_nothing
PASSED tests/sweep/test_inbox_source.py::test_budget_left_reports_the_remaining_seconds_and_changes_nothing
PASSED tests/sweep/test_inbox_source.py::test_the_fake_mailbox_would_notice_a_consuming_read
PASSED tests/sweep/test_inbox_source.py::test_an_inbox_row_keeps_the_fixed_class_and_never_carries_a_decision
PASSED tests/sweep/test_inbox_source.py::test_the_sweep_module_publishes_an_unscanned_source_when_the_read_fails
PASSED tests/sweep/test_inbox_source.py::test_a_hung_peek_is_stopped_inside_the_budget
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[consuming check]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[check by terminal]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[no --terminal]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[--run]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[--run added]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[--full]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[another limit]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[no limit]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[a terminal mailbox]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[a bare Run id]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[a bad Run id]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[a Run id with a newline]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[--ack]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[--ack as the mailbox]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[no --json]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[reordered]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[another verb]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[remote]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[empty]
PASSED tests/engine/test_allowlist_inbox.py::test_every_other_check_argv_is_rejected[not text]
PASSED tests/engine/test_allowlist_inbox.py::test_the_sweep_spec_names_the_peek_after_its_own_reads
23 failed, 63 passed, 1 warning, 1 error in 3.08s

## Second red run: the call-site file does not load above (it imports the new constant), so it was run with only INBOX_ROW_LIMIT = 200 added to the old allowlist

$ uv run pytest tests/engine/test_callsite_static.py -k "inbox or consuming" -q -p no:cacheprovider -rfEp
FAILED tests/engine/test_callsite_static.py::test_the_inbox_argv_function_is_found_in_the_real_source_and_fits_the_peek_template
FAILED tests/engine/test_callsite_static.py::test_the_same_source_with_a_consuming_or_other_command_does_not_fit_the_template[check instead of inbox]
FAILED tests/engine/test_callsite_static.py::test_the_same_source_with_a_consuming_or_other_command_does_not_fit_the_template[--run instead of --terminal]
FAILED tests/engine/test_callsite_static.py::test_the_same_source_with_a_consuming_or_other_command_does_not_fit_the_template[no limit]
PASSED tests/engine/test_callsite_static.py::test_a_renamed_inbox_argv_function_fails_the_check_instead_of_auditing_nothing
PASSED tests/engine/test_callsite_static.py::test_the_inbox_process_start_checks_the_peek_template_before_it_starts
4 failed, 2 passed, 12 deselected, 1 warning in 0.89s

## Green run: after the source change

$ uv run pytest tests/sweep tests/engine tests/coord_watch -q -p no:cacheprovider
2888 passed, 1 warning in 136.23s (0:02:16)

$ make lint   (rc=0)
All checks passed!
