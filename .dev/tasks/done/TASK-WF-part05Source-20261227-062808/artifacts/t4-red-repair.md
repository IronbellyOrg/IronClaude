argv: uv run pytest -p no:cacheprovider .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py -q -k 'stood_in_the_starting_file or form_feed'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=16 of=17 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261227-062808/t4-red-repair-20261227T070840Z-afb4eced.log sha256=afb4eced947edde154e2361d31d9936ed327c203160f035592456f39e4d028dc bytes=1408 lines=17 redactions=0
@@ raw 2-17 sha256=5544c7bb74c3ced4907ddfe3dd1123e0b555e432468912c90ad032626887b240
=================================== FAILURES ===================================
_ test_a_line_number_of_git_picks_the_same_line_after_a_form_feed_or_a_line_end_of_windows _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:254: in test_a_line_number_of_git_picks_the_same_line_after_a_form_feed_or_a_line_end_of_windows
    assert sides.removed_parts(tmp_path, ["f:2-2"], ["B1 remove | x"]) == [("f", ("removed",))]
E   AssertionError: assert [('f', ('b',))] == [('f', ('removed',))]
E     
E     At index 0 diff: ('f', ('b',)) != ('f', ('removed',))
E     Use -v to get more diff
______ test_a_limit_does_not_count_lines_that_stood_in_the_starting_file _______
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:260: in test_a_limit_does_not_count_lines_that_stood_in_the_starting_file
    assert got["accepted"] is False and got["rulings"]["came_back"] == 0
E   assert (False is False and 1 == 0)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_line_number_of_git_picks_the_same_line_after_a_form_feed_or_a_line_end_of_windows
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_limit_does_not_count_lines_that_stood_in_the_starting_file
2 failed, 47 deselected in 4.81s
