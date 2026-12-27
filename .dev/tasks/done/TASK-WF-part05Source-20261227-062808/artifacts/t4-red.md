argv: uv run pytest -p no:cacheprovider .dev/eval-workspaces/exp-subtract-first/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=105 of=113 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261227-062808/t4-red-20261227T065944Z-d2977152.log sha256=d2977152f42d751865157daa3f75d1ea0b943321a77f0c84227724d9b8b0d17c bytes=9612 lines=113 redactions=0
@@ raw 9-113 sha256=15b34f3e356dbddfc114a540feb77be3bc4094cce1017345407a6530f35f1f02
=================================== FAILURES ===================================
____ test_a_valid_line_says_whether_a_repair_ran_and_what_the_fixer_got[A] _____
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:198: in test_a_valid_line_says_whether_a_repair_ran_and_what_the_fixer_got
    assert got["repair"] is True and got["fixer"] == {"rulings_block": which == "B", "findings": 1, "sha256": digest}
                                     ^^^^^^^^^^^^
E   KeyError: 'fixer'
____ test_a_valid_line_says_whether_a_repair_ran_and_what_the_fixer_got[B] _____
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:198: in test_a_valid_line_says_whether_a_repair_ran_and_what_the_fixer_got
    assert got["repair"] is True and got["fixer"] == {"rulings_block": which == "B", "findings": 1, "sha256": digest}
                                     ^^^^^^^^^^^^
E   KeyError: 'fixer'
______ test_side_b_counts_the_removed_parts_that_came_back[nothing back] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:216: in test_side_b_counts_the_removed_parts_that_came_back
    assert got["state"] == "valid" and got["rulings"]["came_back"] == back
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'came_back'
________ test_side_b_counts_the_removed_parts_that_came_back[the fixer] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:216: in test_side_b_counts_the_removed_parts_that_came_back
    assert got["state"] == "valid" and got["rulings"]["came_back"] == back
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'came_back'
______ test_side_b_counts_the_removed_parts_that_came_back[the executor] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:216: in test_side_b_counts_the_removed_parts_that_came_back
    assert got["state"] == "valid" and got["rulings"]["came_back"] == back
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'came_back'
___ test_side_b_counts_the_removed_parts_that_came_back[back before a limit] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:216: in test_side_b_counts_the_removed_parts_that_came_back
    assert got["state"] == "valid" and got["rulings"]["came_back"] == back
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'came_back'
_________ test_side_b_counts_the_removed_parts_that_came_back[a limit] _________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:216: in test_side_b_counts_the_removed_parts_that_came_back
    assert got["state"] == "valid" and got["rulings"]["came_back"] == back
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'came_back'
_________ test_side_b_counts_the_removed_parts_that_came_back[replace] _________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:216: in test_side_b_counts_the_removed_parts_that_came_back
    assert got["state"] == "valid" and got["rulings"]["came_back"] == back
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'came_back'
_______ test_an_early_exit_of_side_b_carries_the_count[rulings refused] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:225: in test_an_early_exit_of_side_b_carries_the_count
    assert got["rulings"]["came_back"] == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'came_back'
_______ test_an_early_exit_of_side_b_carries_the_count[advice rejected] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:225: in test_an_early_exit_of_side_b_carries_the_count
    assert got["rulings"]["came_back"] == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'came_back'
___________ test_an_early_exit_of_side_b_carries_the_count[dispute] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:225: in test_an_early_exit_of_side_b_carries_the_count
    assert got["rulings"]["came_back"] == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'came_back'
_ test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[stood there before] _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:249: in test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start
    assert sides.came_back(run) == back
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'came_back'
_ test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[a new copy] _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:249: in test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start
    assert sides.came_back(run) == back
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'came_back'
_ test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[two ruled one back] _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:249: in test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start
    assert sides.came_back(run) == back
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'came_back'
_ test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[two back] _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:249: in test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start
    assert sides.came_back(run) == back
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'came_back'
_ test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[blank] _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:249: in test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start
    assert sides.came_back(run) == back
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'came_back'
_ test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[no file] _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:249: in test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start
    assert sides.came_back(run) == back
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'came_back'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_valid_line_says_whether_a_repair_ran_and_what_the_fixer_got[A]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_valid_line_says_whether_a_repair_ran_and_what_the_fixer_got[B]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_side_b_counts_the_removed_parts_that_came_back[nothing back]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_side_b_counts_the_removed_parts_that_came_back[the fixer]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_side_b_counts_the_removed_parts_that_came_back[the executor]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_side_b_counts_the_removed_parts_that_came_back[back before a limit]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_side_b_counts_the_removed_parts_that_came_back[a limit]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_side_b_counts_the_removed_parts_that_came_back[replace]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_an_early_exit_of_side_b_carries_the_count[rulings refused]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_an_early_exit_of_side_b_carries_the_count[advice rejected]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_an_early_exit_of_side_b_carries_the_count[dispute]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[stood there before]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[a new copy]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[two ruled one back]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[two back]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[blank]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start[no file]
17 failed, 490 passed in 408.07s (0:06:48)
