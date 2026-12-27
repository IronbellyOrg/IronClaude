argv: uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q -p no:cacheprovider -k 'guarded_call and linked-worktree-work-tree' --tb=line
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=13 of=20 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/t2-fail-3-20261226T234517Z-6477b824.log sha256=6477b824c107bc8c0eaa1eb887b45f3c350f4f93e17ac138bf79faca2de30eed bytes=2392 lines=20 redactions=0
@@ raw 2-10 sha256=4a05df3c645866999fba96c1b82840149445be695203570fcb715ca775478091
=================================== FAILURES ===================================
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3271/test_guarded_call_names_what_i0/copy'), '')
    assert 0 == 4
     +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...st-3271/test_guarded_call_names_what_i0/copy', 'status', '--porcelain', '--', '.'], returncode=0, stdout='', stderr='').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:1754: AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3271/test_guarded_call_names_what_i0/copy'), '')
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3271/test_guarded_call_names_what_i1/copy'), '')
    assert 0 == 4
     +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...st-3271/test_guarded_call_names_what_i1/copy', 'status', '--porcelain', '--', '.'], returncode=0, stdout='', stderr='').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:1754: AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3271/test_guarded_call_names_what_i1/copy'), '')
@@ raw 17-20 sha256=2deb97910962dce1537cf1ea313f404dfe71a623da668044a81399d494f27cca
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[linked-worktree-work-tree-without-a-value]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[linked-worktree-work-tree-without-a-value-in-per-worktree-settings]
2 failed, 175 deselected, 1 warning in 1.94s
