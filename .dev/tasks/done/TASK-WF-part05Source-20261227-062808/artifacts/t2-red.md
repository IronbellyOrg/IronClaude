argv: uv run pytest -p no:cacheprovider .dev/eval-workspaces/exp-subtract-first/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=118 of=125 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261227-062808/t2-red-20261227T063710Z-b542f743.log sha256=b542f7431d121b4258eb7bd989a86f208b1b27ccf7642b5c507dbfcd347480d7 bytes=9862 lines=125 redactions=0
@@ raw 8-125 sha256=7613c631a9eb42c2bd0f4153769371f43f819ddd130a975d0c3406e9d925085c
=================================== FAILURES ===================================
___ test_the_reviewer_reads_the_executors_folder_once_after_the_executor[A] ____
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:32: in test_the_reviewer_reads_the_executors_folder_once_after_the_executor
    assert models.roles[-2:] == [["executor"], ["reviewer"]] and got["state"] == "valid"
E   AssertionError: assert ([['adviser_a'... ['executor']] == [['executor'], ['reviewer']]
E     
E     At index 0 diff: ['adviser_a', 'adviser_b'] != ['executor']
E     Use -v to get more diff)
___ test_the_reviewer_reads_the_executors_folder_once_after_the_executor[B] ____
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:32: in test_the_reviewer_reads_the_executors_folder_once_after_the_executor
    assert models.roles[-2:] == [["executor"], ["reviewer"]] and got["state"] == "valid"
E   AssertionError: assert ([['adviser_a'... ['executor']] == [['executor'], ['reviewer']]
E     
E     At index 0 diff: ['adviser_a', 'adviser_b'] != ['executor']
E     Use -v to get more diff)
___ test_the_reviewers_prompt_is_the_same_on_both_sides_and_holds_no_rulings ___
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:40: in test_the_reviewers_prompt_is_the_same_on_both_sides_and_holds_no_rulings
    a, b = (calls(side(made, monkeypatch, which, code=code)[1], "reviewer")[0]["prompt"]
    ^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:40: in <genexpr>
    a, b = (calls(side(made, monkeypatch, which, code=code)[1], "reviewer")[0]["prompt"]
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
_________________ test_a_broken_reviewer_call_breaks_the_side __________________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:48: in test_a_broken_reviewer_call_breaks_the_side
    assert (got["state"], got["reason"]) == ("broken", "gateway: gone")
E   AssertionError: assert ('valid', '') == ('broken', 'gateway: gone')
E     
E     At index 0 diff: 'valid' != 'broken'
E     Use -v to get more diff
_____ test_a_review_outside_the_repair_limit_gives_a_reason[six families] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
______ test_a_review_outside_the_repair_limit_gives_a_reason[three files] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
_________ test_a_review_outside_the_repair_limit_gives_a_reason[no at] _________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
_______ test_a_review_outside_the_repair_limit_gives_a_reason[absolute] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
_______ test_a_review_outside_the_repair_limit_gives_a_reason[list mark] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
________ test_a_review_outside_the_repair_limit_gives_a_reason[same id] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
______ test_a_review_outside_the_repair_limit_gives_a_reason[no verdict] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
_________ test_a_review_outside_the_repair_limit_gives_a_reason[both] __________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
_______ test_a_review_outside_the_repair_limit_gives_a_reason[pass with] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
_____ test_a_review_outside_the_repair_limit_gives_a_reason[fail without] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:65: in test_a_review_outside_the_repair_limit_gives_a_reason
    assert sides.repairable(answer)[1]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
_ test_five_families_in_two_files_are_within_the_limit_and_a_pass_has_nothing_to_repair _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:70: in test_five_families_in_two_files_are_within_the_limit_and_a_pass_has_nothing_to_repair
    assert sides.repairable(failed(*lines)) == (lines, "")
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'repairable'
_ test_a_failed_review_outside_the_limit_saves_its_reason_and_leaves_the_result_open[A] _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:78: in test_a_failed_review_outside_the_limit_saves_its_reason_and_leaves_the_result_open
    assert models.roles[-1] == ["reviewer"] and (saved(made) / "review-3.md").read_text() == "the change is fine"
E   AssertionError: assert (['executor'] == ['reviewer']
E     
E     At index 0 diff: 'executor' != 'reviewer'
E     Use -v to get more diff)
_ test_a_failed_review_outside_the_limit_saves_its_reason_and_leaves_the_result_open[B] _
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:78: in test_a_failed_review_outside_the_limit_saves_its_reason_and_leaves_the_result_open
    assert models.roles[-1] == ["reviewer"] and (saved(made) / "review-3.md").read_text() == "the change is fine"
E   AssertionError: assert (['executor'] == ['reviewer']
E     
E     At index 0 diff: 'executor' != 'reviewer'
E     Use -v to get more diff)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_the_reviewer_reads_the_executors_folder_once_after_the_executor[A]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_the_reviewer_reads_the_executors_folder_once_after_the_executor[B]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_the_reviewers_prompt_is_the_same_on_both_sides_and_holds_no_rulings
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_broken_reviewer_call_breaks_the_side
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[six families]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[three files]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[no at]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[absolute]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[list mark]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[same id]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[no verdict]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[both]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[pass with]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_review_outside_the_repair_limit_gives_a_reason[fail without]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_five_families_in_two_files_are_within_the_limit_and_a_pass_has_nothing_to_repair
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_failed_review_outside_the_limit_saves_its_reason_and_leaves_the_result_open[A]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_failed_review_outside_the_limit_saves_its_reason_and_leaves_the_result_open[B]
17 failed, 460 passed in 59.91s
