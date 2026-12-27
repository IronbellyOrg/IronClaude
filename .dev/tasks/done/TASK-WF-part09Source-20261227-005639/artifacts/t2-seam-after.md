argv: bash -c 'cd '"'"'/tmp/p09-seam.cflGiJjY'"'"' && uv run --project '"'"'/home/coder/workspaces/worktrees/IronClaude/issue-1775'"'"' pytest tests/hooks/test_launch_level_pre_push.py -q -rsxXfE -p no:cacheprovider -k '"'"'test_budget_resets_imported_seconds or test_install_fake_git_replaces_only_the_seam_line or test_allowed_ordinary_actor_no_git or test_pathcheck_git_missing or test_pathcheck_git_timeout or test_pathcheck_git_exit_128 or test_pathcheck_log_fails_after_output or test_pathcheck_output_over_cap or test_pathcheck_raw_output_over_cap or test_pathcheck_record_count_over_cap or test_pathcheck_one_endless_record_is_cut_off or test_rule_patch_line_over_cap or test_rule_file_swapped_while_git_decides or test_graft_made_after_the_check_cannot_hide_a_commit or test_cap_is_complete or test_budget_shrinks_per_call or test_refused_grafts_present_before_the_object_stage or test_runner_flags_literal_pathspecs_only_on_the_allowance or test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual or test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused or test_symlinked_excludes_file_retargeted_and_restored_inside_check_ignore_is_refused or test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused or test_forged_tracking_ref_on_a_new_branch_is_refused or test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs or test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks or test_unreachable_remote_refuses_with_a_clear_message or test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote or test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote or test_new_branch_to_a_remote_without_refs_is_allowed or test_pushurl_differs_from_url_uses_the_push_url or test_ls_remote_call_carries_the_github_login_helper_option or test_rewritten_push_url_is_refused or test_unrewritten_push_url_passes_the_address_check'"'"''
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=444 of=451 truncated=no
raw: .dev/evidence/TASK-WF-part09Source-20261227-005639/t2-seam-after-20261227T012408Z-4dd3e31f.log sha256=4dd3e31f04f1dc401df7f99d4fcd4ce5ac4cf3bd1aacc437faced69b3772a199 bytes=34290 lines=451 redactions=0
@@ raw 2-405 sha256=7e7bbc8121690b78e8f15a086a15d0973ff0bc2634b02eebab4dd174ec7806f9
=================================== FAILURES ===================================
_____________________ test_budget_resets_imported_seconds ______________________
tests/hooks/test_launch_level_pre_push.py:1475: in test_budget_resets_imported_seconds
    count = timed_stub(repo, [9.5, 9.5, 7.5, 2.7])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2597: in timed_stub
    git_stub(repo, body)
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
______________ test_install_fake_git_replaces_only_the_seam_line _______________
tests/hooks/test_launch_level_pre_push.py:1524: in test_install_fake_git_replaces_only_the_seam_line
    install_fake_git(repo, "/tmp/fake-git")
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
______________________ test_allowed_ordinary_actor_no_git ______________________
tests/hooks/test_launch_level_pre_push.py:1808: in test_allowed_ordinary_actor_no_git
    marker = fake_git(repo)
             ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:1679: in fake_git
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
__________________________ test_pathcheck_git_missing __________________________
tests/hooks/test_launch_level_pre_push.py:2626: in test_pathcheck_git_missing
    install_fake_git(repo, repo.tmp / "no-such-git")
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
__________________________ test_pathcheck_git_timeout __________________________
tests/hooks/test_launch_level_pre_push.py:2634: in test_pathcheck_git_timeout
    git_stub(repo, "exec /usr/bin/sleep 60\n")
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_________________________ test_pathcheck_git_exit_128 __________________________
tests/hooks/test_launch_level_pre_push.py:2642: in test_pathcheck_git_exit_128
    git_stub(repo, "exit 128\n")
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
____________________ test_pathcheck_log_fails_after_output _____________________
tests/hooks/test_launch_level_pre_push.py:2651: in test_pathcheck_log_fails_after_output
    calls = git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
