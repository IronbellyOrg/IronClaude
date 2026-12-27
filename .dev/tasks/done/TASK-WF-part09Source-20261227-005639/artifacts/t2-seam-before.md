argv: bash -c 'cd '"'"'/tmp/p09-seam.cflGiJjY'"'"' && uv run --project '"'"'/home/coder/workspaces/worktrees/IronClaude/issue-1775'"'"' pytest tests/hooks/test_launch_level_pre_push.py -q -rsxXfE -p no:cacheprovider -k '"'"'test_budget_resets_imported_seconds or test_install_fake_git_replaces_only_the_seam_line or test_allowed_ordinary_actor_no_git or test_pathcheck_git_missing or test_pathcheck_git_timeout or test_pathcheck_git_exit_128 or test_pathcheck_log_fails_after_output or test_pathcheck_output_over_cap or test_pathcheck_raw_output_over_cap or test_pathcheck_record_count_over_cap or test_pathcheck_one_endless_record_is_cut_off or test_rule_patch_line_over_cap or test_rule_file_swapped_while_git_decides or test_graft_made_after_the_check_cannot_hide_a_commit or test_cap_is_complete or test_budget_shrinks_per_call or test_refused_grafts_present_before_the_object_stage or test_runner_flags_literal_pathspecs_only_on_the_allowance or test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual or test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused or test_symlinked_excludes_file_retargeted_and_restored_inside_check_ignore_is_refused or test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused or test_forged_tracking_ref_on_a_new_branch_is_refused or test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs or test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks or test_unreachable_remote_refuses_with_a_clear_message or test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote or test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote or test_new_branch_to_a_remote_without_refs_is_allowed or test_pushurl_differs_from_url_uses_the_push_url or test_ls_remote_call_carries_the_github_login_helper_option or test_rewritten_push_url_is_refused or test_unrewritten_push_url_passes_the_address_check'"'"''
exit code: 0
result: error
complete: yes
summary: kind=pytest kept=35 of=42 truncated=no
raw: .dev/evidence/TASK-WF-part09Source-20261227-005639/t2-seam-before-20261227T012250Z-b77cefa9.log sha256=b77cefa9c44865922416cbb6516294c730f29e13c68dda668ea0b815741a6ef5 bytes=5201 lines=42 redactions=0
@@ raw 8-42 sha256=c8bdc70c631003e68972b3629b2862821b844a4af6c97856a1218714f9bc571e
=========================== short test summary info ============================
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:1476: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:1530: the hook has no L2_GIT= line until Task 10 (version 5) adds it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:1802: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2626: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2635: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2644: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2653: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2670: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2681: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2701: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2719: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2737: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2753: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2770: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [3] tests/hooks/test_launch_level_pre_push.py:2791: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2806: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2947: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:2958: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3467: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3488: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3514: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3543: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3641: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3652: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3664: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [2] tests/hooks/test_launch_level_pre_push.py:3688: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [3] tests/hooks/test_launch_level_pre_push.py:3703: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3715: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3724: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3742: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3757: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3781: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:3798: the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it
38 skipped, 373 deselected, 1 warning in 0.41s
