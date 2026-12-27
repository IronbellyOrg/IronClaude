argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=26 of=27 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/t5-red-2-20261227T080145Z-2e58d095.log sha256=2e58d09514963d8a3e8599beca6ee22d4a74b51d10a368e3f4a72f503e344739 bytes=2112 lines=27 redactions=0
@@ raw 2-27 sha256=b5e7bb45dd1f32eabb1e069e9f9c02ef43d4ee860151502e8f4a94fb83b1762b
=================================== FAILURES ===================================
_ test_a_kept_line_out_of_form_is_asked_again_and_never_read_shorter[text between path and wrong] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py:134: in test_a_kept_line_out_of_form_is_asked_again_and_never_read_shorter
    assert parse_disprove(reply, ["F1.1"]).error == ERRORS[0]
E   assert None == 'finding-no-answers'
E    +  where None = Review(error=None, marks=[], findings=[{'id': 'F1.1', 'ruling': 'kept', 'trigger': 'a" path=a.py:2 (the loop) wrong="w', 'path': None, 'wrong': None}]).error
E    +    where Review(error=None, marks=[], findings=[{'id': 'F1.1', 'ruling': 'kept', 'trigger': 'a" path=a.py:2 (the loop) wrong="w', 'path': None, 'wrong': None}]) = parse_disprove('F1.1 kept trigger="a" path=a.py:2 (the loop) wrong="w"', ['F1.1'])
______________ test_marks_around_a_path_are_accepted[a bold path] ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py:143: in test_marks_around_a_path_are_accepted
    assert ruled(reply) == "kept"
E   AssertionError: assert 'unproven' == 'kept'
E     
E     - kept
E     + unproven
______ test_marks_around_a_path_are_accepted[code marks around the pairs] ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py:143: in test_marks_around_a_path_are_accepted
    assert ruled(reply) == "kept"
E   AssertionError: assert 'unproven' == 'kept'
E     
E     - kept
E     + unproven
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py::test_a_kept_line_out_of_form_is_asked_again_and_never_read_shorter[text between path and wrong]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py::test_marks_around_a_path_are_accepted[a bold path]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py::test_marks_around_a_path_are_accepted[code marks around the pairs]
3 failed, 39 passed in 1.28s
