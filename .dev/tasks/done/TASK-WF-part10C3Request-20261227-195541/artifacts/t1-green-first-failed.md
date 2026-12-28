argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=29 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Request-20261227-195541/t1-green-20261227T195946Z-214b837d.log sha256=214b837d341add1126840842c3bfc609e2d20744fb5ed1099ebd51dc2b035af6 bytes=2305 lines=29 redactions=0
@@ raw 19-29 sha256=b148d8e1d7fae40123c5502792df66e9b255b9fac8a2a95a2bacd9a4964b1472
=================================== FAILURES ===================================
__ test_a_launch_error_after_something_was_written_keeps_the_attempt[wrote1] ___
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:183: in test_a_launch_error_after_something_was_written_keeps_the_attempt
    assert (run(tmp_path, fake).reason, fake.launches, attempts(tmp_path)) == ("reply_not_recorded", 0, ["attempt-1"])
E   AssertionError: assert (None, 1, ['a...t-started-1']) == ('reply_not_r...['attempt-1'])
E     
E     At index 0 diff: None != 'reply_not_recorded'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_launch_error_after_something_was_written_keeps_the_attempt[wrote1]
1 failed, 1283 passed in 42.35s
