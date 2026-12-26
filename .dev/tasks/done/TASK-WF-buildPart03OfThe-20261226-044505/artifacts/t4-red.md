argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=183 of=186 truncated=no
raw: .dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/t4-red-20261226T055831Z-f7ed837e.log sha256=f7ed837eaa8335341ee9001aca41aff627e647d559403a69632d2de31f6abc0e bytes=12390 lines=186 redactions=0
@@ raw 4-186 sha256=7c064fca0ecf805d409d02684005784f0b3f2af73368264a5c8750c140bb8f83
=================================== FAILURES ===================================
___ test_report_of_a_passing_run_shows_every_run_every_pair_and_ends_in_pass ___
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:410: in test_report_of_a_passing_run_shows_every_run_every_pair_and_ends_in_pass
    text = told(pairs_of(24))
           ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
_ test_report_shows_large_decimals_in_full_and_refuses_seconds_that_are_no_number _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:425: in test_report_shows_large_decimals_in_full_and_refuses_seconds_that_are_no_number
    assert "| 123456.5 |" in told(lines)
                             ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
___________ test_report_is_written_for_values_of_any_size_and_shape ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:446: in test_report_is_written_for_values_of_any_size_and_shape
    text = whole_text(told(old), old)
                      ^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
___ test_report_of_a_failing_run_names_the_line_that_failed_with_its_number ____
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:475: in test_report_of_a_failing_run_names_the_line_that_failed_with_its_number
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
______ test_report_with_four_left_out_pairs_is_incomplete_and_lists_them _______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:483: in test_report_with_four_left_out_pairs_is_incomplete_and_lists_them
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
____ test_report_run_row_shows_reason_token_kinds_models_repair_and_rulings ____
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:500: in test_report_run_row_shows_reason_token_kinds_models_repair_and_rulings
    text = told([a, b, *bare])
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
__________ test_report_lists_broken_late_b_only_replaced_and_not_run ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:513: in test_report_lists_broken_late_b_only_replaced_and_not_run
    text = told(lines, cases)
           ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
______ test_report_shows_the_finished_side_of_a_pair_that_did_not_finish _______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:527: in test_report_shows_the_finished_side_of_a_pair_that_did_not_finish
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
_____________ test_report_spread_and_token_totals_on_known_values ______________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:535: in test_report_spread_and_token_totals_on_known_values
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
___ test_report_takes_the_median_of_the_ratios_not_the_ratio_of_the_medians ____
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:542: in test_report_takes_the_median_of_the_ratios_not_the_ratio_of_the_medians
    assert "(B divided by A): 2\n" in told(spent([1, 100, 100], [2, 50, 300]))
                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
___ test_report_lists_superseded_lines_and_keeps_them_out_of_the_pass_lines ____
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:550: in test_report_lists_superseded_lines_and_keeps_them_out_of_the_pass_lines
    text = told(old + pair(0))
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
__________ test_report_is_written_in_the_thin_cases[lines0-needles0] ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:580: in test_report_is_written_in_the_thin_cases
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
__________ test_report_is_written_in_the_thin_cases[lines1-needles1] ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:580: in test_report_is_written_in_the_thin_cases
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
__________ test_report_is_written_in_the_thin_cases[lines2-needles2] ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:580: in test_report_is_written_in_the_thin_cases
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
__________ test_report_is_written_in_the_thin_cases[lines3-needles3] ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:580: in test_report_is_written_in_the_thin_cases
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
__________ test_report_is_written_in_the_thin_cases[lines4-needles4] ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:580: in test_report_is_written_in_the_thin_cases
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
__________ test_report_is_written_in_the_thin_cases[lines5-needles5] ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:580: in test_report_is_written_in_the_thin_cases
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
__________ test_report_is_written_in_the_thin_cases[lines6-needles6] ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:580: in test_report_is_written_in_the_thin_cases
    text = told(lines)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
_____________ test_report_states_the_unjudged_facts_and_the_claim ______________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:586: in test_report_states_the_unjudged_facts_and_the_claim
    text = told(pairs_of(24))
           ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
____________ test_report_opens_in_plain_words_and_holds_no_checkbox ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:597: in test_report_opens_in_plain_words_and_holds_no_checkbox
    rows = told(pairs_of(3)).splitlines()
           ^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:402: in told
    return score.report(lines, PLAN, cases)
           ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'report'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_of_a_passing_run_shows_every_run_every_pair_and_ends_in_pass
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_shows_large_decimals_in_full_and_refuses_seconds_that_are_no_number
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_is_written_for_values_of_any_size_and_shape
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_of_a_failing_run_names_the_line_that_failed_with_its_number
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_with_four_left_out_pairs_is_incomplete_and_lists_them
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_run_row_shows_reason_token_kinds_models_repair_and_rulings
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_lists_broken_late_b_only_replaced_and_not_run
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_shows_the_finished_side_of_a_pair_that_did_not_finish
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_spread_and_token_totals_on_known_values
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_takes_the_median_of_the_ratios_not_the_ratio_of_the_medians
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_lists_superseded_lines_and_keeps_them_out_of_the_pass_lines
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_is_written_in_the_thin_cases[lines0-needles0]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_is_written_in_the_thin_cases[lines1-needles1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_is_written_in_the_thin_cases[lines2-needles2]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_is_written_in_the_thin_cases[lines3-needles3]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_is_written_in_the_thin_cases[lines4-needles4]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_is_written_in_the_thin_cases[lines5-needles5]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_is_written_in_the_thin_cases[lines6-needles6]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_states_the_unjudged_facts_and_the_claim
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_opens_in_plain_words_and_holds_no_checkbox
20 failed, 151 passed in 6.98s
