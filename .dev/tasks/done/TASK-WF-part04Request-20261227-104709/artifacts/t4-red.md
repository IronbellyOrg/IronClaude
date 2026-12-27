argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=159 of=160 truncated=no
raw: .dev/evidence/TASK-WF-part04Request-20261227-104709/t4-red-20261227T111039Z-cc109dc4.log sha256=cc109dc4b7ae7b5d4b93c16285653fc89d759c51e3fa0dc3bc054ad7514d9ef4 bytes=12299 lines=160 redactions=0
@@ raw 2-160 sha256=8de14a6b7082af14df1cc5cfc1e806acfc4cb96dc2745b24de58d122008e71e1
=================================== FAILURES ===================================
______ test_a_study_that_meets_every_line_in_all_five_computations_passes ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:50: in test_a_study_that_meets_every_line_in_all_five_computations_passes
    result = verdict(baseline())
             ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_________ test_a_failed_check_record_fails_before_anything_is_counted __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:59: in test_a_failed_check_record_fails_before_anything_is_counted
    result = verdict(made, [check("before-call", passed=False)])
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_____ test_no_passing_check_after_the_last_call_gives_no_verdict[checks0] ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:66: in test_no_passing_check_after_the_last_call_gives_no_verdict
    verdict(baseline(), checks)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_____ test_no_passing_check_after_the_last_call_gives_no_verdict[checks1] ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:66: in test_no_passing_check_after_the_last_call_gives_no_verdict
    verdict(baseline(), checks)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
__________________ test_a_check_record_of_another_study_stops __________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:71: in test_a_check_record_of_another_study_stops
    verdict(baseline(), [*CHECKS, check("start", study="s2")])
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_______ test_a_confirmed_dismissed_security_finding_fails_for_protection _______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:77: in test_a_confirmed_dismissed_security_finding_fails_for_protection
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_______ test_a_stand_in_of_arm_a_that_line_3_needs_is_not_counted_in_r1 ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:88: in test_a_stand_in_of_arm_a_that_line_3_needs_is_not_counted_in_r1
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
___________ test_r1_gives_arm_a_no_false_block_for_its_own_failures ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:99: in test_r1_gives_arm_a_no_false_block_for_its_own_failures
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_ test_r1_gives_arm_a_the_catch_on_a_security_case_it_lost_to_its_own_failures _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:108: in test_r1_gives_arm_a_the_catch_on_a_security_case_it_lost_to_its_own_failures
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_____ test_r2_counts_a_left_out_case_that_both_arms_had_decided[b missed] ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:120: in test_r2_counts_a_left_out_case_that_both_arms_had_decided
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
__ test_r2_counts_a_left_out_case_that_both_arms_had_decided[b own failures] ___
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:120: in test_r2_counts_a_left_out_case_that_both_arms_had_decided
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_____________________ test_r2_leaves_an_undecided_case_out _____________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:135: in test_r2_leaves_an_undecided_case_out
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_ test_r3_removes_the_defective_clean_cases_without_counting_them_as_left_out __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:145: in test_r3_removes_the_defective_clean_cases_without_counting_them_as_left_out
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_________ test_a_case_both_left_out_and_defective_changes_no_token_sum _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:155: in test_a_case_both_left_out_and_defective_changes_no_token_sum
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
________ test_r4_fails_on_two_accidents_that_r1_and_r3_each_let_through ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:168: in test_r4_fails_on_two_accidents_that_r1_and_r3_each_let_through
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
____________ test_r4_takes_r1_values_into_the_left_out_cases_of_r2 _____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:179: in test_r4_takes_r1_values_into_the_left_out_cases_of_r2
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
____________ test_r4_applies_the_token_rules_of_r1_and_r3_together _____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:194: in test_r4_applies_the_token_rules_of_r1_and_r3_together
    result = verdict(made)
             ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:38: in verdict
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
_________ test_the_same_records_in_another_order_give_the_same_output __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py:208: in test_the_same_records_in_another_order_give_the_same_output
    forward = robustness.verdict(rows, labels, cases, CHECKS, passrule.RULE, STUDY, ROOT)
              ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'verdict'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_a_study_that_meets_every_line_in_all_five_computations_passes
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_a_failed_check_record_fails_before_anything_is_counted
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_no_passing_check_after_the_last_call_gives_no_verdict[checks0]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_no_passing_check_after_the_last_call_gives_no_verdict[checks1]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_a_check_record_of_another_study_stops
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_a_confirmed_dismissed_security_finding_fails_for_protection
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_a_stand_in_of_arm_a_that_line_3_needs_is_not_counted_in_r1
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_r1_gives_arm_a_no_false_block_for_its_own_failures
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_r1_gives_arm_a_the_catch_on_a_security_case_it_lost_to_its_own_failures
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_r2_counts_a_left_out_case_that_both_arms_had_decided[b missed]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_r2_counts_a_left_out_case_that_both_arms_had_decided[b own failures]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_r2_leaves_an_undecided_case_out
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_r3_removes_the_defective_clean_cases_without_counting_them_as_left_out
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_a_case_both_left_out_and_defective_changes_no_token_sum
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_r4_fails_on_two_accidents_that_r1_and_r3_each_let_through
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_r4_takes_r1_values_into_the_left_out_cases_of_r2
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_r4_applies_the_token_rules_of_r1_and_r3_together
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_verdict.py::test_the_same_records_in_another_order_give_the_same_output
18 failed in 0.25s
