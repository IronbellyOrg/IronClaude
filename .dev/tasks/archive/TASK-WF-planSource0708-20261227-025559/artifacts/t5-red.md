argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/test_steps.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=181 of=182 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-025559/t5-red-20261227T063117Z-14d6b2a0.log sha256=14d6b2a066d9c3ec421c53eb7215f37f11ce9600265431499ca5b495eb7545a2 bytes=13646 lines=182 redactions=0
@@ raw 2-182 sha256=0828315f4b4f870479dcf2e193142d47bbf32d5cef606e4eec1bd2e512cfbedf
==================================== ERRORS ====================================
______ ERROR at setup of test_the_answering_steps_run_one_after_the_other ______
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_____ ERROR at setup of test_a_second_call_is_skipped_and_changes_no_file ______
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
____ ERROR at setup of test_a_call_that_returned_nothing_or_left_no_record _____
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_a_record_path_that_does_not_exist_stops_and_writes_nothing _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_________ ERROR at setup of test_a_relative_packet_path_finds_no_leak __________
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_an_interrupted_step_leaves_no_part_file_and_no_output[answer_packets-answer-pA.md] _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_an_interrupted_step_leaves_no_part_file_and_no_output[collect-usage-1.json] _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_an_interrupted_step_leaves_no_part_file_and_no_output[collect-answer-answer-pA.json] _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_an_interrupted_step_leaves_no_part_file_and_no_output[check_answers-answers-1.json] _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_a_failed_call_gives_unanswered_rows_and_is_not_sent_again[no reply] _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_a_failed_call_gives_unanswered_rows_and_is_not_sent_again[rejected reply] _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_____ ERROR at setup of test_a_missing_or_double_usage_row_stops_the_check _____
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_a_changed_reply_file_or_a_lost_record_path_stops_the_check _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
___ ERROR at setup of test_after_a_void_the_packets_hold_the_changed_prompt ____
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
__ ERROR at setup of test_the_readers_the_check_and_the_score_run_end_to_end ___
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_a_failed_reader_call_keeps_its_usage_row_and_no_rating_row[no reply] _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_a_failed_reader_call_keeps_its_usage_row_and_no_rating_row[rejected reply] _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
_ ERROR at setup of test_reader_and_check_packet_steps_are_skipped_the_second_time _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:77: in holds
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")
                        ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
=================================== FAILURES ===================================
_____ test_two_runs_give_one_verdict_and_a_late_scan_hit_replaces_nothing ______
.dev/eval-workspaces/exp-finding-followups/test_steps.py:417: in test_two_runs_give_one_verdict_and_a_late_scan_hit_replaces_nothing
    steps.score()
    ^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'score'
_________ test_the_result_lists_the_voided_runs[True-- void-1: scored] _________
.dev/eval-workspaces/exp-finding-followups/test_steps.py:437: in test_the_result_lists_the_voided_runs
    steps.score()
    ^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'score'
_______ test_the_result_lists_the_voided_runs[False-- voided runs: none] _______
.dev/eval-workspaces/exp-finding-followups/test_steps.py:437: in test_the_result_lists_the_voided_runs
    steps.score()
    ^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'score'
_ test_the_public_json_of_a_full_size_run_is_one_small_line_that_passes_the_scan _
.dev/eval-workspaces/exp-finding-followups/test_steps.py:452: in test_the_public_json_of_a_full_size_run_is_one_small_line_that_passes_the_scan
    steps.score()
    ^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'score'
__ test_score_with_stage_1_rows_only_or_without_ratings_fails_without_raising __
.dev/eval-workspaces/exp-finding-followups/test_steps.py:463: in test_score_with_stage_1_rows_only_or_without_ratings_fails_without_raising
    steps.score()
    ^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'score'
__________ test_an_incomplete_stage_1_leaves_the_stage_2_packages_out __________
.dev/eval-workspaces/exp-finding-followups/test_steps.py:471: in test_an_incomplete_stage_1_leaves_the_stage_2_packages_out
    steps.score()
    ^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'score'
