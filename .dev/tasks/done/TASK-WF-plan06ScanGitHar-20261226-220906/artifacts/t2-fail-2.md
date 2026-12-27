argv: uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q -p no:cacheprovider -k 'names_what_it_does_not_check and (text-after or head-is-a-link)'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=24 of=31 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/t2-fail-2-20261226T225716Z-f1eebd09.log sha256=f1eebd09fddb4658370ee481a7100be6f9b08764b46456ecd9ca071b262da264 bytes=3181 lines=31 redactions=0
@@ raw 2-20 sha256=ff1afc641d6cf99a464664c0bb538794b89e3f4747a9d30083591b7d5332d97a
=================================== FAILURES ===================================
_ test_guarded_call_names_what_it_does_not_check[git-file-with-text-after-its-line] _
tests/unit/test_crash_recovery_bootstrap.py:1642: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3214/test_guarded_call_names_what_i0/project'), '')
E   assert 0 == 4
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...roject', 'status', '--porcelain', '--', '.'], returncode=0, stdout=' M f.txt\n?? new.txt\n?? sub/new.txt\n', stderr='').returncode
________ test_guarded_call_names_what_it_does_not_check[head-is-a-link] ________
tests/unit/test_crash_recovery_bootstrap.py:1642: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3214/test_guarded_call_names_what_i1/project'), '')
E   assert 0 == 4
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...roject', 'status', '--porcelain', '--', '.'], returncode=0, stdout=' M f.txt\n?? new.txt\n?? sub/new.txt\n', stderr='').returncode
_ test_guarded_call_names_what_it_does_not_check[commondir-with-text-after-its-line] _
tests/unit/test_crash_recovery_bootstrap.py:1642: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3214/test_guarded_call_names_what_i2/copy'), '')
E   assert 0 == 4
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...st-3214/test_guarded_call_names_what_i2/copy', 'status', '--porcelain', '--', '.'], returncode=0, stdout='', stderr='').returncode
@@ raw 27-31 sha256=385f1568b651264765572364dfeef7e532c037a356fdb605c8adc108e785f634
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-file-with-text-after-its-line]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[head-is-a-link]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[commondir-with-text-after-its-line]
3 failed, 159 deselected, 1 warning in 2.22s
