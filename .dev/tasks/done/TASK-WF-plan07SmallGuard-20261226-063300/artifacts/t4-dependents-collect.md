argv: pytest tests/unit/test_cli_install.py tests/cli/test_install_failures.py tests/cli/test_update_command.py -q --collect-only -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 0
result: error
complete: no
summary: kind=pytest kept=40 of=146 truncated=no
raw: .dev/evidence/TASK-WF-plan07SmallGuard-20261226-063300/t4-dependents-collect-20261226T070606Z-062c59ef.log sha256=062c59ef5d1f954cb06c0764abf1d561f6ce87b4006c41d4b6ec1be58dde987d bytes=14402 lines=146 redactions=0
@@ raw 107-146 sha256=aca96cde8ff47629f13d74021692a99bbb35c645f12a1466f4f1f5c5d36967c6
tests/cli/test_update_command.py::test_install_list_does_not_wire
tests/cli/test_update_command.py::test_install_and_update_wire_failure_exit_nonzero[install]
tests/cli/test_update_command.py::test_install_and_update_wire_failure_exit_nonzero[update]
tests/cli/test_update_command.py::test_real_install_launches_ccsession
tests/cli/test_update_command.py::test_real_update_restores_packaged_ccsession
tests/cli/test_update_command.py::test_install_force_target_do_not_redirect
tests/cli/test_update_command.py::test_failed_core_agent_or_template_install_exits_nonzero[install_core_files-command0]
tests/cli/test_update_command.py::test_failed_core_agent_or_template_install_exits_nonzero[install_core_files-command1]
tests/cli/test_update_command.py::test_failed_core_agent_or_template_install_exits_nonzero[install_agents-command0]
tests/cli/test_update_command.py::test_failed_core_agent_or_template_install_exits_nonzero[install_agents-command1]
tests/cli/test_update_command.py::test_failed_core_agent_or_template_install_exits_nonzero[install_templates-command0]
tests/cli/test_update_command.py::test_failed_core_agent_or_template_install_exits_nonzero[install_templates-command1]
tests/cli/test_update_command.py::test_force_reaches_the_core_agent_and_template_installers[command0-False]
tests/cli/test_update_command.py::test_force_reaches_the_core_agent_and_template_installers[command1-True]
tests/cli/test_update_command.py::test_force_reaches_the_core_agent_and_template_installers[command2-True]
tests/cli/test_update_command.py::test_install_list_does_not_count_saved_template_copies
tests/cli/test_update_command.py::test_install_keeps_edits_and_update_saves_them_first
tests/cli/test_update_command.py::test_update_exits_one_when_the_core_file_copy_cannot_be_saved
tests/cli/test_update_command.py::test_install_runs_codegraph_phase_after_user_setup_before_retire
tests/cli/test_update_command.py::test_install_codegraph_failure_keeps_framework_work_and_exits_one
tests/cli/test_update_command.py::test_install_codegraph_failure_message_reaches_stderr
tests/cli/test_update_command.py::test_install_codegraph_exception_is_a_failure_not_a_traceback
tests/cli/test_update_command.py::test_install_force_is_not_forwarded_to_codegraph
tests/cli/test_update_command.py::test_update_never_runs_the_codegraph_phase
tests/cli/test_update_command.py::test_install_list_prints_codegraph_block_read_only
tests/cli/test_update_command.py::test_one_patched_codegraph_ready_is_seen_by_install_list_install_and_doctor[verdict0-Ready for Serena retirement: yes]
tests/cli/test_update_command.py::test_one_patched_codegraph_ready_is_seen_by_install_list_install_and_doctor[verdict1-Ready for Serena retirement: no (patched reason)]
tests/cli/test_update_command.py::test_a_ready_registration_does_not_count_when_the_phase_failed
tests/cli/test_update_command.py::test_update_reports_a_failing_step_and_runs_the_rest
tests/cli/test_update_command.py::test_install_skill_reports_a_failing_copy
tests/cli/test_update_command.py::test_list_reads_commands_from_the_target_folder
tests/cli/test_update_command.py::test_importing_the_command_line_leaves_the_import_path_alone

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1766
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
138/139 tests collected (1 deselected) in 2.17s
