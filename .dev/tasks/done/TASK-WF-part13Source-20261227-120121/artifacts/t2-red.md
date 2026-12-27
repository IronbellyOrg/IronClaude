argv: uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider -k 'speed_long_commands or long_path or quote_scan'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=27 of=34 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/t2-red-20261227T123141Z-44aa45b7.log sha256=44aa45b7c2dd48317b3e617051f6cfb6602be0bca943953e70733cbeb679538e bytes=3805 lines=34 redactions=0
@@ raw 2-22 sha256=c37c183d75cf0304cd73da4446cdb8b0c95cee75683dbeeaa4ae5ad3c6aa4e5f
=================================== FAILURES ===================================
______________ test_speed_long_commands_are_classified[git-word] _______________
tests/hooks/test_launch_level_guard.py:3388: in test_speed_long_commands_are_classified
    assert result.returncode == code
E   AssertionError: assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/...h the Write tool and pass it with git commit -F <file> or gh ... --body-file <file>, or reword the search or title.\n').returncode
_______________ test_speed_long_commands_are_classified[gh-word] _______________
tests/hooks/test_launch_level_guard.py:3388: in test_speed_long_commands_are_classified
    assert result.returncode == code
E   AssertionError: assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/...h the Write tool and pass it with git commit -F <file> or gh ... --body-file <file>, or reword the search or title.\n').returncode
_____________ test_speed_long_commands_are_classified[quoted-add] ______________
tests/hooks/test_launch_level_guard.py:3388: in test_speed_long_commands_are_classified
    assert result.returncode == code
E   AssertionError: assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/...h the Write tool and pass it with git commit -F <file> or gh ... --body-file <file>, or reword the search or title.\n').returncode
___________ test_speed_long_commands_are_classified[open-quote-add] ____________
tests/hooks/test_launch_level_guard.py:3389: in test_speed_long_commands_are_classified
    assert b"64 KB" not in result.stderr
E   AssertionError: assert b'64 KB' not in b'/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh: line 102...th the Write tool and pass it with git commit -F <file> or gh ... --body-file <file>, or reword the search or title.\n'
E    +  where b'/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh: line 102...th the Write tool and pass it with git commit -F <file> or gh ... --body-file <file>, or reword the search or title.\n' = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/...h the Write tool and pass it with git commit -F <file> or gh ... --body-file <file>, or reword the search or title.\n').stderr
@@ raw 29-34 sha256=311ac2ac389abb64a434e8d594525edd5473885aaafd7f0e8db1ab0af7e578a3
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard.py::test_speed_long_commands_are_classified[git-word]
FAILED tests/hooks/test_launch_level_guard.py::test_speed_long_commands_are_classified[gh-word]
FAILED tests/hooks/test_launch_level_guard.py::test_speed_long_commands_are_classified[quoted-add]
FAILED tests/hooks/test_launch_level_guard.py::test_speed_long_commands_are_classified[open-quote-add]
4 failed, 5 passed, 4924 deselected, 1 warning in 33.10s
