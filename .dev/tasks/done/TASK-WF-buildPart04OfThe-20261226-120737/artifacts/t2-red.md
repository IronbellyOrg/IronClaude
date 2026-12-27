argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=104 of=105 truncated=no
raw: .dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/t2-red-20261226T221945Z-9d6c5361.log sha256=9d6c53610e392394d3937f8baeadddc56c23e0a847ef4722b5ed0aa133353e7b bytes=9068 lines=105 redactions=0
@@ raw 2-105 sha256=983a37c59bb01d4455bc65be3bb473f49d4d6e865e912a712f0a3ac06589b41c
=================================== FAILURES ===================================
_____ test_the_two_sides_get_the_same_prompts_apart_from_the_rulings_block _____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:99: in test_the_two_sides_get_the_same_prompts_apart_from_the_rulings_block
    for a, b in zip(filled([]), filled(RULINGS)):
                    ^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:88: in filled
    guard, block = InputGuard(), sides.rulings_block(rulings)
                                 ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'rulings_block'
___ test_the_rulings_block_has_one_fixed_shape_and_is_empty_without_rulings ____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:106: in test_the_rulings_block_has_one_fixed_shape_and_is_empty_without_rulings
    lines = sides.rulings_block(RULINGS).split("\n")
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'rulings_block'
_____ test_the_helper_prompt_holds_the_goal_the_blocks_and_the_answer_form _____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:114: in test_the_helper_prompt_holds_the_goal_the_blocks_and_the_answer_form
    text = sides.prompt("helper", InputGuard(), **parts, old_text="The old text is in `.replay/attempt-2.md`.")
           ^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'prompt'
_______ test_a_mark_without_a_part_and_a_part_without_a_mark_are_refused _______
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:124: in test_a_mark_without_a_part_and_a_part_without_a_mark_are_refused
    sides.prompt("executor", InputGuard())
    ^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'prompt'
___________ test_the_passages_equal_the_cited_lines_of_todays_rules ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:132: in test_the_passages_equal_the_cited_lines_of_todays_rules
    first, gap, body = (run.HERE / "frozen/passages" / name).read_text().split("\n", 2)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1058: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1044: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/frozen/passages/retry-advice.md'
_ test_no_prompt_or_passage_names_a_model_this_checkout_a_side_or_the_experiment _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:141: in test_no_prompt_or_passage_names_a_model_this_checkout_a_side_or_the_experiment
    assert [p.name for p in files] == ["adviser.md", "brief.md", "executor.md", "helper.md", *PASSAGES]
E   AssertionError: assert [] == ['adviser.md'...try-brief.md']
E     
E     Right contains 6 more items, first extra item: 'adviser.md'
E     Use -v to get more diff
_ test_criteria_are_numbered_by_position[Acceptance criteria:\n- one\n- two\n- three-3] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:156: in test_criteria_are_numbered_by_position
    assert sides.criteria_ids(text) == [f"C{k}" for k in range(1, count + 1)]
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'criteria_ids'
_ test_criteria_are_numbered_by_position[Acceptance criteria:\nT2.AC1: one\nT2.AC2: two\nT2.AC3: three-3] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:156: in test_criteria_are_numbered_by_position
    assert sides.criteria_ids(text) == [f"C{k}" for k in range(1, count + 1)]
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'criteria_ids'
_ test_criteria_are_numbered_by_position[Acceptance criteria:\nT1.AC1 - one\nT1.AC2 - two-2] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:156: in test_criteria_are_numbered_by_position
    assert sides.criteria_ids(text) == [f"C{k}" for k in range(1, count + 1)]
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'criteria_ids'
_ test_criteria_are_numbered_by_position[Acceptance criteria:\n- one\n  more of one\n  - a part of one\n* two-2] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:156: in test_criteria_are_numbered_by_position
    assert sides.criteria_ids(text) == [f"C{k}" for k in range(1, count + 1)]
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'criteria_ids'
_ test_criteria_are_numbered_by_position[Acceptance criteria:\n- one\nThe four bullets are T10.AC1 to T10.AC4, in order\n- two-2] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:156: in test_criteria_are_numbered_by_position
    assert sides.criteria_ids(text) == [f"C{k}" for k in range(1, count + 1)]
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'criteria_ids'
__________________ test_a_text_without_a_criterion_is_refused __________________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:161: in test_a_text_without_a_criterion_is_refused
    sides.criteria_ids("Acceptance criteria:\nThe result is good.\n  - indented only")
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'criteria_ids'
_______ test_every_real_case_in_this_checkout_has_at_least_one_criterion _______
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:173: in test_every_real_case_in_this_checkout_has_at_least_one_criterion
    counts = real_criteria()
             ^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:169: in real_criteria
    return {c: len(sides.criteria_ids(past.inputs(drawn["cases"][c])["criteria"])) for c in here}
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:169: in <dictcomp>
    return {c: len(sides.criteria_ids(past.inputs(drawn["cases"][c])["criteria"])) for c in here}
                   ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'criteria_ids'
_______________ test_the_goal_of_a_case_is_three_labelled_lines ________________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:183: in test_the_goal_of_a_case_is_three_labelled_lines
    assert sides.goal(tmp_path, "PKG/T1", InputGuard()) == "Goal: g\nWhy it matters: w\nNot a goal: n"
           ^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'goal'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_two_sides_get_the_same_prompts_apart_from_the_rulings_block
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_rulings_block_has_one_fixed_shape_and_is_empty_without_rulings
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_helper_prompt_holds_the_goal_the_blocks_and_the_answer_form
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_mark_without_a_part_and_a_part_without_a_mark_are_refused
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_passages_equal_the_cited_lines_of_todays_rules
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_no_prompt_or_passage_names_a_model_this_checkout_a_side_or_the_experiment
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_criteria_are_numbered_by_position[Acceptance criteria:\n- one\n- two\n- three-3]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_criteria_are_numbered_by_position[Acceptance criteria:\nT2.AC1: one\nT2.AC2: two\nT2.AC3: three-3]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_criteria_are_numbered_by_position[Acceptance criteria:\nT1.AC1 - one\nT1.AC2 - two-2]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_criteria_are_numbered_by_position[Acceptance criteria:\n- one\n  more of one\n  - a part of one\n* two-2]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_criteria_are_numbered_by_position[Acceptance criteria:\n- one\nThe four bullets are T10.AC1 to T10.AC4, in order\n- two-2]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_text_without_a_criterion_is_refused
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_every_real_case_in_this_checkout_has_at_least_one_criterion
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_goal_of_a_case_is_three_labelled_lines
14 failed, 15 passed in 1.74s
