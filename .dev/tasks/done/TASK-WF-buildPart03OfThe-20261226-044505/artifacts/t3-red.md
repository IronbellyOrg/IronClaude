argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=56 of=59 truncated=no
raw: .dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/t3-red-20261226T052734Z-d61bad87.log sha256=d61bad878034086de28bfe53ff82ea2abe750ca9ade1cab173c1903e6d1baa17 bytes=4426 lines=59 redactions=0
@@ raw 4-59 sha256=6d7108ba06c3ea3718f3fa635fb412bf6ca6bebf6ef800638823fe884616f65a
=================================== FAILURES ===================================
____________ test_simulate_gives_the_same_figures_for_the_same_call ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:358: in test_simulate_gives_the_same_figures_for_the_same_call
    first = chances()
            ^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:354: in chances
    return score.simulate({**PLAN, **values}, runs)
           ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'simulate'
______ test_simulate_passes_a_sure_winner_always_and_a_token_loser_never _______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:365: in test_simulate_passes_a_sure_winner_always_and_a_token_loser_never
    assert chances(200, scenarios=SURE)["better"] == {"independent": 1.0, "linked": 1.0}
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:354: in chances
    return score.simulate({**PLAN, **values}, runs)
           ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'simulate'
_ test_simulate_passes_a_better_b_more_often_and_an_allowance_never_lowers_a_figure _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:370: in test_simulate_passes_a_better_b_more_often_and_an_allowance_never_lowers_a_figure
    one, none = chances(), chances(allowance=0)
                ^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:354: in chances
    return score.simulate({**PLAN, **values}, runs)
           ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'simulate'
___________ test_trial_links_the_two_pairs_of_a_case_only_when_asked ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:381: in test_trial_links_the_two_pairs_of_a_case_only_when_asked
    assert all(same(1.0, True)) and not all(same(0.0, True)) and not all(same(1.0, False))
               ^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:377: in same
    rows = score.trial(random.Random(7), {**PLAN, "scenarios": {**SCENARIOS, "link": link}}, True, linked)
           ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'trial'
_________ test_simulate_takes_the_number_of_pairs_from_the_plan_values _________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:385: in test_simulate_takes_the_number_of_pairs_from_the_plan_values
    got = chances(200, scenarios=SURE, planned_pairs=4)  # n cannot reach 10
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:354: in chances
    return score.simulate({**PLAN, **values}, runs)
           ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'simulate'
_________________________ test_simulate_writes_nothing _________________________
/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:393: in test_simulate_writes_nothing
    chances(50)
/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:354: in chances
    return score.simulate({**PLAN, **values}, runs)
           ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'simulate'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_simulate_gives_the_same_figures_for_the_same_call
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_simulate_passes_a_sure_winner_always_and_a_token_loser_never
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_simulate_passes_a_better_b_more_often_and_an_allowance_never_lowers_a_figure
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_trial_links_the_two_pairs_of_a_case_only_when_asked
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_simulate_takes_the_number_of_pairs_from_the_plan_values
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_simulate_writes_nothing
6 failed, 145 passed in 88.87s (0:01:28)
