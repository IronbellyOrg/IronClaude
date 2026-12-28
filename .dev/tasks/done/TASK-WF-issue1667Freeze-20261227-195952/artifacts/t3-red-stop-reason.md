argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/_red-copy/tests/test_schedule.py -k does_not_hide_the_cap_exit -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=13 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t3-red-stop-reason-20261227T234855Z-780f8b36.log sha256=780f8b365e030fb512cfd7935ba8135fd48a49abeeff1fe93ddac004c38edf6b bytes=952 lines=13 redactions=0
@@ raw 2-13 sha256=db2be4a4b840ae8c70c9e2597517081d54f453288607e2395270ec632536d866
=================================== FAILURES ===================================
___________ test_a_later_job_with_no_run_does_not_hide_the_cap_exit ____________
.dev/eval-workspaces/_red-copy/tests/test_schedule.py:419: in test_a_later_job_with_no_run_does_not_hide_the_cap_exit
    assert made.run("calibration") == 4 and len(made.launched) == 2
E   AssertionError: assert (2 == 4)
E    +  where 2 = run('calibration')
E    +    where run = <test_schedule.Made object at 0x73981328c890>.run
----------------------------- Captured stderr call -----------------------------
schedule: the job of ('B', 'J2', 'F2', 1) ended with 2 and no run
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/_red-copy/tests/test_schedule.py::test_a_later_job_with_no_run_does_not_hide_the_cap_exit
1 failed, 47 deselected in 1.05s
