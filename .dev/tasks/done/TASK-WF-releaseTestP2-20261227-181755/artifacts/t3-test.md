argv: timeout 110 uv run --extra dev pytest tests/skills/test_release_testing_live_session.py tests/skills/test_release_testing_baselines.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=139 of=146 truncated=no
raw: .dev/evidence/TASK-WF-releaseTestP2-20261227-181755/t3-test-20261227T183602Z-d03e123a.log sha256=d03e123a7b322ee339a87dd505ba8aed6bb28a10809c5d6f8ad4dec6571d2628 bytes=14415 lines=146 redactions=0
@@ raw 2-117 sha256=390ba455a14c306c7de1f6ff05d1d86c893b1825b13030e0ecc287b3c0398e34
=================================== FAILURES ===================================
_______________ test_ready_updates_only_when_the_commit_differs ________________
tests/skills/test_release_testing_live_session.py:172: in test_ready_updates_only_when_the_commit_differs
    assert res.returncode == 0, res.stdout
E   AssertionError: 
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
________________ test_ready_reports_commit_differs_at_the_bound ________________
tests/skills/test_release_testing_live_session.py:187: in test_ready_reports_commit_differs_at_the_bound
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
_____________________ test_ready_restarts_a_silent_forward _____________________
tests/skills/test_release_testing_live_session.py:195: in test_ready_restarts_a_silent_forward
    assert res.returncode == 0, res.stdout
E   AssertionError: 
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
__________________ test_ready_refuses_while_a_session_is_open __________________
tests/skills/test_release_testing_live_session.py:210: in test_ready_refuses_while_a_session_is_open
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
________ test_setup_saves_the_env_file_and_the_settings_with_path_first ________
tests/skills/test_release_testing_live_session.py:222: in test_setup_saves_the_env_file_and_the_settings_with_path_first
    assert res.returncode == 0, res.stdout
E   AssertionError: 
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
_________ test_setup_writes_no_settings_file_when_nothing_is_exported __________
tests/skills/test_release_testing_live_session.py:240: in test_setup_writes_no_settings_file_when_nothing_is_exported
    assert res.returncode == 0, res.stdout
E   AssertionError: 
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
_______________ test_setup_refuses_a_block_whose_command_failed ________________
tests/skills/test_release_testing_live_session.py:249: in test_setup_refuses_a_block_whose_command_failed
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
_______________ test_setup_refuses_a_block_whose_pipeline_failed _______________
tests/skills/test_release_testing_live_session.py:256: in test_setup_refuses_a_block_whose_pipeline_failed
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
_________ test_setup_refuses_when_the_settings_file_cannot_be_written __________
tests/skills/test_release_testing_live_session.py:268: in test_setup_refuses_when_the_settings_file_cannot_be_written
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
________________ test_setup_refuses_when_the_save_cannot_write _________________
tests/skills/test_release_testing_live_session.py:278: in test_setup_refuses_when_the_save_cannot_write
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
___________________ test_setup_refuses_a_folder_outside_tmp ____________________
tests/skills/test_release_testing_live_session.py:288: in test_setup_refuses_a_folder_outside_tmp
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
____ test_check_reports_the_block_exit_and_refuses_when_the_block_never_ran ____
tests/skills/test_release_testing_live_session.py:300: in test_check_reports_the_block_exit_and_refuses_when_the_block_never_ran
    assert res.returncode == 0, res.stdout
E   AssertionError: 
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
__________ test_open_launches_a_terminal_session_and_saves_the_screen __________
tests/skills/test_release_testing_live_session.py:311: in test_open_launches_a_terminal_session_and_saves_the_screen
    assert res.returncode == 0, res.stdout
