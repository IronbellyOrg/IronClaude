argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=90 of=95 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/t7-red-20261226T204756Z-1bf311d3.log sha256=1bf311d3304e32340dd103d193b58903bf85993f6d25c627964f2423fe786ac5 bytes=7280 lines=95 redactions=0
@@ raw 6-95 sha256=5923f1e04b92f23afa4925aba80c8d8b4ad86054305815d15657c521f2d5e23d
=================================== FAILURES ===================================
___________________ test_arm_a_counts_every_answer_row_once ____________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:240: in test_arm_a_counts_every_answer_row_once
    got = score.arm_a(answers, ratings, RULE, ["1"])
          ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'arm_a'
_________________ test_controls_count_errors_per_kind_and_warn _________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:255: in test_controls_count_errors_per_kind_and_warn
    got = score.controls(controls, ratings, RULE, ["1"])
          ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'controls'
_________________ test_missing_ratings_make_a_stage_incomplete _________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:279: in test_missing_ratings_make_a_stage_incomplete
    assert why(ratings) == ""  # 3 controls where 15 are allowed are no reason
           ^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_score.py:277: in why
    return score.incomplete(answers, rows, cases, RULE, "1")
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'incomplete'
_________ test_unanswered_findings_make_a_stage_incomplete[18-1-0-1-] __________
.dev/eval-workspaces/exp-finding-followups/test_score.py:300: in test_unanswered_findings_make_a_stage_incomplete
    got = score.incomplete(answers, ratings, cases, RULE, "1")
          ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'incomplete'
_________ test_unanswered_findings_make_a_stage_incomplete[18-0-1-1-] __________
.dev/eval-workspaces/exp-finding-followups/test_score.py:300: in test_unanswered_findings_make_a_stage_incomplete
    got = score.incomplete(answers, ratings, cases, RULE, "1")
          ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'incomplete'
_ test_unanswered_findings_make_a_stage_incomplete[17-1-0-2-3 of 20 findings] __
.dev/eval-workspaces/exp-finding-followups/test_score.py:300: in test_unanswered_findings_make_a_stage_incomplete
    got = score.incomplete(answers, ratings, cases, RULE, "1")
          ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'incomplete'
_ test_unanswered_findings_make_a_stage_incomplete[17-3-0-0-3 of 20 findings] __
.dev/eval-workspaces/exp-finding-followups/test_score.py:300: in test_unanswered_findings_make_a_stage_incomplete
    got = score.incomplete(answers, ratings, cases, RULE, "1")
          ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'incomplete'
_ test_unanswered_findings_make_a_stage_incomplete[17-0-3-0-3 of 20 findings] __
.dev/eval-workspaces/exp-finding-followups/test_score.py:300: in test_unanswered_findings_make_a_stage_incomplete
    got = score.incomplete(answers, ratings, cases, RULE, "1")
          ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'incomplete'
_ test_unanswered_findings_make_a_stage_incomplete[17-0-0-3-3 of 20 findings] __
.dev/eval-workspaces/exp-finding-followups/test_score.py:300: in test_unanswered_findings_make_a_stage_incomplete
    got = score.incomplete(answers, ratings, cases, RULE, "1")
          ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'incomplete'
_________________ test_a_stage_without_findings_is_incomplete __________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:309: in test_a_stage_without_findings_is_incomplete
    assert score.incomplete(answers, ratings, cases_for(answers), RULE, "1") == ""
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'incomplete'
__________________ test_the_stop_rule_looks_at_stage_1_alone ___________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:321: in test_the_stop_rule_looks_at_stage_1_alone
    assert score.stop(answers, ratings, RULE) == ""
           ^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'stop'
_____________ test_a_complete_run_passes_only_with_all_five_lines ______________
.dev/eval-workspaces/exp-finding-followups/test_score.py:357: in test_a_complete_run_passes_only_with_all_five_lines
    got = score.outcome(answers, ratings, cases, RULE)
          ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'outcome'
_______________ test_a_stage_1_stop_fails_and_leaves_stage_2_out _______________
.dev/eval-workspaces/exp-finding-followups/test_score.py:371: in test_a_stage_1_stop_fails_and_leaves_stage_2_out
    got = score.outcome(answers, rows, cases, RULE)
          ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'outcome'
______________________ test_only_a_complete_run_can_pass _______________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:385: in test_only_a_complete_run_can_pass
    assert score.INCOMPLETE == "incomplete: this says nothing about whether drafts are useful"
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'INCOMPLETE'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_arm_a_counts_every_answer_row_once
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_controls_count_errors_per_kind_and_warn
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_missing_ratings_make_a_stage_incomplete
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_unanswered_findings_make_a_stage_incomplete[18-1-0-1-]
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_unanswered_findings_make_a_stage_incomplete[18-0-1-1-]
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_unanswered_findings_make_a_stage_incomplete[17-1-0-2-3 of 20 findings]
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_unanswered_findings_make_a_stage_incomplete[17-3-0-0-3 of 20 findings]
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_unanswered_findings_make_a_stage_incomplete[17-0-3-0-3 of 20 findings]
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_unanswered_findings_make_a_stage_incomplete[17-0-0-3-3 of 20 findings]
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_a_stage_without_findings_is_incomplete
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_the_stop_rule_looks_at_stage_1_alone
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_a_complete_run_passes_only_with_all_five_lines
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_a_stage_1_stop_fails_and_leaves_stage_2_out
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_only_a_complete_run_can_pass
14 failed, 276 passed in 12.16s
