argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=87 of=90 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/t6-red-20261226T130510Z-80742013.log sha256=807420135be88ecfdeeb9d693d6834028925c6121bcd1769d12292bc8a2ad95e bytes=6700 lines=90 redactions=0
@@ raw 4-90 sha256=431b85ff4e01e31cc54047af6257f46171b14b5d02e651dd5040e5793e215bf7
=================================== FAILURES ===================================
______________ test_half_of_the_words_on_one_path_is_one_problem _______________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:120: in test_half_of_the_words_on_one_path_is_one_problem
    groups, recorded = joined(first, second)
                       ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:111: in joined
    return drafts.join(rows[::-1] if flip else rows, [each[0] for each in notes])
           ^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'join'
________________ test_the_same_path_and_line_alone_never_joins _________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:140: in test_the_same_path_and_line_alone_never_joins
    assert len(joined(*two())[0]) == 2
               ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:111: in joined
    return drafts.join(rows[::-1] if flip else rows, [each[0] for each in notes])
           ^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'join'
______________ test_a_same_as_mark_joins_only_inside_one_package _______________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:146: in test_a_same_as_mark_joins_only_inside_one_package
    inside = joined(note(1, "alpha bravo"), note(2, "kilo lima", path="src/b.py", same_as="pA/T1:1"))
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:111: in joined
    return drafts.join(rows[::-1] if flip else rows, [each[0] for each in notes])
           ^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'join'
_______________ test_a_row_joins_only_a_group_it_matches_in_full _______________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:156: in test_a_row_joins_only_a_group_it_matches_in_full
    assert ids(joined(*chain)[0]) == [["pA/T1:1", "pA/T1:2"], ["pA/T1:3"]]
               ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:111: in joined
    return drafts.join(rows[::-1] if flip else rows, [each[0] for each in notes])
           ^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'join'
____________________ test_put_off_and_needs_a_decision_join ____________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:160: in test_put_off_and_needs_a_decision_join
    groups, _ = joined(note(1, "alpha bravo charlie"), note(2, "alpha bravo delta", final="needs a decision"))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:111: in joined
    return drafts.join(rows[::-1] if flip else rows, [each[0] for each in notes])
           ^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'join'
________________ test_a_later_stage_never_moves_a_closed_group _________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:168: in test_a_later_stage_never_moves_a_closed_group
    assert drafts.same_problem(base, other) and not drafts.same_problem(late, other)
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'same_problem'
_______________ test_a_closed_group_is_tried_before_an_open_one ________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:180: in test_a_closed_group_is_tried_before_an_open_one
    assert drafts.same_problem(base, both) and drafts.same_problem(opened, both)
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'same_problem'
__________________ test_the_order_of_the_rows_does_not_matter __________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:194: in test_the_order_of_the_rows_does_not_matter
    groups = joined(*notes())[0]
             ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:111: in joined
    return drafts.join(rows[::-1] if flip else rows, [each[0] for each in notes])
           ^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'join'
______________ test_a_problem_with_a_recorded_issue_gets_no_group ______________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:202: in test_a_problem_with_a_recorded_issue_gets_no_group
    groups, recorded = joined(known, fresh)
                       ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:111: in joined
    return drafts.join(rows[::-1] if flip else rows, [each[0] for each in notes])
           ^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'join'
_______________ test_only_a_rated_put_off_row_records_a_problem ________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:214: in test_only_a_rated_put_off_row_records_a_problem
    groups, recorded = joined(raised)
                       ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:111: in joined
    return drafts.join(rows[::-1] if flip else rows, [each[0] for each in notes])
           ^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'join'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_half_of_the_words_on_one_path_is_one_problem
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_the_same_path_and_line_alone_never_joins
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_same_as_mark_joins_only_inside_one_package
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_row_joins_only_a_group_it_matches_in_full
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_put_off_and_needs_a_decision_join
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_later_stage_never_moves_a_closed_group
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_closed_group_is_tried_before_an_open_one
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_the_order_of_the_rows_does_not_matter
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_problem_with_a_recorded_issue_gets_no_group
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_only_a_rated_put_off_row_records_a_problem
10 failed, 153 passed in 134.41s (0:02:14)
