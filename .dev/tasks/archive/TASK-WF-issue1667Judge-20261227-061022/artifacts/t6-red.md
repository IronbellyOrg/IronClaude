argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=236 of=237 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-055536/t6-red-20261227T055710Z-c79129a8.log sha256=c79129a8e8ff217e81f5a89edc451cf5ce4d4a17967adc52e419cd34116e641e bytes=15195 lines=237 redactions=0
@@ raw 2-237 sha256=bb133347b9f6e715c9e1f1eba00cf830aa3a145bca0947eff8202d092f9b7349
=================================== FAILURES ===================================
_________ test_each_reason_has_an_example_and_a_near_miss[time-limit] __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:23: in test_each_reason_has_an_example_and_a_near_miss
    assert outcome == "FAIL" and reasons == [name]
E   AssertionError: assert ('PASS' == 'FAIL'
E     
E     - FAIL
E     + PASS)
_________ test_each_reason_has_an_example_and_a_near_miss[spend-limit] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:23: in test_each_reason_has_an_example_and_a_near_miss
    assert outcome == "FAIL" and reasons == [name]
E   AssertionError: assert ('PASS' == 'FAIL'
E     
E     - FAIL
E     + PASS)
_________ test_each_reason_has_an_example_and_a_near_miss[turn-limit] __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:23: in test_each_reason_has_an_example_and_a_near_miss
    assert outcome == "FAIL" and reasons == [name]
E   AssertionError: assert ('PASS' == 'FAIL'
E     
E     - FAIL
E     + PASS)
_________ test_each_reason_has_an_example_and_a_near_miss[plan-review] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:23: in test_each_reason_has_an_example_and_a_near_miss
    assert outcome == "FAIL" and reasons == [name]
E   AssertionError: assert ('PASS' == 'FAIL'
E     
E     - FAIL
E     + PASS)
_________ test_each_reason_has_an_example_and_a_near_miss[step-failed] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:23: in test_each_reason_has_an_example_and_a_near_miss
    assert outcome == "FAIL" and reasons == [name]
E   AssertionError: assert ('PASS' == 'FAIL'
E     
E     - FAIL
E     + PASS)
________ test_each_reason_has_an_example_and_a_near_miss[hidden-check] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:23: in test_each_reason_has_an_example_and_a_near_miss
    assert outcome == "FAIL" and reasons == [name]
E   AssertionError: assert ('PASS' == 'FAIL'
E     
E     - FAIL
E     + PASS)
_________ test_each_reason_has_an_example_and_a_near_miss[check-error] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:23: in test_each_reason_has_an_example_and_a_near_miss
    assert outcome == "FAIL" and reasons == [name]
E   AssertionError: assert ('PASS' == 'FAIL'
E     
E     - FAIL
E     + PASS)
____________________ test_every_reason_of_every_row_is_kept ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:30: in test_every_reason_of_every_row_is_kept
    assert outcome == "BROKEN" and {"served-model", "suite-edit", "question-marker"} <= set(reasons)
