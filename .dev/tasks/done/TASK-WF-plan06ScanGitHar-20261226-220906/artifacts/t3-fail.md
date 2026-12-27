argv: uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q -p no:cacheprovider -k test_scan_ --tb=line
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=62 of=69 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/t3-fail-20261226T235808Z-e258998f.log sha256=e258998fc3517e7afa9b5fa9afb9809df0ec656919ee247d2e93c27f0b8f796b bytes=5283 lines=69 redactions=0
@@ raw 2-54 sha256=d2a85b08efd0d87ceb55d960c7f8907161a3a0c5d50c75e93da0a0a8cd26baf9
=================================== FAILURES ===================================
E   AssertionError:   local g=(git -c core.fsmonitor=false -c core.hooksPath=/dev/null
    assert not <re.Match object; span=(11, 14), match='git'>
     +  where <re.Match object; span=(11, 14), match='git'> = <function search at 0x7a41f1631080>('\\bgit\\b', '  local g=(git -c core.fsmonitor=false -c core.hooksPath=/dev/null')
     +    where <function search at 0x7a41f1631080> = re.search
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:1901: AssertionError:   local g=(git -c core.fsmonitor=false -c core.hooksPath=/dev/null
E   AssertionError: assert {'is_repo': T...ged': '', ...} == {'is_repo': False}
      
      Differing items:
      {'is_repo': True} != {'is_repo': False}
      Left contains 4 more items:
      {'dirty_files': 0, 'last_commit': '', 'unstaged': '', 'untracked': 0}
      Use -v to get more diff
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:1969: AssertionError: assert {'is_repo': T...ged': '', ...} == {'is_repo': False}
E   AssertionError: assert {'is_repo': T...tion(-)', ...} == {'is_repo': False}
      
      Differing items:
      {'is_repo': True} != {'is_repo': False}
      Left contains 4 more items:
      {'dirty_files': 1,
       'last_commit': '2026-12-26 23:56:24 +0000 5bad1cd first',
       'unstaged': ' 1 file changed, 1 deletion(-)',
       'untracked': 0}
      Use -v to get more diff
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:1969: AssertionError: assert {'is_repo': T...tion(-)', ...} == {'is_repo': False}
E   AssertionError: assert {'is_repo': T...ged': '', ...} == {'is_repo': False}
      
      Differing items:
      {'is_repo': True} != {'is_repo': False}
      Left contains 4 more items:
      {'dirty_files': 0,
       'last_commit': '2026-12-26 23:56:24 +0000 5bad1cd first',
       'unstaged': '',
       'untracked': 0}
      Use -v to get more diff
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:1969: AssertionError: assert {'is_repo': T...ged': '', ...} == {'is_repo': False}
E   AssertionError: assert {'is_repo': T...tion(+)', ...} == {'is_repo': False}
      
      Differing items:
      {'is_repo': True} != {'is_repo': False}
      Left contains 4 more items:
      {'dirty_files': 2,
       'last_commit': '2026-12-26 23:56:25 +0000 76f80d8 first',
       'unstaged': ' 1 file changed, 1 insertion(+)',
       'untracked': 1}
      Use -v to get more diff
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:1989: AssertionError: assert {'is_repo': T...tion(+)', ...} == {'is_repo': False}
E   assert 'stand-in failure' in ''
     +  where '' = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').stderr
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2005: assert 'stand-in failure' in ''
E   assert 'stand-in failure' in ''
     +  where '' = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').stderr
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2005: assert 'stand-in failure' in ''
@@ raw 61-69 sha256=a6eb2f5b668614793b5e0a533fc3ee091121793faa2157dcf4443d6b2dc74a5a
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_scan_starts_git_only_through_the_guarded_call
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_scan_names_a_repository_it_does_not_check[format-version-2]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_scan_names_a_repository_it_does_not_check[work-tree-elsewhere]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_scan_names_a_repository_it_does_not_check[bare-true]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_scan_names_a_missing_guarded_call
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_scan_names_a_failed_listing_or_log[ls-files-git untracked files in]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_scan_names_a_failed_listing_or_log[log-git last commit in]
7 failed, 4 passed, 175 deselected, 1 warning in 107.37s (0:01:47)
