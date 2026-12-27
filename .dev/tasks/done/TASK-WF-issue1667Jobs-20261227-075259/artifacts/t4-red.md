argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=24 of=25 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t4-red-20261227T082709Z-89042c5b.log sha256=89042c5bb404346bb5047292a7d2935933144b2ef5550aee7e4aecf8530aa36c bytes=2648 lines=25 redactions=0
@@ raw 2-25 sha256=567dfbb766a76b52cfea68713d0565d849611afa1242205590f699b72b3918a8
=================================== FAILURES ===================================
_ test_a_check_that_crashes_prints_nothing_or_hangs[raise RuntimeError('boom')-check-error] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:122: in test_a_check_that_crashes_prints_nothing_or_hangs
    monkeypatch.setattr(run, "HIDDEN_CHECK_SECONDS", 1 if reason == "hidden-check" else 60)
E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/run.py'> has no attribute 'HIDDEN_CHECK_SECONDS'
_____ test_a_check_that_crashes_prints_nothing_or_hangs[pass-check-error] ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:122: in test_a_check_that_crashes_prints_nothing_or_hangs
    monkeypatch.setattr(run, "HIDDEN_CHECK_SECONDS", 1 if reason == "hidden-check" else 60)
E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/run.py'> has no attribute 'HIDDEN_CHECK_SECONDS'
_ test_a_check_that_crashes_prints_nothing_or_hangs[import time\ntime.sleep(30)-hidden-check] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:122: in test_a_check_that_crashes_prints_nothing_or_hangs
    monkeypatch.setattr(run, "HIDDEN_CHECK_SECONDS", 1 if reason == "hidden-check" else 60)
E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/run.py'> has no attribute 'HIDDEN_CHECK_SECONDS'
________________________ test_a_check_gets_two_minutes _________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:128: in test_a_check_gets_two_minutes
    assert run.HIDDEN_CHECK_SECONDS == 120
           ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'HIDDEN_CHECK_SECONDS'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_a_check_that_crashes_prints_nothing_or_hangs[raise RuntimeError('boom')-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_a_check_that_crashes_prints_nothing_or_hangs[pass-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_a_check_that_crashes_prints_nothing_or_hangs[import time\ntime.sleep(30)-hidden-check]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_a_check_gets_two_minutes
4 failed, 14 passed in 22.06s
