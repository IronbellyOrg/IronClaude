argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=51 of=52 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/t10-reader-test-3-20261226T162648Z-516dfb85.log sha256=516dfb85f5bd718a4619d10eca68929f4f4d689b5cc05a93b4577d9aaaebd69e bytes=5091 lines=52 redactions=0
@@ raw 2-52 sha256=c1bfb1fdff78c320ed698b42b08b926ae5776d4604b9e6075359bd1ddadfc209
=================================== FAILURES ===================================
_ test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/t1.line-T1: start sha=0000000000000000000000000000000000000000\n-cat /tmp/t1.line >> /x/pkg-a/progress.md-/x/pkg-a/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:277: in test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it
    assert call["record_lines"] == [("1", "start")]
E   AssertionError: assert [] == [('1', 'start')]
E     
E     Right contains one more item: ('1', 'start')
E     Use -v to get more diff
_ test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/w.sh-echo "T1: start sha=0000000000000000000000000000000000000000" >> /x/pkg-a/progress.md\n-bash /tmp/w.sh-/x/pkg-a/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:277: in test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it
    assert call["record_lines"] == [("1", "start")]
E   AssertionError: assert [] == [('1', 'start')]
E     
E     Right contains one more item: ('1', 'start')
E     Use -v to get more diff
_ test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/w.sh-P=pkg-a\necho "T1: start sha=0000000000000000000000000000000000000000" >> $P/progress.md\n-bash /tmp/w.sh-/x/pkg-a/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:277: in test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it
    assert call["record_lines"] == [("1", "start")]
E   AssertionError: assert [] == [('1', 'start')]
E     
E     Right contains one more item: ('1', 'start')
E     Use -v to get more diff
_ test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/w.sh-cd /y\necho "T1: start sha=0000000000000000000000000000000000000000" >> pkg-a/progress.md\n-bash /tmp/w.sh-unknown] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:277: in test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it
    assert call["record_lines"] == [("1", "start")]
E   AssertionError: assert [] == [('1', 'start')]
E     
E     Right contains one more item: ('1', 'start')
E     Use -v to get more diff
_ test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/w.sh-echo "T1: start sha=0000000000000000000000000000000000000000" >> "$1/progress.md"\n-bash /tmp/w.sh /x/pkg-a-unknown] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:277: in test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it
    assert call["record_lines"] == [("1", "start")]
E   AssertionError: assert [] == [('1', 'start')]
E     
E     Right contains one more item: ('1', 'start')
E     Use -v to get more diff
__________________ test_an_edit_of_a_written_file_is_followed __________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:289: in test_an_edit_of_a_written_file_is_followed
    assert call["record_lines"] == [("2", "start")]
E   AssertionError: assert [] == [('2', 'start')]
E     
E     Right contains one more item: ('2', 'start')
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/t1.line-T1: start sha=0000000000000000000000000000000000000000\n-cat /tmp/t1.line >> /x/pkg-a/progress.md-/x/pkg-a/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/w.sh-echo "T1: start sha=0000000000000000000000000000000000000000" >> /x/pkg-a/progress.md\n-bash /tmp/w.sh-/x/pkg-a/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/w.sh-P=pkg-a\necho "T1: start sha=0000000000000000000000000000000000000000" >> $P/progress.md\n-bash /tmp/w.sh-/x/pkg-a/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/w.sh-cd /y\necho "T1: start sha=0000000000000000000000000000000000000000" >> pkg-a/progress.md\n-bash /tmp/w.sh-unknown]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it[/tmp/w.sh-echo "T1: start sha=0000000000000000000000000000000000000000" >> "$1/progress.md"\n-bash /tmp/w.sh /x/pkg-a-unknown]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_an_edit_of_a_written_file_is_followed
6 failed, 56 passed in 0.25s