________________________ test_pathcheck_output_over_cap ________________________
tests/hooks/test_launch_level_pre_push.py:2667: in test_pathcheck_output_over_cap
    calls = list_stub(repo, 2 * CAP)
            ^^^^^^^^^^^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2617: in list_stub
    return git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
______________________ test_pathcheck_raw_output_over_cap ______________________
tests/hooks/test_launch_level_pre_push.py:2682: in test_pathcheck_raw_output_over_cap
    calls = git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_____________________ test_pathcheck_record_count_over_cap _____________________
tests/hooks/test_launch_level_pre_push.py:2699: in test_pathcheck_record_count_over_cap
    calls = git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_________________ test_pathcheck_one_endless_record_is_cut_off _________________
tests/hooks/test_launch_level_pre_push.py:2713: in test_pathcheck_one_endless_record_is_cut_off
    calls = git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
________________________ test_rule_patch_line_over_cap _________________________
tests/hooks/test_launch_level_pre_push.py:2732: in test_rule_patch_line_over_cap
    git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
___________________ test_rule_file_swapped_while_git_decides ___________________
tests/hooks/test_launch_level_pre_push.py:2747: in test_rule_file_swapped_while_git_decides
    git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_____________ test_graft_made_after_the_check_cannot_hide_a_commit _____________
tests/hooks/test_launch_level_pre_push.py:2766: in test_graft_made_after_the_check_cannot_hide_a_commit
    git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
________________________ test_cap_is_complete[limit-1] _________________________
tests/hooks/test_launch_level_pre_push.py:2782: in test_cap_is_complete
    list_stub(repo, CAP + delta)
tests/hooks/test_launch_level_pre_push.py:2617: in list_stub
    return git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_________________________ test_cap_is_complete[limit] __________________________
tests/hooks/test_launch_level_pre_push.py:2782: in test_cap_is_complete
    list_stub(repo, CAP + delta)
tests/hooks/test_launch_level_pre_push.py:2617: in list_stub
    return git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
________________________ test_cap_is_complete[limit+1] _________________________
tests/hooks/test_launch_level_pre_push.py:2782: in test_cap_is_complete
    list_stub(repo, CAP + delta)
tests/hooks/test_launch_level_pre_push.py:2617: in list_stub
    return git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_________________________ test_budget_shrinks_per_call _________________________
tests/hooks/test_launch_level_pre_push.py:2796: in test_budget_shrinks_per_call
    count = timed_stub(repo, [9.5, 9.5, 7.0, 6.0])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2597: in timed_stub
    git_stub(repo, body)
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_____________ test_refused_grafts_present_before_the_object_stage ______________
tests/hooks/test_launch_level_pre_push.py:2935: in test_refused_grafts_present_before_the_object_stage
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
__________ test_runner_flags_literal_pathspecs_only_on_the_allowance ___________
tests/hooks/test_launch_level_pre_push.py:2951: in test_runner_flags_literal_pathspecs_only_on_the_allowance
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
____ test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused _____
tests/hooks/test_launch_level_pre_push.py:3479: in test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused
    ignored(control, "secret.txt")
tests/hooks/test_launch_level_pre_push.py:1554: in ignored
    assert r.rc == 1 and line in r.err.splitlines(), (r.rc, r.err)
