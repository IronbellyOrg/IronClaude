argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=113 of=115 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/t7-test-1-20261226T154918Z-702e0a33.log sha256=702e0a33d4942ea73f0391d944aa081648ed6a27dc114943dff7dca71c390467 bytes=9210 lines=115 redactions=0
@@ raw 3-115 sha256=9965976fd889f5b2c9ee8f4c770011102329285b6f002f5df6ccffcd06c3ce15
=================================== FAILURES ===================================
____________ test_blocked_then_complete_ends_at_the_complete_reply _____________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:23: in test_blocked_then_complete_ends_at_the_complete_reply
    result = spans([line("1", "start", "a"), line("1", "blocked", "b"), line("1", "complete", "c")], a=0, b=10, c=20)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
___________ test_two_blocked_lines_and_no_complete_end_at_the_second ___________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:29: in test_two_blocked_lines_and_no_complete_end_at_the_second
    result = spans([line("1", "start", "a"), line("1", "blocked", "b"), line("1", "blocked", "c")], a=0, b=10, c=20)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
__________ test_blocked_three_retry_lines_then_complete_is_two_rounds __________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:39: in test_blocked_three_retry_lines_then_complete_is_two_rounds
    assert spans(matched, a=0, b=10, c=11, d=12, e=13, f=20)["tasks"][0]["round_ends"] == [b.ts(10), b.ts(20)]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
____________ test_complete_after_final_moves_the_window_not_the_end ____________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:46: in test_complete_after_final_moves_the_window_not_the_end
    result = spans(matched, a=0, b=10, c=20, d=30)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
_______________ test_one_call_that_ends_task_1_and_starts_task_2 _______________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:54: in test_one_call_that_ends_task_1_and_starts_task_2
    one, two = spans(matched, a=0, b=10, c=20)["tasks"]
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
__ test_reply_whose_last_line_comes_after_the_end_call_is_in_the_ending_task ___
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:62: in test_reply_whose_last_line_comes_after_the_end_call_is_in_the_ending_task
    task = spans(matched, a=0, b=62)["tasks"][0]
           ^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
_____________ test_start_line_and_no_verdict_line_raises_open_task _____________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:68: in test_start_line_and_no_verdict_line_raises_open_task
    with pytest.raises(record.OpenTask) as error:
                       ^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'OpenTask'
________ test_start_inside_another_tasks_span_raises_overlapping_tasks _________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:75: in test_start_inside_another_tasks_span_raises_overlapping_tasks
    with pytest.raises(record.OverlappingTasks) as error:
                       ^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'OverlappingTasks'
_____________ test_start_at_the_end_of_another_task_is_no_overlap ______________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:82: in test_start_at_the_end_of_another_task_is_no_overlap
    assert [task["task_id"] for task in spans(matched, a=0, b=10, c=20)["tasks"]] == ["1", "2"]
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
___________ test_blocked_ruling_complete_is_one_task_with_two_rounds ___________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:87: in test_blocked_ruling_complete_is_one_task_with_two_rounds
    task = spans(matched, a=0, b=10, c=15, d=20)["tasks"][0]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
___________ test_start_and_end_written_by_one_reply_is_an_empty_span ___________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:93: in test_start_and_end_written_by_one_reply_is_an_empty_span
    task = spans([line("1", "start", "a"), line("1", "complete", "a")], a=5)["tasks"][0]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
________________________ test_tasks_come_in_start_order ________________________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:101: in test_tasks_come_in_start_order
    assert [task["task_id"] for task in spans(matched, a=0, b=10, c=20, d=30)["tasks"]] == ["1", "2"]
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
_________ test_paired_call_whose_reply_is_not_among_the_replies_raises _________
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:106: in test_paired_call_whose_reply_is_not_among_the_replies_raises
    spans([line("1", "start", "a"), line("1", "complete", "gone")], a=0)
.dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:19: in spans
    return record.task_spans(matched, replies(**last_seconds))
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.record' has no attribute 'task_spans'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_blocked_then_complete_ends_at_the_complete_reply
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_two_blocked_lines_and_no_complete_end_at_the_second
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_blocked_three_retry_lines_then_complete_is_two_rounds
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_complete_after_final_moves_the_window_not_the_end
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_one_call_that_ends_task_1_and_starts_task_2
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_reply_whose_last_line_comes_after_the_end_call_is_in_the_ending_task
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_start_line_and_no_verdict_line_raises_open_task
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_start_inside_another_tasks_span_raises_overlapping_tasks
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_start_at_the_end_of_another_task_is_no_overlap
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_blocked_ruling_complete_is_one_task_with_two_rounds
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_start_and_end_written_by_one_reply_is_an_empty_span
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_tasks_come_in_start_order
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py::test_paired_call_whose_reply_is_not_among_the_replies_raises
13 failed, 116 passed in 0.39s
