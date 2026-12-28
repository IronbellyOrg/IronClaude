argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=88 of=90 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t6-red-20261227T115521Z-7786adbc.log sha256=7786adbc1468bac6937f4d767a0a2ddac1e19e05c167a7cf1752ce91387cb188 bytes=7021 lines=90 redactions=0
@@ raw 3-90 sha256=7299d2e1457fb81c10684b493d80d8213e0e1293856e105362f5a87f14e99bf0
=================================== FAILURES ===================================
__ test_the_trial_grades_both_results_of_14_cases_and_allows_two_misses[2-0] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:686: in test_the_trial_grades_both_results_of_14_cases_and_allows_two_misses
    assert run_trial(trial) == code
           ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:674: in run_trial
    return run.judge_trial(trial[0], artifacts=trial[1], **more)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_trial'
__ test_the_trial_grades_both_results_of_14_cases_and_allows_two_misses[3-1] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:686: in test_the_trial_grades_both_results_of_14_cases_and_allows_two_misses
    assert run_trial(trial) == code
           ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:674: in run_trial
    return run.judge_trial(trial[0], artifacts=trial[1], **more)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_trial'
________________ test_the_pilot_run_grades_the_two_pilot_cases _________________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:693: in test_the_pilot_run_grades_the_two_pilot_cases
    assert run_trial(trial, pilot=True) == 0 and {c for c, _ in trial[2]["calls"]} == {"P/T12", "P/T13"}
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:674: in run_trial
    return run.judge_trial(trial[0], artifacts=trial[1], **more)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_trial'
_______ test_without_the_coordinators_word_no_call_is_made[no word file] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:701: in test_without_the_coordinators_word_no_call_is_made
    assert run_trial(trial) == 2 and not trial[2]["calls"]
           ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:674: in run_trial
    return run.judge_trial(trial[0], artifacts=trial[1], **more)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_trial'
____ test_without_the_coordinators_word_no_call_is_made[an empty word file] ____
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:701: in test_without_the_coordinators_word_no_call_is_made
    assert run_trial(trial) == 2 and not trial[2]["calls"]
           ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:674: in run_trial
    return run.judge_trial(trial[0], artifacts=trial[1], **more)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_trial'
_ test_a_case_without_a_passing_environment_check_stops_the_trial_before_any_call[absent] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:709: in test_a_case_without_a_passing_environment_check_stops_the_trial_before_any_call
    assert run_trial(trial) == 2 and not trial[2]["calls"]
           ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:674: in run_trial
    return run.judge_trial(trial[0], artifacts=trial[1], **more)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_trial'
_ test_a_case_without_a_passing_environment_check_stops_the_trial_before_any_call[failed] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:709: in test_a_case_without_a_passing_environment_check_stops_the_trial_before_any_call
    assert run_trial(trial) == 2 and not trial[2]["calls"]
           ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:674: in run_trial
    return run.judge_trial(trial[0], artifacts=trial[1], **more)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_trial'
__________ test_a_saved_grade_is_not_asked_again_and_a_new_prompt_is ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:713: in test_a_saved_grade_is_not_asked_again_and_a_new_prompt_is
    assert run_trial(trial) == 0 and run_trial(trial) == 0 and len(trial[2]["calls"]) == 28
           ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:674: in run_trial
    return run.judge_trial(trial[0], artifacts=trial[1], **more)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_trial'
____ test_a_call_stopped_midway_still_counts_and_no_call_goes_past_the_cap _____
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:721: in test_a_call_stopped_midway_still_counts_and_no_call_goes_past_the_cap
    run_trial(trial)
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:674: in run_trial
    return run.judge_trial(trial[0], artifacts=trial[1], **more)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_trial'
______________ test_judge_trial_is_a_command_with_no_path_option _______________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:731: in test_judge_trial_is_a_command_with_no_path_option
    monkeypatch.setattr(run, "judge_trial", lambda **given: seen.append(given) or 0)
E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/run.py'> has no attribute 'judge_trial'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_trial_grades_both_results_of_14_cases_and_allows_two_misses[2-0]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_trial_grades_both_results_of_14_cases_and_allows_two_misses[3-1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_pilot_run_grades_the_two_pilot_cases
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_without_the_coordinators_word_no_call_is_made[no word file]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_without_the_coordinators_word_no_call_is_made[an empty word file]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_without_a_passing_environment_check_stops_the_trial_before_any_call[absent]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_without_a_passing_environment_check_stops_the_trial_before_any_call[failed]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_saved_grade_is_not_asked_again_and_a_new_prompt_is
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_call_stopped_midway_still_counts_and_no_call_goes_past_the_cap
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_judge_trial_is_a_command_with_no_path_option
10 failed, 73 passed, 1 skipped in 10.98s