E   AssertionError: 
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
________________ test_send_to_a_blocked_session_prints_blocked _________________
tests/skills/test_release_testing_live_session.py:341: in test_send_to_a_blocked_session_prints_blocked
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
____________________ test_send_with_no_screen_is_never_idle ____________________
tests/skills/test_release_testing_live_session.py:352: in test_send_with_no_screen_is_never_idle
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
_______________ test_send_refuses_a_handle_this_run_did_not_open _______________
tests/skills/test_release_testing_live_session.py:363: in test_send_refuses_a_handle_this_run_did_not_open
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
______ test_close_drops_the_handle_only_when_the_terminal_is_proved_gone _______
tests/skills/test_release_testing_live_session.py:375: in test_close_drops_the_handle_only_when_the_terminal_is_proved_gone
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
_____________ test_the_workspace_the_skill_names_is_still_accepted _____________
tests/skills/test_release_testing_live_session.py:418: in test_the_workspace_the_skill_names_is_still_accepted
    assert res.returncode == 0, (res.stdout, res.stderr)
E   AssertionError: ('', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills/sc-release-testing-protocol/script... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'
E     ')
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
_______________ test_setup_keeps_both_saved_files_to_their_owner _______________
tests/skills/test_release_testing_live_session.py:425: in test_setup_keeps_both_saved_files_to_their_owner
    assert res.returncode == 0, res.stdout
E   AssertionError: 
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
__________ test_setup_never_writes_through_a_link_at_a_guessable_name __________
tests/skills/test_release_testing_live_session.py:441: in test_setup_never_writes_through_a_link_at_a_guessable_name
    assert res.returncode == 0, res.stdout
E   AssertionError: 
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
________________ test_the_site_specific_file_and_port_are_named ________________
tests/skills/test_release_testing_live_session.py:451: in test_the_site_specific_file_and_port_are_named
    assert res.returncode == 1
E   assert 2 == 1
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills... 69: `[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"\'\n').returncode
@@ raw 124-146 sha256=6867adee3fea648f9601c00ed9da96b1c577afcf7c15da602a8d68daddc49825
=========================== short test summary info ============================
FAILED tests/skills/test_release_testing_live_session.py::test_ready_updates_only_when_the_commit_differs
FAILED tests/skills/test_release_testing_live_session.py::test_ready_reports_commit_differs_at_the_bound
FAILED tests/skills/test_release_testing_live_session.py::test_ready_restarts_a_silent_forward
FAILED tests/skills/test_release_testing_live_session.py::test_ready_refuses_while_a_session_is_open
FAILED tests/skills/test_release_testing_live_session.py::test_setup_saves_the_env_file_and_the_settings_with_path_first
FAILED tests/skills/test_release_testing_live_session.py::test_setup_writes_no_settings_file_when_nothing_is_exported
FAILED tests/skills/test_release_testing_live_session.py::test_setup_refuses_a_block_whose_command_failed
FAILED tests/skills/test_release_testing_live_session.py::test_setup_refuses_a_block_whose_pipeline_failed
FAILED tests/skills/test_release_testing_live_session.py::test_setup_refuses_when_the_settings_file_cannot_be_written
FAILED tests/skills/test_release_testing_live_session.py::test_setup_refuses_when_the_save_cannot_write
FAILED tests/skills/test_release_testing_live_session.py::test_setup_refuses_a_folder_outside_tmp
FAILED tests/skills/test_release_testing_live_session.py::test_check_reports_the_block_exit_and_refuses_when_the_block_never_ran
FAILED tests/skills/test_release_testing_live_session.py::test_open_launches_a_terminal_session_and_saves_the_screen
FAILED tests/skills/test_release_testing_live_session.py::test_send_to_a_blocked_session_prints_blocked
FAILED tests/skills/test_release_testing_live_session.py::test_send_with_no_screen_is_never_idle
FAILED tests/skills/test_release_testing_live_session.py::test_send_refuses_a_handle_this_run_did_not_open
FAILED tests/skills/test_release_testing_live_session.py::test_close_drops_the_handle_only_when_the_terminal_is_proved_gone
FAILED tests/skills/test_release_testing_live_session.py::test_the_workspace_the_skill_names_is_still_accepted
FAILED tests/skills/test_release_testing_live_session.py::test_setup_keeps_both_saved_files_to_their_owner
FAILED tests/skills/test_release_testing_live_session.py::test_setup_never_writes_through_a_link_at_a_guessable_name
FAILED tests/skills/test_release_testing_live_session.py::test_the_site_specific_file_and_port_are_named
21 failed, 32 passed, 1 warning in 3.60s