E   AssertionError: (1, "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refuse...nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_info_exclude_blanked_and_0/r/remote.git'
E     ")
E   assert (1 == 1 and 'launch-level pre-push: L2-IGNORED: a governed launch session may not push secret.txt, which the ignore rules match and which a pushed commit adds; the whole push was refused. A person reviews and pushes.' in ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_info_exclude_blanked_and_0/r/remote.git'"])
E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b2367dd50>.rc
E    +  and   ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_info_exclude_blanked_and_0/r/remote.git'"] = <built-in method splitlines of str object at 0x769b247ea5b0>()
E    +    where <built-in method splitlines of str object at 0x769b247ea5b0> = "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_info_exclude_blanked_and_0/r/remote.git'\n".splitlines
E    +      where "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_info_exclude_blanked_and_0/r/remote.git'\n" = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b2367dd50>.err
_ test_symlinked_excludes_file_retargeted_and_restored_inside_check_ignore_is_refused _
tests/hooks/test_launch_level_pre_push.py:3509: in test_symlinked_excludes_file_retargeted_and_restored_inside_check_ignore_is_refused
    ignored(control, "secret.txt")
tests/hooks/test_launch_level_pre_push.py:1554: in ignored
    assert r.rc == 1 and line in r.err.splitlines(), (r.rc, r.err)
E   AssertionError: (1, "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refuse...nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_symlinked_excludes_file_r0/r/remote.git'
E     ")
E   assert (1 == 1 and 'launch-level pre-push: L2-IGNORED: a governed launch session may not push secret.txt, which the ignore rules match and which a pushed commit adds; the whole push was refused. A person reviews and pushes.' in ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_symlinked_excludes_file_r0/r/remote.git'"])
E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b239e8990>.rc
E    +  and   ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_symlinked_excludes_file_r0/r/remote.git'"] = <built-in method splitlines of str object at 0x769b247ea970>()
E    +    where <built-in method splitlines of str object at 0x769b247ea970> = "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_symlinked_excludes_file_r0/r/remote.git'\n".splitlines
E    +      where "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_symlinked_excludes_file_r0/r/remote.git'\n" = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b239e8990>.err
_ test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused _
tests/hooks/test_launch_level_pre_push.py:3536: in test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused
    ignored(control, "sub/deep/secret.env")
tests/hooks/test_launch_level_pre_push.py:1554: in ignored
    assert r.rc == 1 and line in r.err.splitlines(), (r.rc, r.err)
E   AssertionError: (1, "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refuse...nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_nested_rule_directory_ren0/r/remote.git'
E     ")
E   assert (1 == 1 and 'launch-level pre-push: L2-IGNORED: a governed launch session may not push sub/deep/secret.env, which the ignore rules match and which a pushed commit adds; the whole push was refused. A person reviews and pushes.' in ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_nested_rule_directory_ren0/r/remote.git'"])
E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b235c0c50>.rc
E    +  and   ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_nested_rule_directory_ren0/r/remote.git'"] = <built-in method splitlines of str object at 0x769b247ea830>()
E    +    where <built-in method splitlines of str object at 0x769b247ea830> = "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_nested_rule_directory_ren0/r/remote.git'\n".splitlines
E    +      where "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_nested_rule_directory_ren0/r/remote.git'\n" = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b235c0c50>.err
_____________ test_forged_tracking_ref_on_a_new_branch_is_refused ______________
tests/hooks/test_launch_level_pre_push.py:3625: in test_forged_tracking_ref_on_a_new_branch_is_refused
    ignored(r, ".env")
tests/hooks/test_launch_level_pre_push.py:1554: in ignored
    assert r.rc == 1 and line in r.err.splitlines(), (r.rc, r.err)
E   AssertionError: (1, "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refuse...nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_forged_tracking_ref_on_a_0/r/remote.git'
E     ")
E   assert (1 == 1 and 'launch-level pre-push: L2-IGNORED: a governed launch session may not push .env, which the ignore rules match and which a pushed commit adds; the whole push was refused. A person reviews and pushes.' in ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_forged_tracking_ref_on_a_0/r/remote.git'"])
E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b24603e10>.rc
E    +  and   ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_forged_tracking_ref_on_a_0/r/remote.git'"] = <built-in method splitlines of str object at 0x769b247ead30>()
E    +    where <built-in method splitlines of str object at 0x769b247ead30> = "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_forged_tracking_ref_on_a_0/r/remote.git'\n".splitlines
E    +      where "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_forged_tracking_ref_on_a_0/r/remote.git'\n" = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b24603e10>.err
_____ test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs ______
tests/hooks/test_launch_level_pre_push.py:3631: in test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_ test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks _
tests/hooks/test_launch_level_pre_push.py:3659: in test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks
    allowed(r)
tests/hooks/test_launch_level_pre_push.py:466: in allowed
    assert r.rc == 0, r.err
E   AssertionError: launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A person reviews and pushes.
E     error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_clean_new_branch_is_allow1/r/remote.git'
E     
E   assert 1 == 0
E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b232cd810>.rc
_________ test_unreachable_remote_refuses_with_a_clear_message[--refs] _________
tests/hooks/test_launch_level_pre_push.py:3668: in test_unreachable_remote_refuses_with_a_clear_message
    git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_______ test_unreachable_remote_refuses_with_a_clear_message[--get-url] ________
tests/hooks/test_launch_level_pre_push.py:3668: in test_unreachable_remote_refuses_with_a_clear_message
    git_stub(
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_ test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[-x] _
tests/hooks/test_launch_level_pre_push.py:3682: in test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_ test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[--no-verify] _
tests/hooks/test_launch_level_pre_push.py:3682: in test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_ test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[] _
tests/hooks/test_launch_level_pre_push.py:3682: in test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
___ test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote ___
tests/hooks/test_launch_level_pre_push.py:3690: in test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_____________ test_new_branch_to_a_remote_without_refs_is_allowed ______________
tests/hooks/test_launch_level_pre_push.py:3703: in test_new_branch_to_a_remote_without_refs_is_allowed
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
_______________ test_pushurl_differs_from_url_uses_the_push_url ________________
tests/hooks/test_launch_level_pre_push.py:3723: in test_pushurl_differs_from_url_uses_the_push_url
    ignored(r, ".env")
tests/hooks/test_launch_level_pre_push.py:1554: in ignored
    assert r.rc == 1 and line in r.err.splitlines(), (r.rc, r.err)
E   AssertionError: (1, "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refuse...nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_pushurl_differs_from_url_0/r/remote.git'
E     ")
E   assert (1 == 1 and 'launch-level pre-push: L2-IGNORED: a governed launch session may not push .env, which the ignore rules match and which a pushed commit adds; the whole push was refused. A person reviews and pushes.' in ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_pushurl_differs_from_url_0/r/remote.git'"])
E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b23823d50>.rc
E    +  and   ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. ..., "error: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_pushurl_differs_from_url_0/r/remote.git'"] = <built-in method splitlines of str object at 0x769b247eae70>()
E    +    where <built-in method splitlines of str object at 0x769b247eae70> = "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_pushurl_differs_from_url_0/r/remote.git'\n".splitlines
E    +      where "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A...\nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-3409/test_pushurl_differs_from_url_0/r/remote.git'\n" = <tests.hooks.test_launch_level_pre_push.Result object at 0x769b23823d50>.err
__________ test_ls_remote_call_carries_the_github_login_helper_option __________
tests/hooks/test_launch_level_pre_push.py:3733: in test_ls_remote_call_carries_the_github_login_helper_option
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
______________________ test_rewritten_push_url_is_refused ______________________
tests/hooks/test_launch_level_pre_push.py:3762: in test_rewritten_push_url_is_refused
    paths_unknown(r, "the push address is rewritten by the git configuration")
tests/hooks/test_launch_level_pre_push.py:1669: in paths_unknown
    assert lines[0] == head + why + tail, lines[0]
E   AssertionError: launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git missing); the whole push was refused. A person reviews and pushes.
E   assert 'launch-level...s and pushes.' == 'launch-level...s and pushes.'
E     
E     Skipping 64 identical leading characters in diff, use -v to show
E     - ed paths (the push address is rewritten by the git configuration); the whole push was refused. A person reviews and pushes.
E     + ed paths (git missing); the whole push was refused. A person reviews and pushes.
______________ test_unrewritten_push_url_passes_the_address_check ______________
tests/hooks/test_launch_level_pre_push.py:3768: in test_unrewritten_push_url_passes_the_address_check
    calls = git_stub(repo)
            ^^^^^^^^^^^^^^
tests/hooks/test_launch_level_pre_push.py:2563: in git_stub
    install_fake_git(repo, script)
tests/hooks/test_launch_level_pre_push.py:1456: in install_fake_git
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
E   AssertionError: expected one L2_GIT= line, found 0
E   assert 0 == 1
E    +  where 0 = len([])
@@ raw 412-451 sha256=bb0af8872aca02417bba9444a9e0db08c77ecc49927fb0013a93fa89bb2b77ee
=========================== short test summary info ============================
XFAIL tests/hooks/test_launch_level_pre_push.py::test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual - stated residual: a marker that exists only inside one git call is seen by no recheck point
FAILED tests/hooks/test_launch_level_pre_push.py::test_budget_resets_imported_seconds
FAILED tests/hooks/test_launch_level_pre_push.py::test_install_fake_git_replaces_only_the_seam_line
FAILED tests/hooks/test_launch_level_pre_push.py::test_allowed_ordinary_actor_no_git
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_git_missing
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_git_timeout
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_git_exit_128
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_log_fails_after_output
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_output_over_cap
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_raw_output_over_cap
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_record_count_over_cap
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_one_endless_record_is_cut_off
FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_patch_line_over_cap
FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_file_swapped_while_git_decides
FAILED tests/hooks/test_launch_level_pre_push.py::test_graft_made_after_the_check_cannot_hide_a_commit
FAILED tests/hooks/test_launch_level_pre_push.py::test_cap_is_complete[limit-1]
FAILED tests/hooks/test_launch_level_pre_push.py::test_cap_is_complete[limit]
FAILED tests/hooks/test_launch_level_pre_push.py::test_cap_is_complete[limit+1]
FAILED tests/hooks/test_launch_level_pre_push.py::test_budget_shrinks_per_call
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_grafts_present_before_the_object_stage
FAILED tests/hooks/test_launch_level_pre_push.py::test_runner_flags_literal_pathspecs_only_on_the_allowance
FAILED tests/hooks/test_launch_level_pre_push.py::test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused
FAILED tests/hooks/test_launch_level_pre_push.py::test_symlinked_excludes_file_retargeted_and_restored_inside_check_ignore_is_refused
FAILED tests/hooks/test_launch_level_pre_push.py::test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused
FAILED tests/hooks/test_launch_level_pre_push.py::test_forged_tracking_ref_on_a_new_branch_is_refused
FAILED tests/hooks/test_launch_level_pre_push.py::test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs
FAILED tests/hooks/test_launch_level_pre_push.py::test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks
FAILED tests/hooks/test_launch_level_pre_push.py::test_unreachable_remote_refuses_with_a_clear_message[--refs]
FAILED tests/hooks/test_launch_level_pre_push.py::test_unreachable_remote_refuses_with_a_clear_message[--get-url]
FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[-x]
FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[--no-verify]
FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[]
FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote
FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_to_a_remote_without_refs_is_allowed
FAILED tests/hooks/test_launch_level_pre_push.py::test_pushurl_differs_from_url_uses_the_push_url
FAILED tests/hooks/test_launch_level_pre_push.py::test_ls_remote_call_carries_the_github_login_helper_option
FAILED tests/hooks/test_launch_level_pre_push.py::test_rewritten_push_url_is_refused
FAILED tests/hooks/test_launch_level_pre_push.py::test_unrewritten_push_url_passes_the_address_check
37 failed, 374 deselected, 1 xfailed, 1 warning in 34.50s
