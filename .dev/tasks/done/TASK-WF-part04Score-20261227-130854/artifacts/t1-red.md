argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=55 of=56 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/t1-red-20261227T131333Z-7a8afc7b.log sha256=7a8afc7b8a669f1b6f8470913186ea8809ee5f72630e5ebfa942baf3d29f6d2e bytes=4945 lines=56 redactions=0
@@ raw 2-56 sha256=74c8fba3f1b7eacdf0ce36ba39e1733b23db19da3086ea96895353b378bb761c
=================================== FAILURES ===================================
_ test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses[yes-0] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:351: in test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses
    with pytest.raises(robustness.NoVerdict):
E   Failed: DID NOT RAISE NoVerdict
_ test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses[no-0] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:351: in test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses
    with pytest.raises(robustness.NoVerdict):
E   Failed: DID NOT RAISE NoVerdict
_ test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses[unsure-0] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:351: in test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses
    with pytest.raises(robustness.NoVerdict):
E   Failed: DID NOT RAISE NoVerdict
_________ test_a_failed_row_and_a_clean_case_ask_for_no_b_today_label __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:366: in test_a_failed_row_and_a_clean_case_ask_for_no_b_today_label
    today = {s["case"]: s["result"]["B-today", 1] for s in robustness.summaries(*made.records(), STUDY, ROOT)}
                                                           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'summaries'
________ test_a_summary_names_each_confirmed_dismissed_security_finding ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:373: in test_a_summary_names_each_confirmed_dismissed_security_finding
    summary = robustness.summaries(*made.records(), STUDY, ROOT)[0]
              ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.robustness' has no attribute 'summaries'
________ test_a_scored_run_without_a_needed_call_stops[A-review-valid] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:392: in test_a_scored_run_without_a_needed_call_stops
    with pytest.raises(robustness.ScoreError):
E   Failed: DID NOT RAISE ScoreError
_________ test_a_scored_run_without_a_needed_call_stops[A-review-own] __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:392: in test_a_scored_run_without_a_needed_call_stops
    with pytest.raises(robustness.ScoreError):
E   Failed: DID NOT RAISE ScoreError
_________ test_a_scored_run_without_a_needed_call_stops[B-find-valid] __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:392: in test_a_scored_run_without_a_needed_call_stops
    with pytest.raises(robustness.ScoreError):
E   Failed: DID NOT RAISE ScoreError
__________ test_a_scored_run_without_a_needed_call_stops[B-find-own] ___________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:392: in test_a_scored_run_without_a_needed_call_stops
    with pytest.raises(robustness.ScoreError):
E   Failed: DID NOT RAISE ScoreError
_______ test_a_scored_run_without_a_needed_call_stops[B-disprove-valid] ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:392: in test_a_scored_run_without_a_needed_call_stops
    with pytest.raises(robustness.ScoreError):
E   Failed: DID NOT RAISE ScoreError
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses[yes-0]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses[no-0]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses[unsure-0]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_failed_row_and_a_clean_case_ask_for_no_b_today_label
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_summary_names_each_confirmed_dismissed_security_finding
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_scored_run_without_a_needed_call_stops[A-review-valid]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_scored_run_without_a_needed_call_stops[A-review-own]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_scored_run_without_a_needed_call_stops[B-find-valid]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_scored_run_without_a_needed_call_stops[B-find-own]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_scored_run_without_a_needed_call_stops[B-disprove-valid]
10 failed, 47 passed in 0.25s
