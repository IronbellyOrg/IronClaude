argv: uv run pytest tests/hooks/test_worker_stop_guard_identity.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=77 of=84 truncated=no
raw: .dev/evidence/TASK-WF-plan02StopGuardN-20261226-202000/t1-red-20261226T205321Z-c4d41888.log sha256=c4d41888c59137a896beee0f38f94b4cb5f6ade0e22d1da0c7eaf584d32d765f bytes=7057 lines=84 redactions=0
@@ raw 2-65 sha256=e795a3c001f2db9fdcc6042d28514e288d5f5215cc5a325cf6b45ce9df1f1d77
=================================== FAILURES ===================================
_________________ test_only_orca_ide_with_an_open_task_blocks __________________
tests/hooks/test_worker_stop_guard_identity.py:570: in test_only_orca_ide_with_an_open_task_blocks
    assert _blocked(done)
E   AssertionError: assert False
E    +  where False = _blocked(CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/worker-stop-guard.sh'], returncode=0, stdout=b'', stderr=b''))
______ test_orca_ide_open_task_blocks_when_orca_does_not_show_it[exit_3] _______
tests/hooks/test_worker_stop_guard_identity.py:586: in test_orca_ide_open_task_blocks_when_orca_does_not_show_it
    assert _blocked(done)
E   AssertionError: assert False
E    +  where False = _blocked(CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/worker-stop-guard.sh'], returncode=0, stdout=b'', stderr=b''))
_____ test_orca_ide_open_task_blocks_when_orca_does_not_show_it[not_json] ______
tests/hooks/test_worker_stop_guard_identity.py:586: in test_orca_ide_open_task_blocks_when_orca_does_not_show_it
    assert _blocked(done)
E   AssertionError: assert False
E    +  where False = _blocked(CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/worker-stop-guard.sh'], returncode=0, stdout=b'', stderr=b''))
______ test_orca_ide_open_task_blocks_when_orca_does_not_show_it[no_row] _______
tests/hooks/test_worker_stop_guard_identity.py:586: in test_orca_ide_open_task_blocks_when_orca_does_not_show_it
    assert _blocked(done)
E   AssertionError: assert False
E    +  where False = _blocked(CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/worker-stop-guard.sh'], returncode=0, stdout=b'', stderr=b''))
____ test_orca_ide_open_task_blocks_when_orca_does_not_show_it[closed_row] _____
tests/hooks/test_worker_stop_guard_identity.py:586: in test_orca_ide_open_task_blocks_when_orca_does_not_show_it
    assert _blocked(done)
E   AssertionError: assert False
E    +  where False = _blocked(CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/worker-stop-guard.sh'], returncode=0, stdout=b'', stderr=b''))
_ test_orca_ide_open_task_blocks_when_orca_does_not_show_it[three_slow_pages] __
tests/hooks/test_worker_stop_guard_identity.py:586: in test_orca_ide_open_task_blocks_when_orca_does_not_show_it
    assert _blocked(done)
E   AssertionError: assert False
E    +  where False = _blocked(CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/worker-stop-guard.sh'], returncode=0, stdout=b'', stderr=b''))
__________ test_orca_ending_with_status_124_still_lets_orca_ide_block __________
tests/hooks/test_worker_stop_guard_identity.py:605: in test_orca_ending_with_status_124_still_lets_orca_ide_block
    assert _blocked(done)
E   AssertionError: assert False
E    +  where False = _blocked(CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/worker-stop-guard.sh'], returncode=0, stdout=b'', stderr=b''))
_______________ test_only_orca_ide_failing_is_logged_and_allowed _______________
tests/hooks/test_worker_stop_guard_identity.py:616: in test_only_orca_ide_failing_is_logged_and_allowed
    assert (row["identity_reason"], row["orca_exit"]) == ("orca_exit_nonzero", 3)
E   AssertionError: assert ('tool_missing', None) == ('orca_exit_nonzero', 3)
E     
E     At index 0 diff: 'tool_missing' != 'orca_exit_nonzero'
E     Use -v to get more diff
______ test_only_orca_ide_in_log_mode_logs_would_block_and_prints_nothing ______
tests/hooks/test_worker_stop_guard_identity.py:634: in test_only_orca_ide_in_log_mode_logs_would_block_and_prints_nothing
    assert (row["mode"], row["would_block"], row["decision"]) == ("log", True, "allow")
E   AssertionError: assert ('log', None, 'allow') == ('log', True, 'allow')
E     
E     At index 1 diff: None != True
E     Use -v to get more diff
________ test_orca_on_path_is_yes_with_either_name_and_no_with_neither _________
tests/hooks/test_worker_stop_guard_identity.py:639: in test_orca_on_path_is_yes_with_either_name_and_no_with_neither
    assert rows[0]["orca_on_path"] == "yes"
E   AssertionError: assert 'no' == 'yes'
E     
E     - yes
E     + no
______ test_three_stops_share_the_limit_of_two_blocks_between_both_names _______
tests/hooks/test_worker_stop_guard_identity.py:677: in test_three_stops_share_the_limit_of_two_blocks_between_both_names
    assert [blocked for blocked, _ in stops] == [True, True, False]
E   assert [False, False, True] == [True, True, False]
E     
E     At index 0 diff: False != True
E     Use -v to get more diff
@@ raw 72-84 sha256=e6ce709dfd24c25bbc870e890c312201f5419d1c30f2dde951626ebeaa3811d7
=========================== short test summary info ============================
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_only_orca_ide_with_an_open_task_blocks
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_orca_ide_open_task_blocks_when_orca_does_not_show_it[exit_3]
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_orca_ide_open_task_blocks_when_orca_does_not_show_it[not_json]
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_orca_ide_open_task_blocks_when_orca_does_not_show_it[no_row]
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_orca_ide_open_task_blocks_when_orca_does_not_show_it[closed_row]
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_orca_ide_open_task_blocks_when_orca_does_not_show_it[three_slow_pages]
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_orca_ending_with_status_124_still_lets_orca_ide_block
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_only_orca_ide_failing_is_logged_and_allowed
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_only_orca_ide_in_log_mode_logs_would_block_and_prints_nothing
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_orca_on_path_is_yes_with_either_name_and_no_with_neither
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_three_stops_share_the_limit_of_two_blocks_between_both_names
11 failed, 36 passed, 1 warning in 11.57s
