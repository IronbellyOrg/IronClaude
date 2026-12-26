argv: uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider -k gh_word_outside_command_position -rA
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=95 of=103 truncated=no
raw: .dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/t1-red-run-20261226T123131Z-7d305b49.log sha256=7d305b493b228f558e2b2a733778518f59a6e9380aaefaf7ffb0d86b0ac66215 bytes=8604 lines=103 redactions=0
@@ raw 2-74 sha256=815d323e77dc9c31c6acb50b6a12e8c7cb3e53f6e7620194d7258389e75c5c54
=================================== FAILURES ===================================
_________ test_gh_named_cases[gh-gh_word_outside_command_position-0-W] _________
tests/hooks/test_launch_level_guard.py:3209: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
________ test_gh_named_cases[gh-gh_word_outside_command_position-0-WA] _________
tests/hooks/test_launch_level_guard.py:3209: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_________ test_gh_named_cases[gh-gh_word_outside_command_position-0-F] _________
tests/hooks/test_launch_level_guard.py:3209: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
________ test_gh_named_cases[gh-gh_word_outside_command_position-0-FS] _________
tests/hooks/test_launch_level_guard.py:3209: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_________ test_gh_named_cases[gh-gh_word_outside_command_position-1-W] _________
tests/hooks/test_launch_level_guard.py:3209: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
________ test_gh_named_cases[gh-gh_word_outside_command_position-1-WA] _________
tests/hooks/test_launch_level_guard.py:3209: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
_________ test_gh_named_cases[gh-gh_word_outside_command_position-1-F] _________
tests/hooks/test_launch_level_guard.py:3209: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
________ test_gh_named_cases[gh-gh_word_outside_command_position-1-FS] _________
tests/hooks/test_launch_level_guard.py:3209: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2578: in _git_case
    _assert_decision(result, tmp_path, msg_id, level, text=msg_id is not None)
tests/hooks/test_launch_level_guard.py:935: in _assert_decision
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
@@ raw 82-103 sha256=50fe5a72d9aa680448d988ffbc43d6c7b9deae27652dfed8a21b284bd911d13f
=========================== short test summary info ============================
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-2-W]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-2-WA]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-2-F]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-2-FS]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-3-W]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-3-WA]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-3-F]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-3-FS]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-4-W]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-4-WA]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-4-F]
PASSED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-4-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-0-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-0-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-0-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-0-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-1-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-1-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-1-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-1-FS]
8 failed, 12 passed, 4643 deselected, 1 warning in 6.01s
