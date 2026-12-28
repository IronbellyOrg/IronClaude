argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=52 of=53 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t2-red-20261227T203248Z-3b82306e.log sha256=3b82306e827396d6adb41d051da9f35ac0db1f7b541fbc32a71ff5e0e811556b bytes=3643 lines=53 redactions=0
@@ raw 2-53 sha256=866c515ef58f462e7a287df66696a963a687b49c3fd1d1b6628dc070bf3c056e
=================================== FAILURES ===================================
___________ test_every_job_of_a_set_gets_the_id_resolved_once[False] ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:373: in test_every_job_of_a_set_gets_the_id_resolved_once
    assert run.main(["schedule", "--set", "calibration", *named]) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:631: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --workflow-commit HEAD
___________ test_every_job_of_a_set_gets_the_id_resolved_once[True] ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:374: in test_every_job_of_a_set_gets_the_id_resolved_once
    assert len(made.commits) == 9 and set(made.commits) == {_head()}
E   AssertionError: assert (9 == 9 and {None} == {'c9c88e8b7e1...a314aa6fffe7'}
E    +  where 9 = len([None, None, None, None, None, None, ...])
E    +    where [None, None, None, None, None, None, ...] = <test_schedule.Made object at 0x71629906c710>.commits
E     
E     Extra items in the left set:
E     None
E     Extra items in the right set:
E     'c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7'
E     Use -v to get more diff)
_____________ test_a_set_of_a_frozen_suite_refuses_another_commit ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:381: in test_a_set_of_a_frozen_suite_refuses_another_commit
    assert run.main(["schedule", "--set", "calibration", "--workflow-commit", "HEAD"]) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:631: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --workflow-commit HEAD
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_every_job_of_a_set_gets_the_id_resolved_once[False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_every_job_of_a_set_gets_the_id_resolved_once[True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_of_a_frozen_suite_refuses_another_commit
3 failed, 35 passed in 12.01s
