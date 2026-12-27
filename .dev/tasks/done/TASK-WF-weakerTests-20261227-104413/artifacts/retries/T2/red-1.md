argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=13 of=14 truncated=no
raw: .dev/evidence/TASK-WF-weakerTests-20261227-104413/red-1-20261227T110407Z-edf2a8bf.log sha256=edf2a8bf153fdb868f2ecab3052e44432aaf0e505d7c556868b7bcaf7d45b8b6 bytes=1327 lines=14 redactions=0
@@ raw 2-14 sha256=56209ccdf33bf8b0ef2d0d837f3a458741b5253de9645cf84a1a49d52b818fb1
==================================== ERRORS ====================================
______ ERROR at setup of test_pool_screen_and_run_over_a_made_up_history _______
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:129: in history
    monkeypatch.setattr(check, "REPO", repo)
E   AttributeError: <module 'weaker_tests.check' from '/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/weaker_tests/check.py'> has no attribute 'REPO'
_ ERROR at setup of test_prepare_replaces_a_broken_case_and_pilot_writes_rows __
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:129: in history
    monkeypatch.setattr(check, "REPO", repo)
E   AttributeError: <module 'weaker_tests.check' from '/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/weaker_tests/check.py'> has no attribute 'REPO'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_pool_screen_and_run_over_a_made_up_history
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_prepare_replaces_a_broken_case_and_pilot_writes_rows
25 passed, 2 errors in 1.93s
