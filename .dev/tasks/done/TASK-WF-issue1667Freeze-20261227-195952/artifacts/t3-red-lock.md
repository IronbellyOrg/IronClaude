argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/_red-copy/tests/test_limits.py -k waits_for_the_check -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=10 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t3-red-lock-20261227T234857Z-8c4e819e.log sha256=8c4e819e0a68f5d05448ba5c29169c5682e817760c3a13f79186821f589bbec4 bytes=779 lines=10 redactions=0
@@ raw 2-10 sha256=4d5bc946189209be8520dfedf5b4eef72f7b6d6e72ef62e4b04ccbd70143ad8a
=================================== FAILURES ===================================
_______ test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it ________
.dev/eval-workspaces/_red-copy/tests/test_limits.py:527: in test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it
    assert not seen and waiting.is_alive()  # it waits for the check that is being made
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AssertionError: assert (not ['passed'])
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/_red-copy/tests/test_limits.py::test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it
1 failed, 37 deselected in 0.87s
