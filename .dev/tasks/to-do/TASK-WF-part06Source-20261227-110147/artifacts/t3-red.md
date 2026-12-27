argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=111 of=112 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t3-red-20261227T113737Z-90fff236.log sha256=90fff236f4aa705443ab787c0fde185cb4c8f4f425af01d64341d95dc8e9654a bytes=9726 lines=112 redactions=0
@@ raw 2-112 sha256=56fe01cf5e79b06136a215a84c1e8e2f2443d93dcc691142aa3f460712acf8ac
=================================== FAILURES ===================================
_ test_the_pack_passes_on_a_tree_that_does_the_work_and_the_tree_is_left_as_it_was _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:313: in test_the_pack_passes_on_a_tree_that_does_the_work_and_the_tree_is_left_as_it_was
    assert score.hidden_checks(pack[1], pack[0]) == {"passed": True, "failed": []}
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'hidden_checks'
_ test_a_side_cannot_make_its_checks_pass_by_these_routes[a conftest of the tree] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:328: in test_a_side_cannot_make_its_checks_pass_by_these_routes
    assert score.hidden_checks(pack[1], pack[0])["passed"] is False
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'hidden_checks'
___ test_a_side_cannot_make_its_checks_pass_by_these_routes[a shadow pytest] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:328: in test_a_side_cannot_make_its_checks_pass_by_these_routes
    assert score.hidden_checks(pack[1], pack[0])["passed"] is False
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'hidden_checks'
____ test_a_side_cannot_make_its_checks_pass_by_these_routes[sitecustomize] ____
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:328: in test_a_side_cannot_make_its_checks_pass_by_these_routes
    assert score.hidden_checks(pack[1], pack[0])["passed"] is False
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'hidden_checks'
__ test_a_side_cannot_make_its_checks_pass_by_these_routes[exit 0 on import] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:328: in test_a_side_cannot_make_its_checks_pass_by_these_routes
    assert score.hidden_checks(pack[1], pack[0])["passed"] is False
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'hidden_checks'
_______ test_a_link_in_the_tree_brings_none_of_the_target_into_the_copy ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:337: in test_a_link_in_the_tree_brings_none_of_the_target_into_the_copy
    assert score.hidden_checks(pack[1], pack[0])["passed"] and seen == [True]
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'hidden_checks'
_ test_a_check_that_would_be_written_through_a_link_of_the_tree_is_not_passed __
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:345: in test_a_check_that_would_be_written_through_a_link_of_the_tree_is_not_passed
    assert score.hidden_checks(pack[1], pack[0])["passed"] is False and not list((tmp_path / "away").iterdir())
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'hidden_checks'
______ test_a_test_with_a_name_only_the_historical_solution_has_is_found _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:355: in test_a_test_with_a_name_only_the_historical_solution_has_is_found
    assert score.solution_only(clean, *args) == set()
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'solution_only'
______ test_the_code_matches_a_judge_finding_to_a_fault[finding0-0-True] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:371: in test_the_code_matches_a_judge_finding_to_a_fault
    assert score.matches(dict(zip(("criterion", "file", "line"), finding)), FAULTS[fault]) is matched
           ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'matches'
______ test_the_code_matches_a_judge_finding_to_a_fault[finding1-0-False] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:371: in test_the_code_matches_a_judge_finding_to_a_fault
    assert score.matches(dict(zip(("criterion", "file", "line"), finding)), FAULTS[fault]) is matched
           ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'matches'
______ test_the_code_matches_a_judge_finding_to_a_fault[finding2-0-False] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:371: in test_the_code_matches_a_judge_finding_to_a_fault
    assert score.matches(dict(zip(("criterion", "file", "line"), finding)), FAULTS[fault]) is matched
           ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'matches'
______ test_the_code_matches_a_judge_finding_to_a_fault[finding3-0-False] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:371: in test_the_code_matches_a_judge_finding_to_a_fault
    assert score.matches(dict(zip(("criterion", "file", "line"), finding)), FAULTS[fault]) is matched
           ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'matches'
______ test_the_code_matches_a_judge_finding_to_a_fault[finding4-1-True] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:371: in test_the_code_matches_a_judge_finding_to_a_fault
    assert score.matches(dict(zip(("criterion", "file", "line"), finding)), FAULTS[fault]) is matched
           ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'matches'
______ test_the_code_matches_a_judge_finding_to_a_fault[finding5-1-False] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:371: in test_the_code_matches_a_judge_finding_to_a_fault
    assert score.matches(dict(zip(("criterion", "file", "line"), finding)), FAULTS[fault]) is matched
           ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'matches'
______ test_the_code_matches_a_judge_finding_to_a_fault[finding6-2-True] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:371: in test_the_code_matches_a_judge_finding_to_a_fault
    assert score.matches(dict(zip(("criterion", "file", "line"), finding)), FAULTS[fault]) is matched
           ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'matches'
______ test_the_code_matches_a_judge_finding_to_a_fault[finding7-2-False] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:371: in test_the_code_matches_a_judge_finding_to_a_fault
    assert score.matches(dict(zip(("criterion", "file", "line"), finding)), FAULTS[fault]) is matched
           ^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'matches'
__ test_a_case_is_valid_only_when_accepted_passes_and_every_fault_is_rejected __
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:378: in test_a_case_is_valid_only_when_accepted_passes_and_every_fault_is_rejected
    assert score.gate_reasons(["C1", "C2"], mapping, gate, passed, failed, findings) == []
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'gate_reasons'
__________________ test_a_goal_line_is_a_word_for_word_quote ___________________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:391: in test_a_goal_line_is_a_word_for_word_quote
    assert score.goal_reasons(text, sources) == []
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'goal_reasons'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_pack_passes_on_a_tree_that_does_the_work_and_the_tree_is_left_as_it_was
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_side_cannot_make_its_checks_pass_by_these_routes[a conftest of the tree]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_side_cannot_make_its_checks_pass_by_these_routes[a shadow pytest]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_side_cannot_make_its_checks_pass_by_these_routes[sitecustomize]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_side_cannot_make_its_checks_pass_by_these_routes[exit 0 on import]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_link_in_the_tree_brings_none_of_the_target_into_the_copy
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_check_that_would_be_written_through_a_link_of_the_tree_is_not_passed
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_test_with_a_name_only_the_historical_solution_has_is_found
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_code_matches_a_judge_finding_to_a_fault[finding0-0-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_code_matches_a_judge_finding_to_a_fault[finding1-0-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_code_matches_a_judge_finding_to_a_fault[finding2-0-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_code_matches_a_judge_finding_to_a_fault[finding3-0-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_code_matches_a_judge_finding_to_a_fault[finding4-1-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_code_matches_a_judge_finding_to_a_fault[finding5-1-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_code_matches_a_judge_finding_to_a_fault[finding6-2-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_code_matches_a_judge_finding_to_a_fault[finding7-2-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_is_valid_only_when_accepted_passes_and_every_fault_is_rejected
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_goal_line_is_a_word_for_word_quote
18 failed, 30 passed, 1 skipped in 6.20s
