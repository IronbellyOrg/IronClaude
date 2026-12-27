argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=101 of=102 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-052647/t5-red-20261227T053807Z-7815f816.log sha256=7815f81699ccbca4ca89a1d1e868e712a2c97097ad031c362ee7cbadc50a3abe bytes=7341 lines=102 redactions=0
@@ raw 2-102 sha256=607f3b830040955ad97e7c9014dc7eadb774dd9245d49dddbc3673f2adbabbaa
=================================== FAILURES ===================================
________ test_each_reason_has_an_example_and_a_near_miss[served-model] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:16: in test_each_reason_has_an_example_and_a_near_miss
    assert record["outcome"] == "BROKEN" and name in record["reasons"]
E   AssertionError: assert ('PASS' == 'BROKEN'
E     
E     - BROKEN
E     + PASS)
________ test_each_reason_has_an_example_and_a_near_miss[runner-crash] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:16: in test_each_reason_has_an_example_and_a_near_miss
    assert record["outcome"] == "BROKEN" and name in record["reasons"]
E   AssertionError: assert ('PASS' == 'BROKEN'
E     
E     - BROKEN
E     + PASS)
___________ test_each_reason_has_an_example_and_a_near_miss[outage] ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:16: in test_each_reason_has_an_example_and_a_near_miss
    assert record["outcome"] == "BROKEN" and name in record["reasons"]
E   AssertionError: assert ('PASS' == 'BROKEN'
E     
E     - BROKEN
E     + PASS)
__________ test_each_reason_has_an_example_and_a_near_miss[no-result] __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:16: in test_each_reason_has_an_example_and_a_near_miss
    assert record["outcome"] == "BROKEN" and name in record["reasons"]
E   AssertionError: assert ('PASS' == 'BROKEN'
E     
E     - BROKEN
E     + PASS)
______________________________ test_served_models ______________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:23: in test_served_models
    assert record["served"] == ["claude-haiku-5-5", "claude-sonnet-5-6"]
E   AssertionError: assert None == ['claude-haiku-5-5', 'claude-sonnet-5-6']
_______________ test_reference_calibration_counts_in_arm_c2_only _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:36: in test_reference_calibration_counts_in_arm_c2_only
    assert record["served"] == ["reference-calibration"] and record["reasons"] == []
E   AssertionError: assert (None == ['reference-calibration'])
______________________ test_no_run_json_takes_the_run_id _______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:43: in test_no_run_json_takes_the_run_id
    record = judge.judge(run)
             ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/judge.py:408: in judge
    views = _steps(run_dir, run)
            ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/judge.py:68: in _steps
    streams = {s["name"]: _records(run_dir / "streams" / f"{s['name']}.jsonl") for s in run["steps"]}
                                                                                        ^^^^^^^^^^^^
E   TypeError: 'NoneType' object is not subscriptable
_____________________ test_missing_links_is_a_runner_crash _____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:52: in test_missing_links_is_a_runner_crash
    assert judge.judge(folder(tmp_path, "runner-crash"))["reasons"] == ["runner-crash"]
E   AssertionError: assert [] == ['runner-crash']
E     
E     Right contains one more item: 'runner-crash'
E     Use -v to get more diff
____ test_a_step_the_runner_could_not_finish[session failed: OSError-True] _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:59: in test_a_step_the_runner_could_not_finish
    assert ("runner-crash" in record["reasons"]) is crash
E   AssertionError: assert ('runner-crash' in []) is True
______________________________ test_review_failed ______________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:64: in test_review_failed
    assert judge.judge(run)["review_failed"] is False
E   assert None is False
_____________________ test_invalid_grader_replies[rows0-2] _____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:83: in test_invalid_grader_replies
    assert judge.judge(run)["invalid_grader_replies"] == count
E   assert None == 2
_____________________ test_invalid_grader_replies[rows1-1] _____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:83: in test_invalid_grader_replies
    assert judge.judge(run)["invalid_grader_replies"] == count
E   assert None == 1
_____________________ test_invalid_grader_replies[rows2-0] _____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:83: in test_invalid_grader_replies
    assert judge.judge(run)["invalid_grader_replies"] == count
E   assert None == 0
_____________________ test_invalid_grader_replies[rows3-0] _____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:83: in test_invalid_grader_replies
    assert judge.judge(run)["invalid_grader_replies"] == count
E   assert None == 0
_________________ test_a_missing_review_report_gives_no_count __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py:95: in test_a_missing_review_report_gives_no_count
    assert judged["invalid_grader_replies"] is None and judged["nulls"]["invalid_grader_replies"]
                                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'invalid_grader_replies'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_each_reason_has_an_example_and_a_near_miss[served-model]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_each_reason_has_an_example_and_a_near_miss[runner-crash]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_each_reason_has_an_example_and_a_near_miss[outage]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_each_reason_has_an_example_and_a_near_miss[no-result]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_served_models
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_reference_calibration_counts_in_arm_c2_only
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_no_run_json_takes_the_run_id
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_missing_links_is_a_runner_crash
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_a_step_the_runner_could_not_finish[session failed: OSError-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_review_failed
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_invalid_grader_replies[rows0-2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_invalid_grader_replies[rows1-1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_invalid_grader_replies[rows2-0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_invalid_grader_replies[rows3-0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_a_missing_review_report_gives_no_count
15 failed, 1 passed in 7.61s
