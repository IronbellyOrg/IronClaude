argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=54 of=57 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/t9-test-1-20261226T155651Z-181809b9.log sha256=181809b9c2932912b2708bca117b79a3f8907c4fae9ba97ecc1cf0d133561c0a bytes=4629 lines=57 redactions=0
@@ raw 4-57 sha256=cca7d25ad2217e4758e037eeb4719a5ffd36773ebed1faef275db383fb767d77
=================================== FAILURES ===================================
_ test_shell_call_that_starts_a_model_client_marks_every_row_incomplete[claude -p hello] _
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:34: in test_shell_call_that_starts_a_model_client_marks_every_row_incomplete
    assert all(row["incomplete"] is True for row in rows)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:34: in <genexpr>
    assert all(row["incomplete"] is True for row in rows)
               ^^^^^^^^^^^^^^^^^
E   KeyError: 'incomplete'
_ test_shell_call_that_starts_a_model_client_marks_every_row_incomplete[superclaude reflect run] _
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:34: in test_shell_call_that_starts_a_model_client_marks_every_row_incomplete
    assert all(row["incomplete"] is True for row in rows)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:34: in <genexpr>
    assert all(row["incomplete"] is True for row in rows)
               ^^^^^^^^^^^^^^^^^
E   KeyError: 'incomplete'
_______________ test_package_without_a_client_start_is_complete ________________
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:41: in test_package_without_a_client_start_is_complete
    assert rows and all(row["incomplete"] is False for row in rows)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:41: in <genexpr>
    assert rows and all(row["incomplete"] is False for row in rows)
                        ^^^^^^^^^^^^^^^^^
E   KeyError: 'incomplete'
___ test_client_start_outside_the_window_by_the_main_session_does_not_count ____
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:47: in test_client_start_outside_the_window_by_the_main_session_does_not_count
    assert all(row["incomplete"] is False for row in rows)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:47: in <genexpr>
    assert all(row["incomplete"] is False for row in rows)
               ^^^^^^^^^^^^^^^^^
E   KeyError: 'incomplete'
_ test_helper_of_a_task_that_starts_a_client_after_the_last_record_line_counts _
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:55: in test_helper_of_a_task_that_starts_a_client_after_the_last_record_line_counts
    assert all(row["incomplete"] is True for row in rows)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:55: in <genexpr>
    assert all(row["incomplete"] is True for row in rows)
               ^^^^^^^^^^^^^^^^^
E   KeyError: 'incomplete'
____ test_marker_string_is_in_no_return_value_no_error_and_no_written_file _____
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:83: in test_marker_string_is_in_no_return_value_no_error_and_no_written_file
    assert any(row["kind"] == "review" for row in rows) and rows[0]["incomplete"] is True
                                                            ^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'incomplete'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py::test_shell_call_that_starts_a_model_client_marks_every_row_incomplete[claude -p hello]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py::test_shell_call_that_starts_a_model_client_marks_every_row_incomplete[superclaude reflect run]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py::test_package_without_a_client_start_is_complete
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py::test_client_start_outside_the_window_by_the_main_session_does_not_count
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py::test_helper_of_a_task_that_starts_a_client_after_the_last_record_line_counts
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py::test_marker_string_is_in_no_return_value_no_error_and_no_written_file
6 failed, 148 passed in 0.54s
