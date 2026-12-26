argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_commands_run.py tests/swarm/test_done_sentinel.py
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=181 of=190 truncated=no
raw: .dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/t1-fail-20261226T043718Z-a2977b43.log sha256=a2977b4359030704d742fc6d3caa4488302711719a172a59ea85c79b6a75f9d6 bytes=14782 lines=190 redactions=0
@@ raw 3-99 sha256=49a8eeb5b3ecda8829ae8e5b7a6cdef339def1eb9e0f0ee118369fb9ab49b24a
=================================== FAILURES ===================================
_________ test_refactor_find_partial_handoff[successful_slots0-failed] _________
tests/swarm/test_commands_run.py:597: in test_refactor_find_partial_handoff
    assert result.exit_code == {"failed": 1, "partial": 3}[expected_status], (
E   AssertionError: swarm run: dispatched job (mode=lens, workers=3, results=3)
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
_________ test_refactor_find_partial_handoff[successful_slots1-failed] _________
tests/swarm/test_commands_run.py:597: in test_refactor_find_partial_handoff
    assert result.exit_code == {"failed": 1, "partial": 3}[expected_status], (
E   AssertionError: swarm run: dispatched job (mode=lens, workers=3, results=3)
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
________ test_refactor_find_partial_handoff[successful_slots2-partial] _________
tests/swarm/test_commands_run.py:597: in test_refactor_find_partial_handoff
    assert result.exit_code == {"failed": 1, "partial": 3}[expected_status], (
E   AssertionError: swarm run: dispatched job (mode=lens, workers=3, results=3)
E     
E   assert 0 == 3
E    +  where 0 = <Result okay>.exit_code
___________ test_completion_uses_reduced_status_and_order[2-partial] ___________
tests/swarm/test_commands_run.py:1021: in test_completion_uses_reduced_status_and_order
    assert result.exit_code == {"success": 0, "partial": 3, "failed": 1}[expected], (
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 3
E    +  where 0 = <Result okay>.exit_code
___________ test_completion_uses_reduced_status_and_order[0-failed] ____________
tests/swarm/test_commands_run.py:1021: in test_completion_uses_reduced_status_and_order
    assert result.exit_code == {"success": 0, "partial": 3, "failed": 1}[expected], (
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
_ test_run_that_did_not_succeed_exits_non_zero_with_one_status_line[2-partial-3] _
tests/swarm/test_commands_run.py:1185: in test_run_that_did_not_succeed_exits_non_zero_with_one_status_line
    assert result.exit_code == code, result.output
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 3
E    +  where 0 = <Result okay>.exit_code
_ test_run_that_did_not_succeed_exits_non_zero_with_one_status_line[1-failed-1] _
tests/swarm/test_commands_run.py:1185: in test_run_that_did_not_succeed_exits_non_zero_with_one_status_line
    assert result.exit_code == code, result.output
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
_ test_run_that_did_not_succeed_exits_non_zero_with_one_status_line[0-failed-1] _
tests/swarm/test_commands_run.py:1185: in test_run_that_did_not_succeed_exits_non_zero_with_one_status_line
    assert result.exit_code == code, result.output
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
___________ test_run_status_exit_code_table_has_one_code_per_status ____________
tests/swarm/test_commands_run.py:1196: in test_run_status_exit_code_table_has_one_code_per_status
    assert commands.EXIT_PARTIAL == 3
           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'superclaude.cli.swarm.commands' has no attribute 'EXIT_PARTIAL'
_____________ test_run_exit_code_follows_the_jobs_own_status_rule ______________
tests/swarm/test_commands_run.py:1208: in test_run_exit_code_follows_the_jobs_own_status_rule
    assert result.exit_code == 3, result.output
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 3
E    +  where 0 = <Result okay>.exit_code
_____ test_new_run_in_a_reused_folder_reports_its_own_status[2-partial-3] ______
tests/swarm/test_commands_run.py:1231: in test_new_run_in_a_reused_folder_reports_its_own_status
    assert result.exit_code == code, result.output
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 3
E    +  where 0 = <Result okay>.exit_code
______ test_new_run_in_a_reused_folder_reports_its_own_status[0-failed-1] ______
tests/swarm/test_commands_run.py:1231: in test_new_run_in_a_reused_folder_reports_its_own_status
    assert result.exit_code == code, result.output
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
_ test_partial_or_failed_run_writes_result_state_done_in_order_then_exits[2-3] _
tests/swarm/test_done_sentinel.py:552: in test_partial_or_failed_run_writes_result_state_done_in_order_then_exits
    assert result.exit_code == code, result.output
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 3
E    +  where 0 = <Result okay>.exit_code
_ test_partial_or_failed_run_writes_result_state_done_in_order_then_exits[0-1] _
tests/swarm/test_done_sentinel.py:552: in test_partial_or_failed_run_writes_result_state_done_in_order_then_exits
    assert result.exit_code == code, result.output
E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=3)
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
@@ raw 107-190 sha256=28e969945ee28444ab52821ee2bcf288ff95b89e4194ca904195f9522d5f60a3
=========================== short test summary info ============================
PASSED tests/swarm/test_commands_run.py::test_run_cmd_registered_on_swarm_group
PASSED tests/swarm/test_commands_run.py::test_run_cmd_help_lists_all_input_modes
PASSED tests/swarm/test_commands_run.py::test_run_cmd_help_via_main_swarm_group
PASSED tests/swarm/test_commands_run.py::test_run_cmd_no_input_mode_exits_usage
PASSED tests/swarm/test_commands_run.py::test_run_cmd_conflicting_modes_exits_usage
PASSED tests/swarm/test_commands_run.py::test_run_cmd_stdin_plus_lens_exits_usage
PASSED tests/swarm/test_commands_run.py::test_run_cmd_invalid_json_exits_usage
PASSED tests/swarm/test_commands_run.py::test_run_cmd_stdin_mode_parses_json
PASSED tests/swarm/test_commands_run.py::test_run_cmd_spec_file_mode_invokes_preflight_and_dispatch
PASSED tests/swarm/test_commands_run.py::test_run_cmd_emits_failed_diagnostics_on_preflight_error
PASSED tests/swarm/test_commands_run.py::test_run_cmd_target_override_propagates_to_preflight
PASSED tests/swarm/test_commands_run.py::test_dispatch_wave1_transport_none_returns_empty
PASSED tests/swarm/test_commands_run.py::test_dispatch_wave1_with_transport_calls_send_per_worker
PASSED tests/swarm/test_commands_run.py::test_refactor_find_default_handoff[out]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_default_handoff[reports with spaces]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_spec_default_inputs[3-out-3]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_spec_default_inputs[10-out-10]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_spec_default_inputs[11-out-0]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_spec_default_inputs[3-reports,comma-0]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_caller_handoff_overrides[/sc:adversarial --compare {compare_files}-substitutions0]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_caller_handoff_overrides[/sc:adversarial --compare {compare_files}-substitutions1]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_caller_handoff_overrides[caller command {compare_files}-substitutions2]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_caller_handoff_overrides[-substitutions3]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_uses_accepted_preflight_context[accepted {compare_files}-substitutions0]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_uses_accepted_preflight_context[/sc:adversarial --compare {compare_files}-substitutions1]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_uses_accepted_preflight_context[-substitutions2]
PASSED tests/swarm/test_commands_run.py::test_sibling_default_handoff_unchanged[bare-review]
PASSED tests/swarm/test_commands_run.py::test_sibling_default_handoff_unchanged[edge-case-hunt]
PASSED tests/swarm/test_commands_run.py::test_sibling_default_handoff_unchanged[reflect-review]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_unusable_report_suppresses_suggestion[missing]
PASSED tests/swarm/test_commands_run.py::test_refactor_find_unusable_report_suppresses_suggestion[unreadable]
PASSED tests/swarm/test_commands_run.py::test_run_cmd_stub_transport_dispatches_workers_not_noop
PASSED tests/swarm/test_commands_run.py::test_completion_policy_input_modes[False-False]
PASSED tests/swarm/test_commands_run.py::test_completion_policy_input_modes[False-True]
PASSED tests/swarm/test_commands_run.py::test_completion_policy_input_modes[True-False]
PASSED tests/swarm/test_commands_run.py::test_completion_policy_input_modes[True-True]
PASSED tests/swarm/test_commands_run.py::test_completion_uses_reduced_status_and_order[3-success]
PASSED tests/swarm/test_commands_run.py::test_completion_not_published_when_persistence_fails[reduce]
PASSED tests/swarm/test_commands_run.py::test_completion_not_published_when_persistence_fails[contract]
PASSED tests/swarm/test_commands_run.py::test_completion_not_published_when_persistence_fails[terminal]
PASSED tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-output]
PASSED tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-recipe]
PASSED tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[preflight]
PASSED tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[transport]
PASSED tests/swarm/test_commands_run.py::test_run_with_every_worker_succeeded_exits_0_without_a_status_line
PASSED tests/swarm/test_commands_run.py::test_new_run_in_a_reused_folder_that_succeeds_exits_0_without_a_status_line
PASSED tests/swarm/test_commands_run.py::test_refused_new_run_in_a_reused_folder_prints_no_status_line
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_lands_next_to_contract
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_accepts_str_contract_path
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_payload_carries_dm017_fields
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_round_trips_every_imm5_verdict[success]
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_round_trips_every_imm5_verdict[partial]
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_round_trips_every_imm5_verdict[failed]
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_leaves_no_tmp_sibling
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_overwrites_prior_sentinel
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_supports_until_f_polling_pattern
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_rejects_unknown_terminal_status
PASSED tests/swarm/test_done_sentinel.py::test_emit_done_sentinel_payload_mirrors_dataclass
PASSED tests/swarm/test_done_sentinel.py::test_failed_transport_build_ends_with_a_failed_result[True]
PASSED tests/swarm/test_done_sentinel.py::test_failed_transport_build_ends_with_a_failed_result[False]
PASSED tests/swarm/test_done_sentinel.py::test_missing_proxy_settings_end_a_first_run_with_a_failed_result
PASSED tests/swarm/test_done_sentinel.py::test_failed_start_in_a_reused_folder_names_no_older_log_file
PASSED tests/swarm/test_done_sentinel.py::test_failed_start_for_too_few_models_writes_no_key_and_no_address
PASSED tests/swarm/test_done_sentinel.py::test_accepted_run_removes_an_older_completion_file_before_dispatch
PASSED tests/swarm/test_done_sentinel.py::test_failed_start_without_completion_file_removes_an_older_one
PASSED tests/swarm/test_done_sentinel.py::test_refused_run_keeps_an_older_completion_file
PASSED tests/swarm/test_done_sentinel.py::test_older_completion_file_that_is_a_folder_refuses_before_any_write[False]
PASSED tests/swarm/test_done_sentinel.py::test_older_completion_file_that_is_a_folder_refuses_before_any_write[True]
FAILED tests/swarm/test_commands_run.py::test_refactor_find_partial_handoff[successful_slots0-failed]
FAILED tests/swarm/test_commands_run.py::test_refactor_find_partial_handoff[successful_slots1-failed]
FAILED tests/swarm/test_commands_run.py::test_refactor_find_partial_handoff[successful_slots2-partial]
FAILED tests/swarm/test_commands_run.py::test_completion_uses_reduced_status_and_order[2-partial]
FAILED tests/swarm/test_commands_run.py::test_completion_uses_reduced_status_and_order[0-failed]
FAILED tests/swarm/test_commands_run.py::test_run_that_did_not_succeed_exits_non_zero_with_one_status_line[2-partial-3]
FAILED tests/swarm/test_commands_run.py::test_run_that_did_not_succeed_exits_non_zero_with_one_status_line[1-failed-1]
FAILED tests/swarm/test_commands_run.py::test_run_that_did_not_succeed_exits_non_zero_with_one_status_line[0-failed-1]
FAILED tests/swarm/test_commands_run.py::test_run_status_exit_code_table_has_one_code_per_status
FAILED tests/swarm/test_commands_run.py::test_run_exit_code_follows_the_jobs_own_status_rule
FAILED tests/swarm/test_commands_run.py::test_new_run_in_a_reused_folder_reports_its_own_status[2-partial-3]
FAILED tests/swarm/test_commands_run.py::test_new_run_in_a_reused_folder_reports_its_own_status[0-failed-1]
FAILED tests/swarm/test_done_sentinel.py::test_partial_or_failed_run_writes_result_state_done_in_order_then_exits[2-3]
FAILED tests/swarm/test_done_sentinel.py::test_partial_or_failed_run_writes_result_state_done_in_order_then_exits[0-1]
14 failed, 68 passed, 1 warning in 7.21s
