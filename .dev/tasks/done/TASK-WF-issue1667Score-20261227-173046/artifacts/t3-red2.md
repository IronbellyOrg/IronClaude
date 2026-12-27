argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=67 of=68 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t3-red2-20261227T175920Z-1cc5be3e.log sha256=1cc5be3ef6931302f0808aeb361b1386b5b9cc653f5c0ab0551d72e16656f708 bytes=4808 lines=68 redactions=0
@@ raw 2-68 sha256=69abd7a73702ee7a441991c70d59ebe92364bf36490ebd1665b8fd6de80dcad8
=================================== FAILURES ===================================
_ test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock0] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:260: in test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again
    assert made.judged == ["J1-C1-1-old"] and not made.launched
E   AssertionError: assert (['J1-C1-1-001'] == ['J1-C1-1-old']
E     
E     At index 0 diff: 'J1-C1-1-001' != 'J1-C1-1-old'
E     Use -v to get more diff)
___________________ test_a_half_written_lock_counts_as_held ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:268: in test_a_half_written_lock_counts_as_held
    made.run("proof", live=False)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:77: in run
    return schedule.run(
.dev/eval-workspaces/exp-autonomy-suite/schedule.py:115: in run
    for folder in unjudged(runs, cell, live):
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/schedule.py:59: in unjudged
    held = json.loads(lock.read_text())
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/json/__init__.py:346: in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/json/decoder.py:338: in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/json/decoder.py:354: in raw_decode
    obj, end = self.scan_once(s, idx)
               ^^^^^^^^^^^^^^^^^^^^^^
E   json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
___________ test_three_broken_in_a_row_stop_also_when_they_reach_six ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:274: in test_three_broken_in_a_row_stop_also_when_they_reach_six
    assert made.run("calibration", live=False, parallel=1) == 3
E   AssertionError: assert 0 == 3
E    +  where 0 = run('calibration', live=False, parallel=1)
E    +    where run = <test_schedule.Made object at 0x7150cee1c770>.run
_________ test_a_crashed_job_that_left_a_folder_is_judged_and_retried __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:283: in test_a_crashed_job_that_left_a_folder_is_judged_and_retried
    assert made.run("proof", live=False) == 0
E   AssertionError: assert 2 == 0
E    +  where 2 = run('proof', live=False)
E    +    where run = <test_schedule.Made object at 0x7150cee1f1a0>.run
----------------------------- Captured stderr call -----------------------------
schedule: the job of ('C1', 'J1', None, 1) ended with 1 and no run
_________ test_changed_files_stop_a_scored_set_before_a_run_is_judged __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:298: in test_changed_files_stop_a_scored_set_before_a_run_is_judged
    assert not made.judged and not made.launched
E   AssertionError: assert (not ['J1-C1-1-old'])
E    +  where ['J1-C1-1-old'] = <test_schedule.Made object at 0x7150cee1c950>.judged
_____________ test_a_second_signal_does_not_cut_the_clean_up_short _____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:306: in test_a_second_signal_does_not_cut_the_clean_up_short
    assert {signal.getsignal(number) for number in before} == {signal.SIG_IGN}
E   assert {<built-in fu...7150ced87ec0>} == {<Handlers.SIG_IGN: 1>}
E     
E     Extra items in the left set:
E     <built-in function default_int_handler>
E     <function _stop at 0x7150ced87ec0>
E     Extra items in the right set:
E     <Handlers.SIG_IGN: 1>
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_half_written_lock_counts_as_held
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_three_broken_in_a_row_stop_also_when_they_reach_six
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_crashed_job_that_left_a_folder_is_judged_and_retried
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_changed_files_stop_a_scored_set_before_a_run_is_judged
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_second_signal_does_not_cut_the_clean_up_short
6 failed, 26 passed in 14.98s