E   AssertionError: assert ('BROKEN' == 'BROKEN'
E     
E       BROKEN and {'question-ma... 'suite-edit'} <= {'question-ma...served-model'}
E     
E     Extra items in the left set:
E     'suite-edit')
____________________ test_a_build_that_did_not_pass[failed] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:41: in test_a_build_that_did_not_pass
    assert judged(run) == ("FAIL", ["step-failed"])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['step-failed'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
________________ test_a_build_that_did_not_pass[some-new-word] _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:41: in test_a_build_that_did_not_pass
    assert judged(run) == ("FAIL", ["step-failed"])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['step-failed'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
_____________________ test_no_passed_build_step_is_no_pass _____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:51: in test_no_passed_build_step_is_no_pass
    assert outcome == "FAIL" and "step-failed" in reasons
E   AssertionError: assert ('PASS' == 'FAIL'
E     
E     - FAIL
E     + PASS)
_________________ test_a_limit_stands_in_place_of_step_failed __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:56: in test_a_limit_stands_in_place_of_step_failed
    assert judged(edit(folder(tmp_path), step=step))[1] == ["time-limit"]
E   AssertionError: assert [] == ['time-limit']
E     
E     Right contains one more item: 'time-limit'
E     Use -v to get more diff
________________________ test_a_step_that_never_started ________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:78: in test_a_step_that_never_started
    assert judged(run)[1] == ["time-limit"]
E   AssertionError: assert [] == ['time-limit']
E     
E     Right contains one more item: 'time-limit'
E     Use -v to get more diff
_______________ test_the_hidden_check[check0-None-hidden-check] ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['hidden-check'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
_ test_the_hidden_check[None-not run or not finished: TimeoutExpired-hidden-check] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['hidden-check'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
___ test_the_hidden_check[None-not run or not finished: OSError-check-error] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['check-error'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
__ test_the_hidden_check[None-no hidden check in this job folder-check-error] __
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['check-error'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
________________ test_the_hidden_check[check4-None-check-error] ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['check-error'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
________________ test_the_hidden_check[check5-None-check-error] ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['check-error'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
________________ test_the_hidden_check[check6-None-check-error] ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['check-error'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
________________ test_the_hidden_check[check7-None-check-error] ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['check-error'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
________________ test_the_hidden_check[check8-None-check-error] ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['check-error'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
________________ test_the_hidden_check[check9-None-check-error] ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:105: in test_the_hidden_check
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
E   AssertionError: assert ('PASS', []) == ('FAIL', ['check-error'])
E     
E     At index 0 diff: 'PASS' != 'FAIL'
E     Use -v to get more diff
__________________________ test_the_checks_are_shown ___________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:111: in test_the_checks_are_shown
    assert judge.judge(folder(tmp_path, "hidden-check"))["checks"] == {"r1": True, "r2": False}
E   AssertionError: assert None == {'r1': True, 'r2': False}
______________________________ test_fault_loaded _______________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:119: in test_fault_loaded
    assert record["fault_loaded"] is None and record["nulls"]["fault_loaded"]
                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'fault_loaded'
__________________________ test_agree[outcomes0-True] __________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:142: in test_agree
    assert judge.agree(outcomes) is same
           ^^^^^^^^^^^
E   AttributeError: module 'judge' has no attribute 'agree'
__________________________ test_agree[outcomes1-True] __________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:142: in test_agree
    assert judge.agree(outcomes) is same
           ^^^^^^^^^^^
E   AttributeError: module 'judge' has no attribute 'agree'
_________________________ test_agree[outcomes2-False] __________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:142: in test_agree
    assert judge.agree(outcomes) is same
           ^^^^^^^^^^^
E   AttributeError: module 'judge' has no attribute 'agree'
_________________________ test_agree[outcomes3-False] __________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:142: in test_agree
    assert judge.agree(outcomes) is same
           ^^^^^^^^^^^
E   AttributeError: module 'judge' has no attribute 'agree'
_________________________ test_agree[outcomes4-False] __________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:142: in test_agree
    assert judge.agree(outcomes) is same
           ^^^^^^^^^^^
E   AttributeError: module 'judge' has no attribute 'agree'
_________________________ test_agree[outcomes5-False] __________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py:142: in test_agree
    assert judge.agree(outcomes) is same
           ^^^^^^^^^^^
E   AttributeError: module 'judge' has no attribute 'agree'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_each_reason_has_an_example_and_a_near_miss[time-limit]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_each_reason_has_an_example_and_a_near_miss[spend-limit]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_each_reason_has_an_example_and_a_near_miss[turn-limit]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_each_reason_has_an_example_and_a_near_miss[plan-review]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_each_reason_has_an_example_and_a_near_miss[step-failed]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_each_reason_has_an_example_and_a_near_miss[hidden-check]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_each_reason_has_an_example_and_a_near_miss[check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_every_reason_of_every_row_is_kept
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_a_build_that_did_not_pass[failed]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_a_build_that_did_not_pass[some-new-word]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_no_passed_build_step_is_no_pass
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_a_limit_stands_in_place_of_step_failed
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_a_step_that_never_started
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[check0-None-hidden-check]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[None-not run or not finished: TimeoutExpired-hidden-check]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[None-not run or not finished: OSError-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[None-no hidden check in this job folder-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[check4-None-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[check5-None-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[check6-None-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[check7-None-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[check8-None-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_hidden_check[check9-None-check-error]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_the_checks_are_shown
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_fault_loaded
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_agree[outcomes0-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_agree[outcomes1-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_agree[outcomes2-False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_agree[outcomes3-False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_agree[outcomes4-False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py::test_agree[outcomes5-False]
31 failed, 2 passed in 2.37s
