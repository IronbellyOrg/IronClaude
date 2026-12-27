argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=125 of=126 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Request-20261227-195541/t3-red-20261227T201414Z-2baf0116.log sha256=2baf0116ecf44c91d64e88f75da95cec7d5d8b65cc1a42c32fac4eb36b792730 bytes=9446 lines=126 redactions=0
@@ raw 2-126 sha256=802d42a5efd59f7bd465d1dd89ee80ac707365b14e3444452968fcbacc2a7939
=================================== FAILURES ===================================
________ test_a_whole_study_runs_from_its_freeze_to_a_result[True-PASS] ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:286: in test_a_whole_study_runs_from_its_freeze_to_a_result
    assert command(study, brain) == 0
           ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
_______ test_a_whole_study_runs_from_its_freeze_to_a_result[False-FAIL] ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:286: in test_a_whole_study_runs_from_its_freeze_to_a_result
    assert command(study, brain) == 0
           ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
_____________ test_the_numbers_are_printed_before_the_first_launch _____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:302: in test_the_numbers_are_printed_before_the_first_launch
    command(study, brain)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
_____________ test_a_run_stopped_by_hand_goes_on_where_it_stopped ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:308: in test_a_run_stopped_by_hand_goes_on_where_it_stopped
    assert command(study, whole) == 0
           ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
__ test_a_program_that_does_not_start_stops_the_run_and_a_later_run_finishes ___
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:333: in test_a_program_that_does_not_start_stops_the_run_and_a_later_run_finishes
    assert command(study, brain) == 1
           ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
_________ test_a_frozen_file_changed_between_two_calls_ends_the_study __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:364: in test_a_frozen_file_changed_between_two_calls_ends_the_study
    assert command(study, brain) == 1
           ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
____________ test_a_frozen_file_changed_after_a_stop_ends_the_study ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:375: in test_a_frozen_file_changed_after_a_stop_ends_the_study
    command(study, brain)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
___________ test_a_start_refused_for_another_reason_records_nothing ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:391: in test_a_start_refused_for_another_reason_records_nothing
    command(study, brain)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
________ test_a_study_without_a_marker_is_refused_with_nothing_written _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:403: in test_a_study_without_a_marker_is_refused_with_nothing_written
    assert (command(study, brain), brain.sent) == (1, [])
            ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
__ test_a_finished_study_without_its_saved_calls_is_not_run_again[rows.jsonl] __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:409: in test_a_finished_study_without_its_saved_calls_is_not_run_again
    assert command(study, Brain()) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
_ test_a_finished_study_without_its_saved_calls_is_not_run_again[checks.jsonl] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:409: in test_a_finished_study_without_its_saved_calls_is_not_run_again
    assert command(study, Brain()) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
______ test_a_reply_identifier_of_an_earlier_case_fails_the_later_repeat _______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:423: in test_a_reply_identifier_of_an_earlier_case_fails_the_later_repeat
    command(study, brain)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
_____________________ test_a_wrong_command_line_is_exit_2 ______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:432: in test_a_wrong_command_line_is_exit_2
    assert command(study, Brain(), "--unknown") == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
_________________________ test_another_error_is_exit_2 _________________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:439: in test_another_error_is_exit_2
    assert command(study, brain) == 2
           ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:244: in command
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))
           ^^^^^^^^
E   AttributeError: module 'ftd.run' has no attribute 'main'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_whole_study_runs_from_its_freeze_to_a_result[True-PASS]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_whole_study_runs_from_its_freeze_to_a_result[False-FAIL]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_the_numbers_are_printed_before_the_first_launch
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_run_stopped_by_hand_goes_on_where_it_stopped
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_program_that_does_not_start_stops_the_run_and_a_later_run_finishes
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_frozen_file_changed_between_two_calls_ends_the_study
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_frozen_file_changed_after_a_stop_ends_the_study
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_start_refused_for_another_reason_records_nothing
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_study_without_a_marker_is_refused_with_nothing_written
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_finished_study_without_its_saved_calls_is_not_run_again[rows.jsonl]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_finished_study_without_its_saved_calls_is_not_run_again[checks.jsonl]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_reply_identifier_of_an_earlier_case_fails_the_later_repeat
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_wrong_command_line_is_exit_2
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_another_error_is_exit_2
14 failed, 15 passed in 2.11s
