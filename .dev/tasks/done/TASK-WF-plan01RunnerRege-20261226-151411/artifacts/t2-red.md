argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=10 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t2-red-20261226T152825Z-d4d66b53.log sha256=d4d66b533aafa8046c0124dd6d88df313d3cc2f815e241d9cfddec3657bcc151 bytes=762 lines=10 redactions=0
@@ raw 2-10 sha256=1f20250ba163d9dc9ad4c432e46844b85c97c29d1f2f8fd37910ac528d0305a6
=================================== FAILURES ===================================
________________________________ test_j1_exists ________________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py:16: in test_j1_exists
    assert JOBS / "J1" / "ISSUE.md" in _issues()
E   AssertionError: assert ((PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs') / 'J1') / 'ISSUE.md') in []
E    +  where [] = _issues()
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py::test_j1_exists
1 failed, 3 passed in 0.05s
