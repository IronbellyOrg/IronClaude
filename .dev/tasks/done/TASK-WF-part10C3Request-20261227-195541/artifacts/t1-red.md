argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=69 of=87 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Request-20261227-195541/t1-red-20261227T195853Z-6ffce1c0.log sha256=6ffce1c022252cf866684a5729a3f85244c2085551c793c2d2ad63fcbc39a179 bytes=6469 lines=87 redactions=0
@@ raw 19-87 sha256=3b24b073984fd702798d5fb1f9be11452f7101c232d471e891eda2e6d7826c47
=================================== FAILURES ===================================
______ test_a_row_after_a_repaired_start_counts_nothing_of_the_failed_one ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py:315: in test_a_row_after_a_repaired_start_counts_nothing_of_the_failed_one
    assert (row["status"]["state"], row["invalid_attempt_tokens"], len(row["calls"])) == ("valid", 0, 1)
E   AssertionError: assert ('failed', None, 0) == ('valid', 0, 1)
E     
E     At index 0 diff: 'failed' != 'valid'
E     Use -v to get more diff
___ test_a_program_that_did_not_start_is_launched_again_as_the_same_attempt ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:154: in test_a_program_that_did_not_start_is_launched_again_as_the_same_attempt
    assert (found.valid, fake.launches, [entry["attempt"] for entry in found.calls]) == (True, 1, [1])
E   assert (False, 0, [1]) == (True, 1, [1])
E     
E     At index 0 diff: False != True
E     Use -v to get more diff
__________________ test_a_repaired_step_keeps_all_its_retries __________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:161: in test_a_repaired_step_keeps_all_its_retries
    assert (run(tmp_path, fake).valid, fake.launches) == (True, 3)
E   assert (False, 0) == (True, 3)
E     
E     At index 0 diff: False != True
E     Use -v to get more diff
________________ test_each_run_without_a_program_launches_once _________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:169: in test_each_run_without_a_program_launches_once
    assert attempts(tmp_path) == [f"not-started-{k}" for k in range(1, number + 1)]
E   AssertionError: assert ['attempt-1'] == ['not-started-1']
E     
E     At index 0 diff: 'attempt-1' != 'not-started-1'
E     Use -v to get more diff
____________ test_a_stop_with_nothing_written_is_not_launched_again ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:176: in test_a_stop_with_nothing_written_is_not_launched_again
    assert (run(tmp_path, fake).reason, fake.launches) == ("reply_not_recorded", 0)
E   AssertionError: assert ('program_not_started', 0) == ('reply_not_recorded', 0)
E     
E     At index 0 diff: 'program_not_started' != 'reply_not_recorded'
E     Use -v to get more diff
__ test_a_launch_error_after_something_was_written_keeps_the_attempt[wrote1] ___
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:183: in test_a_launch_error_after_something_was_written_keeps_the_attempt
    assert (run(tmp_path, fake).reason, fake.launches, attempts(tmp_path)) == ("reply_not_recorded", 0, ["attempt-1"])
E   AssertionError: assert ('program_not...['attempt-1']) == ('reply_not_r...['attempt-1'])
E     
E     At index 0 diff: 'program_not_started' != 'reply_not_recorded'
E     Use -v to get more diff
__________ test_a_prompt_with_carriage_returns_runs_and_is_read_again __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:189: in test_a_prompt_with_carriage_returns_runs_and_is_read_again
    assert first.valid and run(tmp_path, fake, prompt="one\r\ntwo\rthree") == first and fake.launches == 0
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:76: in run
    return calls.run_call(
.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py:219: in run_call
    outcome = supervisor.run_unit(unit)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
src/superclaude/cli/review/decide/eval/runner_supervisor.py:451: in run_unit
    return self._run_unit(unit)
           ^^^^^^^^^^^^^^^^^^^^
src/superclaude/cli/review/decide/eval/runner_supervisor.py:459: in _run_unit
    self._check_inputs(unit)
src/superclaude/cli/review/decide/eval/runner_supervisor.py:540: in _check_inputs
    raise InputChanged(
E   superclaude.cli.review.decide.eval.runner_env.InputChanged: eval/prompt.txt of A-c1-r1-review-1 differs from its first attempt
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py::test_a_row_after_a_repaired_start_counts_nothing_of_the_failed_one
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_program_that_did_not_start_is_launched_again_as_the_same_attempt
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_repaired_step_keeps_all_its_retries
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_each_run_without_a_program_launches_once
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_stop_with_nothing_written_is_not_launched_again
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_launch_error_after_something_was_written_keeps_the_attempt[wrote1]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_prompt_with_carriage_returns_runs_and_is_read_again
7 failed, 1277 passed in 37.72s
