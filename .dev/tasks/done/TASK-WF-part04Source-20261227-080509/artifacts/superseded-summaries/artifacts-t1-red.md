argv: uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider -k gh_auth
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=990 of=2059 truncated=yes
raw: .dev/evidence/TASK-WF-part04Source-20261227-080509/t1-red-20261227T083126Z-b67b0fe7.log sha256=b67b0fe74feecda73d5c669f4fbb864919c48676bd28660d99c80454ae90b510 bytes=160889 lines=2059 redactions=0
@@ raw 5-787 sha256=6a5f8ad2e08efbfc2a4e3ad847e5ecad4877593bc349fdfb32eb62edd440b5b5
=================================== FAILURES ===================================
_________________ test_speed_gh_auth_long_commands[late-match] _________________
tests/hooks/test_launch_level_guard.py:3297: in test_speed_gh_auth_long_commands
    assert result.returncode == code
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-10-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-10-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-10-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-10-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-11-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-11-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-11-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-11-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-12-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-12-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-12-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-12-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-13-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-13-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-13-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-13-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-14-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-14-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-14-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-14-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-15-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-15-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-15-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-15-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-16-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-16-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-16-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-16-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-17-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-17-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-17-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-17-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-18-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-18-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-18-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-18-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-19-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-19-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-19-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-19-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-20-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-20-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-20-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-20-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-21-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-21-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-21-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-21-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-22-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-22-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-22-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-22-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-23-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-23-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-23-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-23-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-24-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-24-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-24-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-24-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-25-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-25-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-25-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-25-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-26-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-26-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-26-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-26-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-27-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-27-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-27-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-27-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-28-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-28-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-28-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-28-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-29-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-29-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-29-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-29-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-30-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-30-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-30-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-30-FS] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-31-W] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
______________ test_gh_named_cases[gh-gh_auth_status_only-31-WA] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_______________ test_gh_named_cases[gh-gh_auth_status_only-31-F] _______________
tests/hooks/test_launch_level_guard.py:3310: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
@@ raw 1853-2059 sha256=b21b73d1c0b168737b572ccc91f1e29dde9c3af1c25c6f7958c6edb60d402608
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard.py::test_speed_gh_auth_long_commands[late-match]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-10-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-10-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-10-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-10-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-11-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-11-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-11-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-11-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-12-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-12-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-12-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-12-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-13-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-13-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-13-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-13-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-14-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-14-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-14-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-14-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-15-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-15-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-15-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-15-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-16-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-16-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-16-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-16-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-17-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-17-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-17-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-17-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-18-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-18-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-18-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-18-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-19-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-19-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-19-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-19-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-20-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-20-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-20-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-20-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-21-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-21-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-21-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-21-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-22-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-22-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-22-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-22-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-23-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-23-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-23-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-23-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-24-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-24-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-24-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-24-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-25-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-25-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-25-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-25-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-26-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-26-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-26-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-26-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-27-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-27-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-27-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-27-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-28-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-28-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-28-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-28-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-29-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-29-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-29-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-29-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-30-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-30-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-30-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-30-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-31-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-31-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-31-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-31-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-32-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-32-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-32-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-32-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-33-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-33-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-33-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-33-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-34-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-34-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-34-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-34-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-35-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-35-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-35-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-35-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-36-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-36-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-36-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-36-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-37-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-37-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-37-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-37-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-38-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-38-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-38-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-38-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-39-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-39-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-39-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-39-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-40-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-40-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-40-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-40-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-41-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-41-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-41-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-41-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-42-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-42-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-42-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-42-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-43-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-43-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-43-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-43-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-44-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-44-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-44-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-44-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-45-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-45-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-45-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-45-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-46-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-46-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-46-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-46-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-47-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-47-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-47-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-47-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-48-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-48-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-48-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-48-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-50-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-50-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-50-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-50-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-51-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-51-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-51-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-51-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-52-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-52-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-52-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-52-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-53-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-53-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-53-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-53-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-54-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-54-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-54-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-54-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-55-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-55-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-55-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-55-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-56-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-56-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-56-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-56-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-57-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-57-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-57-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-57-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-58-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-58-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-58-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-58-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-59-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-59-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-59-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-59-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-60-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-60-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-60-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-60-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-61-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-61-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-61-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_auth_status_only-61-FS]
205 failed, 49 passed, 4663 deselected, 1 warning in 37.98s
@@ cut 1069 lines; see raw