______________ test_decide_says_whether_stage_2_may_start[none-0] ______________
.dev/eval-workspaces/exp-finding-followups/test_steps.py:486: in test_decide_says_whether_stage_2_may_start
    steps.decide()
    ^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'decide'
______ test_decide_says_whether_stage_2_may_start[incomplete-unanswered] _______
.dev/eval-workspaces/exp-finding-followups/test_steps.py:490: in test_decide_says_whether_stage_2_may_start
    steps.decide()
    ^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'decide'
__________ test_decide_says_whether_stage_2_may_start[stop-stop rule] __________
.dev/eval-workspaces/exp-finding-followups/test_steps.py:490: in test_decide_says_whether_stage_2_may_start
    steps.decide()
    ^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'decide'
____________________ test_a_refused_freeze_changes_nothing _____________________
.dev/eval-workspaces/exp-finding-followups/test_steps.py:516: in test_a_refused_freeze_changes_nothing
    steps.freeze()
E   TypeError: 'module' object is not callable
----------------------------- Captured stdout call -----------------------------
4 files in /tmp/pytest-of-coder/pytest-3784/test_a_refused_freeze_changes_0/export
___________________ test_freeze_verify_void_and_freeze_again ___________________
.dev/eval-workspaces/exp-finding-followups/test_steps.py:524: in test_freeze_verify_void_and_freeze_again
    ready(world, tmp_path, monkeypatch)
.dev/eval-workspaces/exp-finding-followups/test_steps.py:508: in ready
    for name in steps.freezer.HELPERS.values():
                ^^^^^^^^^^^^^
E   AttributeError: module 'steps' has no attribute 'freezer'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_two_runs_give_one_verdict_and_a_late_scan_hit_replaces_nothing
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_the_result_lists_the_voided_runs[True-- void-1: scored]
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_the_result_lists_the_voided_runs[False-- voided runs: none]
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_the_public_json_of_a_full_size_run_is_one_small_line_that_passes_the_scan
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_score_with_stage_1_rows_only_or_without_ratings_fails_without_raising
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_an_incomplete_stage_1_leaves_the_stage_2_packages_out
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_decide_says_whether_stage_2_may_start[none-0]
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_decide_says_whether_stage_2_may_start[incomplete-unanswered]
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_decide_says_whether_stage_2_may_start[stop-stop rule]
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_refused_freeze_changes_nothing
FAILED .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_freeze_verify_void_and_freeze_again
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_the_answering_steps_run_one_after_the_other
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_second_call_is_skipped_and_changes_no_file
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_call_that_returned_nothing_or_left_no_record
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_record_path_that_does_not_exist_stops_and_writes_nothing
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_relative_packet_path_finds_no_leak
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_an_interrupted_step_leaves_no_part_file_and_no_output[answer_packets-answer-pA.md]
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_an_interrupted_step_leaves_no_part_file_and_no_output[collect-usage-1.json]
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_an_interrupted_step_leaves_no_part_file_and_no_output[collect-answer-answer-pA.json]
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_an_interrupted_step_leaves_no_part_file_and_no_output[check_answers-answers-1.json]
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_failed_call_gives_unanswered_rows_and_is_not_sent_again[no reply]
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_failed_call_gives_unanswered_rows_and_is_not_sent_again[rejected reply]
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_missing_or_double_usage_row_stops_the_check
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_changed_reply_file_or_a_lost_record_path_stops_the_check
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_after_a_void_the_packets_hold_the_changed_prompt
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_the_readers_the_check_and_the_score_run_end_to_end
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_failed_reader_call_keeps_its_usage_row_and_no_rating_row[no reply]
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_a_failed_reader_call_keeps_its_usage_row_and_no_rating_row[rejected reply]
ERROR .dev/eval-workspaces/exp-finding-followups/test_steps.py::test_reader_and_check_packet_steps_are_skipped_the_second_time
11 failed, 7 passed, 18 errors in 8.51s
