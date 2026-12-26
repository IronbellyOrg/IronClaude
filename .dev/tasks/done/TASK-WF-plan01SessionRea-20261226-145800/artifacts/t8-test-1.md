argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=93 of=95 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/t8-test-1-20261226T155228Z-c760fe02.log sha256=c760fe022659945c1f96c88ab9750bcba3a4e6f84d93aa76b3e1228f4d99cf61 bytes=7333 lines=95 redactions=0
@@ raw 3-95 sha256=abc0f25b52b10d241cee9aa60a8e89e10f65363a5fe124fe7ad44e3674d26d9e
=================================== FAILURES ===================================
___________ test_every_row_of_the_big_package_equals_the_hand_count ____________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:65: in test_every_row_of_the_big_package_equals_the_hand_count
    rows = record.rows(*big_package(tmp_path))
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
___ test_task_rows_plus_outside_are_the_package_and_other_completes_the_sum ____
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:97: in test_task_rows_plus_outside_are_the_package_and_other_completes_the_sum
    rows = record.rows(*big_package(tmp_path))
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
_________ test_reviews_get_their_task_and_the_early_review_gets_no_row _________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:109: in test_reviews_get_their_task_and_the_early_review_gets_no_row
    reviews = of_kind(record.rows(*big_package(tmp_path)), "review")
                      ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
______________ test_reply_before_the_first_start_line_is_in_other ______________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:115: in test_reply_before_the_first_start_line_is_in_other
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
_________ test_two_helpers_in_the_same_minute_give_one_minute_of_work __________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:128: in test_two_helpers_in_the_same_minute_give_one_minute_of_work
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
__________ test_two_events_301_seconds_apart_give_300_working_seconds __________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:140: in test_two_events_301_seconds_apart_give_300_working_seconds
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
_____________ test_task_with_only_its_completion_reply_has_wall_60 _____________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:151: in test_task_with_only_its_completion_reply_has_wall_60
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
_____ test_start_and_complete_written_by_one_reply_give_an_empty_task_row ______
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:160: in test_start_and_complete_written_by_one_reply_give_an_empty_task_row
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
_________ test_helper_that_writes_the_record_is_placed_reply_by_reply __________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:168: in test_helper_that_writes_the_record_is_placed_reply_by_reply
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
______________ test_helper_started_between_tasks_lands_in_outside ______________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:181: in test_helper_started_between_tasks_lands_in_outside
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
____________ test_nested_helper_follows_the_helper_that_started_it _____________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:193: in test_nested_helper_follows_the_helper_that_started_it
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
__________ test_start_call_with_no_helper_file_raises_missing_helper ___________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:211: in test_start_call_with_no_helper_file_raises_missing_helper
    record.rows(*package)
    ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
_____________ test_totals_check_says_none_when_neither_sum_matches _____________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:215: in test_totals_check_says_none_when_neither_sum_matches
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
_________________ test_totals_check_matches_main_plus_helpers __________________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:224: in test_totals_check_matches_main_plus_helpers
    rows = record.rows(*p.build(tmp_path, [
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
___________ test_written_rows_parse_line_by_line_and_hold_no_marker ____________
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:234: in test_written_rows_parse_line_by_line_and_hold_no_marker
    rows = record.rows(*big_package(tmp_path))
           ^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'rows'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_every_row_of_the_big_package_equals_the_hand_count
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_task_rows_plus_outside_are_the_package_and_other_completes_the_sum
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_reviews_get_their_task_and_the_early_review_gets_no_row
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_reply_before_the_first_start_line_is_in_other
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_two_helpers_in_the_same_minute_give_one_minute_of_work
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_two_events_301_seconds_apart_give_300_working_seconds
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_task_with_only_its_completion_reply_has_wall_60
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_start_and_complete_written_by_one_reply_give_an_empty_task_row
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_helper_that_writes_the_record_is_placed_reply_by_reply
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_helper_started_between_tasks_lands_in_outside
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_nested_helper_follows_the_helper_that_started_it
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_start_call_with_no_helper_file_raises_missing_helper
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_totals_check_says_none_when_neither_sum_matches
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_totals_check_matches_main_plus_helpers
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_written_rows_parse_line_by_line_and_hold_no_marker
15 failed, 129 passed in 0.49s
