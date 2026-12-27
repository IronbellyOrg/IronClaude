argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=135 of=136 truncated=no
raw: .dev/evidence/TASK-WF-part10C2Request-20261227-181649/t3-red-20261227T183636Z-ac5e5713.log sha256=ac5e57134936e65ecd7ec4499f01294253acb64bf92bb9819a648e08176c2775 bytes=12123 lines=136 redactions=0
@@ raw 2-136 sha256=7720c1567e8e7e66255164e7f06689f2f8497511760a0a21d1d393d556282ff2
=================================== FAILURES ===================================
_ test_the_ruling_decides_whether_a_finding_blocks[F1.1 kept trigger="any run" path=src/a.py:2 wrong="lower case"-kept-True] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:151: in test_the_ruling_decides_whether_a_finding_blocks
    row, ids = two_step(tmp_path, script(FIND, ruling))
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
_ test_the_ruling_decides_whether_a_finding_blocks[F1.1 disproved quote="The second line is upper case."-disproved-False] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:151: in test_the_ruling_decides_whether_a_finding_blocks
    row, ids = two_step(tmp_path, script(FIND, ruling))
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
_ test_the_ruling_decides_whether_a_finding_blocks[F1.1 unproven-unproven-True] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:151: in test_the_ruling_decides_whether_a_finding_blocks
    row, ids = two_step(tmp_path, script(FIND, ruling))
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
_______ test_a_protected_finding_blocks_without_a_ruling_and_is_not_sent _______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:160: in test_a_protected_finding_blocks_without_a_ruling_and_is_not_sent
    row = two_step(tmp_path, script(f"{FIND}\n{GUARDED}", DISPROVED))[0]
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
_ test_without_an_unprotected_finding_no_disprove_call_is_made[NO FINDINGS-does not block] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:176: in test_without_an_unprotected_finding_no_disprove_call_is_made
    row = two_step(tmp_path, fake)[0]
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
__ test_without_an_unprotected_finding_no_disprove_call_is_made[text1-blocks] __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:176: in test_without_an_unprotected_finding_no_disprove_call_is_made
    row = two_step(tmp_path, fake)[0]
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
___________ test_neither_reading_matches_outside_every_place[given0] ___________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:184: in test_neither_reading_matches_outside_every_place
    row = two_step(tmp_path, script(FIND, KEPT), given)[0]
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
___________ test_neither_reading_matches_outside_every_place[given1] ___________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:184: in test_neither_reading_matches_outside_every_place
    row = two_step(tmp_path, script(FIND, KEPT), given)[0]
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
_________ test_a_ruling_left_out_is_asked_again_and_then_fails_as_own __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:190: in test_a_ruling_left_out_is_asked_again_and_then_fails_as_own
    row = two_step(tmp_path, script(f"{FIND}\n{SECOND}", KEPT, KEPT))[0]
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
_____ test_an_outside_fault_in_the_disprove_step_lists_the_find_call_only ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:200: in test_an_outside_fault_in_the_disprove_step_lists_the_find_call_only
    row = two_step(tmp_path, fake)[0]
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
______ test_an_unreadable_find_reply_gives_a_failed_row_without_findings _______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:205: in test_an_unreadable_find_reply_gives_a_failed_row_without_findings
    row = two_step(tmp_path, script("junk", "junk"))[0]
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
______________ test_a_disprove_reply_with_the_find_reply_id_fails ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:210: in test_a_disprove_reply_with_the_find_reply_id_fails
    row = two_step(tmp_path, Fake(answer("m1", FIND), answer("m1", KEPT)))[0]
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
_______________ test_the_scorer_accepts_the_rows_of_both_methods _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:239: in test_the_scorer_accepts_the_rows_of_both_methods
    cases, made = small_study(tmp_path, lambda key: Fake(answer(f"f{key}", "NO FINDINGS")))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:226: in small_study
    made.rows[record["id"], "B", repeat] = two_step(tmp_path, fake, given, repeat)[0]
                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
____ test_a_failed_disprove_step_keeps_the_protected_finding_for_its_label _____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:249: in test_a_failed_disprove_step_keeps_the_protected_finding_for_its_label
    cases, made = small_study(tmp_path, fake)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:226: in small_study
    made.rows[record["id"], "B", repeat] = two_step(tmp_path, fake, given, repeat)[0]
                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:135: in two_step
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)
                                                               ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'disprove_row'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_the_ruling_decides_whether_a_finding_blocks[F1.1 kept trigger="any run" path=src/a.py:2 wrong="lower case"-kept-True]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_the_ruling_decides_whether_a_finding_blocks[F1.1 disproved quote="The second line is upper case."-disproved-False]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_the_ruling_decides_whether_a_finding_blocks[F1.1 unproven-unproven-True]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_a_protected_finding_blocks_without_a_ruling_and_is_not_sent
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_without_an_unprotected_finding_no_disprove_call_is_made[NO FINDINGS-does not block]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_without_an_unprotected_finding_no_disprove_call_is_made[text1-blocks]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_neither_reading_matches_outside_every_place[given0]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_neither_reading_matches_outside_every_place[given1]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_a_ruling_left_out_is_asked_again_and_then_fails_as_own
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_an_outside_fault_in_the_disprove_step_lists_the_find_call_only
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_an_unreadable_find_reply_gives_a_failed_row_without_findings
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_a_disprove_reply_with_the_find_reply_id_fails
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_the_scorer_accepts_the_rows_of_both_methods
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_a_failed_disprove_step_keeps_the_protected_finding_for_its_label
14 failed, 12 passed in 2.91s
