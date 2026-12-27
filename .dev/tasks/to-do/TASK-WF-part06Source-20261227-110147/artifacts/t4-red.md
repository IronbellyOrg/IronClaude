argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=104 of=105 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t4-red-20261227T114410Z-04048f15.log sha256=04048f151958b9ece3a96ae4cb99e433f4d8f3fac774e1eafa8c59a664ff852d bytes=7967 lines=105 redactions=0
@@ raw 2-105 sha256=f1a0e0438efad2559ca4b31652be976519e621650bd3129d63b4d9f39872c1e0
=================================== FAILURES ===================================
_______ test_a_finding_counts_only_where_its_quote_stands[at its place] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:480: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:471: in judged
    return score.judge("c0de", bench[0], bench[1], JUDGE)
           ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'judge'
_____ test_a_finding_counts_only_where_its_quote_stands[not at that line] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:480: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:471: in judged
    return score.judge("c0de", bench[0], bench[1], JUDGE)
           ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'judge'
_______ test_a_finding_counts_only_where_its_quote_stands[no such file] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:480: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:471: in judged
    return score.judge("c0de", bench[0], bench[1], JUDGE)
           ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'judge'
______ test_a_finding_counts_only_where_its_quote_stands[absent, quoted] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:480: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:471: in judged
    return score.judge("c0de", bench[0], bench[1], JUDGE)
           ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'judge'
___ test_a_finding_counts_only_where_its_quote_stands[absent, changed quote] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:480: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:471: in judged
    return score.judge("c0de", bench[0], bench[1], JUDGE)
           ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'judge'
________ test_a_finding_counts_only_where_its_quote_stands[a step out] _________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:480: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:471: in judged
    return score.judge("c0de", bench[0], bench[1], JUDGE)
           ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'judge'
_ test_the_judge_reads_the_code_the_task_and_the_change_and_nothing_of_the_old_run _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:491: in test_the_judge_reads_the_code_the_task_and_the_change_and_nothing_of_the_old_run
    got = judged(bench)
          ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:471: in judged
    return score.judge("c0de", bench[0], bench[1], JUDGE)
           ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'judge'
_ test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[no verdict] __
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:507: in test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises
    with pytest.raises(score.JudgeFailed):
                       ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'JudgeFailed'
_ test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[fail without a finding] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:507: in test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises
    with pytest.raises(score.JudgeFailed):
                       ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'JudgeFailed'
_ test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[an unreadable finding] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:507: in test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises
    with pytest.raises(score.JudgeFailed):
                       ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'JudgeFailed'
_ test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[a broken call] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:507: in test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises
    with pytest.raises(score.JudgeFailed):
                       ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'JudgeFailed'
__________ test_a_case_with_no_delivered_list_raises_before_any_call ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:516: in test_a_case_with_no_delivered_list_raises_before_any_call
    judged(bench)
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:471: in judged
    return score.judge("c0de", bench[0], bench[1], JUDGE)
           ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'judge'
____________________ test_each_try_is_told_before_it_starts ____________________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:523: in test_each_try_is_told_before_it_starts
    score.judge("c0de", bench[0], bench[1], JUDGE, before=lambda: told.append(len(bench[1]["prompts"])))
    ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'judge'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[at its place]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[not at that line]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[no such file]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[absent, quoted]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[absent, changed quote]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[a step out]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_judge_reads_the_code_the_task_and_the_change_and_nothing_of_the_old_run
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[no verdict]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[fail without a finding]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[an unreadable finding]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[a broken call]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_with_no_delivered_list_raises_before_any_call
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_each_try_is_told_before_it_starts
13 failed, 51 passed, 1 skipped in 8.86s
