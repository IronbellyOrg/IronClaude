argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=264 of=267 truncated=no
raw: .dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/t2-red-20261226T052128Z-0f292de5.log sha256=0f292de5f25b2b730862e7096b9bbcb8d90c0b666889dc77e8edb2b16598643a bytes=20180 lines=267 redactions=0
@@ raw 4-267 sha256=34f472b6ea92c02407228ead51604e93ef2777622b1fe24116fe552aef020551
=================================== FAILURES ===================================
_ test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[10-8-True] __
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:253: in test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four
    got = rule(pairs_of(wins) + pairs_of(n - wins, wins, bt=10))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_ test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[10-7-False] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:253: in test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four
    got = rule(pairs_of(wins) + pairs_of(n - wins, wins, bt=10))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_ test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[24-17-True] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:253: in test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four
    got = rule(pairs_of(wins) + pairs_of(n - wins, wins, bt=10))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_ test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[24-16-False] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:253: in test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four
    got = rule(pairs_of(wins) + pairs_of(n - wins, wins, bt=10))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_ test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[9-9-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:253: in test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four
    got = rule(pairs_of(wins) + pairs_of(n - wins, wins, bt=10))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
______ test_a_pair_where_only_b_is_accepted_is_listed_and_is_never_a_win _______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:258: in test_a_pair_where_only_b_is_accepted_is_listed_and_is_never_a_win
    got = rule(pair(0, a=False, bt=1) + pairs_of(3, 1))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
____________ test_line_cut_line_takes_the_exact_median[sizes0-True] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:271: in test_line_cut_line_takes_the_exact_median
    assert rule(sized(*sizes))["lines"]["line_cut"]["met"] is met
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
___________ test_line_cut_line_takes_the_exact_median[sizes1-False] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:271: in test_line_cut_line_takes_the_exact_median
    assert rule(sized(*sizes))["lines"]["line_cut"]["met"] is met
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
___________ test_line_cut_line_takes_the_exact_median[sizes2-False] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:271: in test_line_cut_line_takes_the_exact_median
    assert rule(sized(*sizes))["lines"]["line_cut"]["met"] is met
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
____________ test_line_cut_line_takes_the_exact_median[sizes3-True] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:271: in test_line_cut_line_takes_the_exact_median
    assert rule(sized(*sizes))["lines"]["line_cut"]["met"] is met
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
___________ test_line_cut_line_takes_the_exact_median[sizes4-False] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:271: in test_line_cut_line_takes_the_exact_median
    assert rule(sized(*sizes))["lines"]["line_cut"]["met"] is met
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
______ test_token_line_compares_the_two_medians[a_tokens0-b_tokens0-True] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:280: in test_token_line_compares_the_two_medians
    assert rule(spent(a_tokens, b_tokens))["lines"]["tokens"]["met"] is met
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_____ test_token_line_compares_the_two_medians[a_tokens1-b_tokens1-False] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:280: in test_token_line_compares_the_two_medians
    assert rule(spent(a_tokens, b_tokens))["lines"]["tokens"]["met"] is met
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_____ test_token_line_compares_the_two_medians[a_tokens2-b_tokens2-False] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:280: in test_token_line_compares_the_two_medians
    assert rule(spent(a_tokens, b_tokens))["lines"]["tokens"]["met"] is met
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
______ test_acceptance_line_allows_the_planned_number_of_pairs[1-1-True] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:285: in test_acceptance_line_allows_the_planned_number_of_pairs
    got = rule(pairs_of(24 - behind) + pairs_of(behind, 24 - behind, b=False), allowance=allowance)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
______ test_acceptance_line_allows_the_planned_number_of_pairs[1-2-False] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:285: in test_acceptance_line_allows_the_planned_number_of_pairs
    got = rule(pairs_of(24 - behind) + pairs_of(behind, 24 - behind, b=False), allowance=allowance)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
______ test_acceptance_line_allows_the_planned_number_of_pairs[0-1-False] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:285: in test_acceptance_line_allows_the_planned_number_of_pairs
    got = rule(pairs_of(24 - behind) + pairs_of(behind, 24 - behind, b=False), allowance=allowance)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
______ test_acceptance_line_allows_the_planned_number_of_pairs[0-0-True] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:285: in test_acceptance_line_allows_the_planned_number_of_pairs
    got = rule(pairs_of(24 - behind) + pairs_of(behind, 24 - behind, b=False), allowance=allowance)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_________________ test_a_left_out_pair_counts_on_neither_side __________________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:291: in test_a_left_out_pair_counts_on_neither_side
    got = rule([line("P00/T1", "A"), *out(0), *pairs_of(2, 1)])
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_____________ test_more_than_three_left_out_pairs_give_no_verdict ______________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:297: in test_more_than_three_left_out_pairs_give_no_verdict
    assert rule(lines)["verdict"] == "incomplete" and can(lines) is True
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_________ test_a_valid_line_after_two_broken_ones_never_becomes_a_win __________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:304: in test_a_valid_line_after_two_broken_ones_never_becomes_a_win
    got = rule(pairs_of(16) + pairs_of(7, 16, bt=10) + late)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_________________ test_no_pass_before_every_planned_pair_is_in _________________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:310: in test_no_pass_before_every_planned_pair_is_in
    assert rule(pairs_of(24))["verdict"] == "PASS"
           ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
______ test_stop_when_the_share_is_out_of_reach_and_not_one_pair_earlier _______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:316: in test_stop_when_the_share_is_out_of_reach_and_not_one_pair_earlier
    assert can(seven) is True and rule(seven)["verdict"] == "incomplete"
           ^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:232: in can
    return score.reachable(lines, PLAN, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'reachable'
___________ test_stop_when_ten_both_accepted_pairs_are_out_of_reach ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:322: in test_stop_when_ten_both_accepted_pairs_are_out_of_reach
    assert can(pairs_of(14, a=False, b=False)) is True and can(pairs_of(15, a=False, b=False)) is False
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:232: in can
    return score.reachable(lines, PLAN, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'reachable'
___________________ test_stop_counts_a_left_out_pair_as_gone ___________________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:326: in test_stop_counts_a_left_out_pair_as_gone
    assert can(out(0) + pairs_of(6, 1, bt=10)) is True and can(out(0) + pairs_of(7, 1, bt=10)) is False
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:232: in can
    return score.reachable(lines, PLAN, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'reachable'
_____________ test_stop_reads_the_finished_side_of_a_half_run_pair _____________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:331: in test_stop_reads_the_finished_side_of_a_half_run_pair
    assert can(seven + [line("P04/T1", "A", accepted=False), *half]) is False
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:232: in can
    return score.reachable(lines, PLAN, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'reachable'
______ test_stop_knows_a_half_run_pair_with_nothing_added_by_a_cannot_win ______
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:337: in test_stop_knows_a_half_run_pair_with_nothing_added_by_a_cannot_win
    assert can(pairs_of(7, bt=10) + nothing) is False
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:232: in can
    return score.reachable(lines, PLAN, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'reachable'
_ test_every_pass_line_has_its_number_also_without_a_both_accepted_pair[lines0] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:343: in test_every_pass_line_has_its_number_also_without_a_both_accepted_pair
    got = rule(lines)["lines"]
          ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
_ test_every_pass_line_has_its_number_also_without_a_both_accepted_pair[lines1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:343: in test_every_pass_line_has_its_number_also_without_a_both_accepted_pair
    got = rule(lines)["lines"]
          ^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:228: in rule
    return score.pass_rule(lines, {**PLAN, **values}, CASES)
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pass_rule'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[10-8-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[10-7-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[24-17-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[24-16-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four[9-9-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_a_pair_where_only_b_is_accepted_is_listed_and_is_never_a_win
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_line_cut_line_takes_the_exact_median[sizes0-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_line_cut_line_takes_the_exact_median[sizes1-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_line_cut_line_takes_the_exact_median[sizes2-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_line_cut_line_takes_the_exact_median[sizes3-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_line_cut_line_takes_the_exact_median[sizes4-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_token_line_compares_the_two_medians[a_tokens0-b_tokens0-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_token_line_compares_the_two_medians[a_tokens1-b_tokens1-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_token_line_compares_the_two_medians[a_tokens2-b_tokens2-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_acceptance_line_allows_the_planned_number_of_pairs[1-1-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_acceptance_line_allows_the_planned_number_of_pairs[1-2-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_acceptance_line_allows_the_planned_number_of_pairs[0-1-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_acceptance_line_allows_the_planned_number_of_pairs[0-0-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_a_left_out_pair_counts_on_neither_side
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_more_than_three_left_out_pairs_give_no_verdict
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_a_valid_line_after_two_broken_ones_never_becomes_a_win
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_no_pass_before_every_planned_pair_is_in
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_stop_when_the_share_is_out_of_reach_and_not_one_pair_earlier
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_stop_when_ten_both_accepted_pairs_are_out_of_reach
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_stop_counts_a_left_out_pair_as_gone
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_stop_reads_the_finished_side_of_a_half_run_pair
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_stop_knows_a_half_run_pair_with_nothing_added_by_a_cannot_win
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_every_pass_line_has_its_number_also_without_a_both_accepted_pair[lines0]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_every_pass_line_has_its_number_also_without_a_both_accepted_pair[lines1]
29 failed, 116 passed in 197.18s (0:03:17)
