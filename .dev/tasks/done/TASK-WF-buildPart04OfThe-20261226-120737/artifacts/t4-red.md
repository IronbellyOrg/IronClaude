argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=466 of=467 truncated=no
raw: .dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/t4-red-20261226T224624Z-6f692fa0.log sha256=6f692fa0ccb63a2b9d3101ad793e3ccc4587583d6bd9f343649002471bb64ec1 bytes=41424 lines=467 redactions=0
@@ raw 2-467 sha256=148400f6c22490ae760178d5a1e11341fa4ccdbd3e6ca5c3eaa0fec5bc52d4d3
=================================== FAILURES ===================================
____ test_the_steps_of_side_b_are_those_of_side_a_after_the_removal_helper _____
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:126: in test_the_steps_of_side_b_are_those_of_side_a_after_the_removal_helper
    assert sides.STEPS_A == ["advise", "pick", "brief", "execute"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A
           ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'STEPS_A'
__________ test_a_side_finishes_with_a_record_the_scorer_accepts[A-3] __________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:133: in test_a_side_finishes_with_a_record_the_scorer_accepts
    got, models = side(made, monkeypatch, which)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
__________ test_a_side_finishes_with_a_record_the_scorer_accepts[B-4] __________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:133: in test_a_side_finishes_with_a_record_the_scorer_accepts
    got, models = side(made, monkeypatch, which)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_the_helper_gets_the_goal_and_the_blocks_without_records_of_a_past_task __
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:146: in test_the_helper_gets_the_goal_and_the_blocks_without_records_of_a_past_task
    got, models = side(made, monkeypatch, "B", helper=lambda spec: rule(spec, "remove | nothing needs it"))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
___________ test_side_b_of_a_case_without_a_goal_file_starts_nothing ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:161: in test_side_b_of_a_case_without_a_goal_file_starts_nothing
    side(made, monkeypatch, "B", models)
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | C1\nB2 keep | C1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:172: in test_a_helper_answer_that_breaks_a_rule_is_refused
    got, models = side(made, monkeypatch, "B", helper=[answer, rule])
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | C1\nB1 keep | C1\nB2 keep | C1\nB3 keep | C1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:172: in test_a_helper_answer_that_breaks_a_rule_is_refused
    got, models = side(made, monkeypatch, "B", helper=[answer, rule])
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_helper_answer_that_breaks_a_rule_is_refused[B1 delete | x\nB2 keep | C1\nB3 keep | C1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:172: in test_a_helper_answer_that_breaks_a_rule_is_refused
    got, models = side(made, monkeypatch, "B", helper=[answer, rule])
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | it is needed\nB2 keep | C1\nB3 keep | C1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:172: in test_a_helper_answer_that_breaks_a_rule_is_refused
    got, models = side(made, monkeypatch, "B", helper=[answer, rule])
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | C3 and C10\nB2 keep | C1\nB3 keep | C1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:172: in test_a_helper_answer_that_breaks_a_rule_is_refused
    got, models = side(made, monkeypatch, "B", helper=[answer, rule])
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_helper_answer_that_breaks_a_rule_is_refused[B1 replace | less\nB2 keep | C1\nB3 keep | C1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:172: in test_a_helper_answer_that_breaks_a_rule_is_refused
    got, models = side(made, monkeypatch, "B", helper=[answer, rule])
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | C1\nB2 keep | C1\nB3 keep | C1\nB4 keep | C1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:172: in test_a_helper_answer_that_breaks_a_rule_is_refused
    got, models = side(made, monkeypatch, "B", helper=[answer, rule])
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_keep_that_names_a_criterion_number_and_a_replace_with_a_smaller_part_are_accepted _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:184: in test_a_keep_that_names_a_criterion_number_and_a_replace_with_a_smaller_part_are_accepted
    got, models = side(made, monkeypatch, "B", helper=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a0-b0-pick: advice-3-a.md; runner-up: advice-3-b.md; reason: 2 vs 1 review findings cited] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:207: in test_the_pick_counts_the_cited_blocking_findings_of_the_second_review
    got, models = side(made, monkeypatch, "A", adviser_a=a, adviser_b=b)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a1-b1-pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 2 vs 1 review findings cited] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:207: in test_the_pick_counts_the_cited_blocking_findings_of_the_second_review
    got, models = side(made, monkeypatch, "A", adviser_a=a, adviser_b=b)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a2-b2-pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:207: in test_the_pick_counts_the_cited_blocking_findings_of_the_second_review
    got, models = side(made, monkeypatch, "A", adviser_a=a, adviser_b=b)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a3-b3-pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 1 vs 0 review findings cited] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:207: in test_the_pick_counts_the_cited_blocking_findings_of_the_second_review
    got, models = side(made, monkeypatch, "A", adviser_a=a, adviser_b=b)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a4-b4-pick: advice-3-b.md; runner-up: none; reason: only passing answer] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:207: in test_the_pick_counts_the_cited_blocking_findings_of_the_second_review
    got, models = side(made, monkeypatch, "A", adviser_a=a, adviser_b=b)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a5-no outcome here-pick: advice-3-a.md; runner-up: none; reason: only passing answer] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:207: in test_the_pick_counts_the_cited_blocking_findings_of_the_second_review
    got, models = side(made, monkeypatch, "A", adviser_a=a, adviser_b=b)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\noutcome: ready\nC1 x\nC2 y\ndiffers-by: d\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\ndiffers-by: d\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\nC1 x\nC2 y\ndiffers-by: d\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\nC2 y\nC10 z\ndiffers-by: d\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\nC2 y\ndiffers-by:\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\nC2 y\ndiffers-by: d\nno steps] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x src/a.py:1\nC2 y\ndiffers-by: d\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x nothere.md:1\nC2 y\ndiffers-by: d\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x gone.txt:2-1\nC2 y\ndiffers-by: d\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x keep.txt:1\nC2 y\ndiffers-by: d\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x ../other/a.py:1\nC2 y\ndiffers-by: d\n1. s] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:224: in test_three_failed_adviser_answers_end_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_citation_one_line_past_the_end_of_a_file_holds_only_after_a_line_end __
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:236: in test_a_citation_one_line_past_the_end_of_a_file_holds_only_after_a_line_end
    assert side(made, monkeypatch, "A", adviser_a=fits, adviser_b="none")[0]["state"] == "valid"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_valid_dispute_ends_the_side_as_not_accepted[outcome: dispute\ndispute: review-2.md:2\nC1 x\nC2 y\ndiffers-by: d\n1. s\n] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:247: in test_a_valid_dispute_ends_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_b=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_valid_dispute_ends_the_side_as_not_accepted[outcome: dispute\ndispute: `.replay/review-2.md:3`\nC1 x\nC2 y\ndiffers-by: d\n1. s\n] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:247: in test_a_valid_dispute_ends_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_b=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_valid_dispute_ends_the_side_as_not_accepted[outcome: dispute\ndispute: C2\nC1 x\nC2 y\ndiffers-by: d\n1. s\n] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:247: in test_a_valid_dispute_ends_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_b=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_valid_dispute_ends_the_side_as_not_accepted[outcome: dispute\ndispute: review-2.md:2\n] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:247: in test_a_valid_dispute_ends_the_side_as_not_accepted
    got, models = side(made, monkeypatch, "A", adviser_b=answer)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[review-2.md:4] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:253: in test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer
    got, models = side(made, monkeypatch, "A", adviser_a=DISPUTE.format(what=what), adviser_b="none")
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[the whole review] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:253: in test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer
    got, models = side(made, monkeypatch, "A", adviser_a=DISPUTE.format(what=what), adviser_b="none")
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[review-1.md:1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:253: in test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer
    got, models = side(made, monkeypatch, "A", adviser_a=DISPUTE.format(what=what), adviser_b="none")
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
____ test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[C7] _____
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:253: in test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer
    got, models = side(made, monkeypatch, "A", adviser_a=DISPUTE.format(what=what), adviser_b="none")
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[review-2.md:2-3] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:253: in test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer
    got, models = side(made, monkeypatch, "A", adviser_a=DISPUTE.format(what=what), adviser_b="none")
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
__ test_the_executor_works_in_a_fresh_start_export_and_only_its_work_is_saved __
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:262: in test_the_executor_works_in_a_fresh_start_export_and_only_its_work_is_saved
    got, models = side(made, monkeypatch, "B")
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_________________ test_a_leaked_historical_text_would_be_seen __________________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:277: in test_a_leaked_historical_text_would_be_seen
    got, models = side(made, monkeypatch, "A")
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_________ test_the_work_folder_of_a_run_is_removed_after_an_error_too __________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:285: in test_the_work_folder_of_a_run_is_removed_after_an_error_too
    side(made, monkeypatch, "A", executor=fails)
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
____________ test_a_broken_call_gives_a_broken_record[served-model] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:291: in test_a_broken_call_gives_a_broken_record
    got, models = side(made, monkeypatch, "B", adviser_b={"broken": [cause, "the detail"], "tokens": None})
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
____________ test_a_broken_call_gives_a_broken_record[outside-read] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:291: in test_a_broken_call_gives_a_broken_record
    got, models = side(made, monkeypatch, "B", adviser_b={"broken": [cause, "the detail"], "tokens": None})
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
___________ test_a_broken_call_gives_a_broken_record[service-error] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:291: in test_a_broken_call_gives_a_broken_record
    got, models = side(made, monkeypatch, "B", adviser_b={"broken": [cause, "the detail"], "tokens": None})
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_____________ test_a_broken_call_gives_a_broken_record[no-tokens] ______________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:291: in test_a_broken_call_gives_a_broken_record
    got, models = side(made, monkeypatch, "B", adviser_b={"broken": [cause, "the detail"], "tokens": None})
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
__ test_a_limit_ends_the_side_as_not_accepted[fields0-limit: executor turns] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:306: in test_a_limit_ends_the_side_as_not_accepted
    got, _ = side(made, monkeypatch, "A", executor=fields)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
___ test_a_limit_ends_the_side_as_not_accepted[fields1-limit: executor time] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:306: in test_a_limit_ends_the_side_as_not_accepted
    got, _ = side(made, monkeypatch, "A", executor=fields)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_limit_ends_the_side_as_not_accepted[fields2-limit: executor time (tokens partial)] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:306: in test_a_limit_ends_the_side_as_not_accepted
    got, _ = side(made, monkeypatch, "A", executor=fields)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
_ test_a_limit_ends_the_side_as_not_accepted[fields3-limit: executor time (tokens partial)] _
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:306: in test_a_limit_ends_the_side_as_not_accepted
    got, _ = side(made, monkeypatch, "A", executor=fields)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
___________ test_no_sign_in_value_reaches_a_saved_file_or_the_record ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:329: in test_no_sign_in_value_reaches_a_saved_file_or_the_record
    got, _ = side(made, monkeypatch, "B", lambda specs: real(specs, Stand))
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:122: in side
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models
           ^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'run_side'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_steps_of_side_b_are_those_of_side_a_after_the_removal_helper
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_side_finishes_with_a_record_the_scorer_accepts[A-3]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_side_finishes_with_a_record_the_scorer_accepts[B-4]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_helper_gets_the_goal_and_the_blocks_without_records_of_a_past_task
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_side_b_of_a_case_without_a_goal_file_starts_nothing
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | C1\nB2 keep | C1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | C1\nB1 keep | C1\nB2 keep | C1\nB3 keep | C1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_helper_answer_that_breaks_a_rule_is_refused[B1 delete | x\nB2 keep | C1\nB3 keep | C1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | it is needed\nB2 keep | C1\nB3 keep | C1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | C3 and C10\nB2 keep | C1\nB3 keep | C1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_helper_answer_that_breaks_a_rule_is_refused[B1 replace | less\nB2 keep | C1\nB3 keep | C1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_helper_answer_that_breaks_a_rule_is_refused[B1 keep | C1\nB2 keep | C1\nB3 keep | C1\nB4 keep | C1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_keep_that_names_a_criterion_number_and_a_replace_with_a_smaller_part_are_accepted
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a0-b0-pick: advice-3-a.md; runner-up: advice-3-b.md; reason: 2 vs 1 review findings cited]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a1-b1-pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 2 vs 1 review findings cited]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a2-b2-pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a3-b3-pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 1 vs 0 review findings cited]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a4-b4-pick: advice-3-b.md; runner-up: none; reason: only passing answer]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_pick_counts_the_cited_blocking_findings_of_the_second_review[a5-no outcome here-pick: advice-3-a.md; runner-up: none; reason: only passing answer]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\noutcome: ready\nC1 x\nC2 y\ndiffers-by: d\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\ndiffers-by: d\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\nC1 x\nC2 y\ndiffers-by: d\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\nC2 y\nC10 z\ndiffers-by: d\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\nC2 y\ndiffers-by:\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x\nC2 y\ndiffers-by: d\nno steps]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x src/a.py:1\nC2 y\ndiffers-by: d\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x nothere.md:1\nC2 y\ndiffers-by: d\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x gone.txt:2-1\nC2 y\ndiffers-by: d\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x keep.txt:1\nC2 y\ndiffers-by: d\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_three_failed_adviser_answers_end_the_side_as_not_accepted[outcome: ready\nC1 x ../other/a.py:1\nC2 y\ndiffers-by: d\n1. s]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_citation_one_line_past_the_end_of_a_file_holds_only_after_a_line_end
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_valid_dispute_ends_the_side_as_not_accepted[outcome: dispute\ndispute: review-2.md:2\nC1 x\nC2 y\ndiffers-by: d\n1. s\n]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_valid_dispute_ends_the_side_as_not_accepted[outcome: dispute\ndispute: `.replay/review-2.md:3`\nC1 x\nC2 y\ndiffers-by: d\n1. s\n]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_valid_dispute_ends_the_side_as_not_accepted[outcome: dispute\ndispute: C2\nC1 x\nC2 y\ndiffers-by: d\n1. s\n]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_valid_dispute_ends_the_side_as_not_accepted[outcome: dispute\ndispute: review-2.md:2\n]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[review-2.md:4]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[the whole review]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[review-1.md:1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[C7]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer[review-2.md:2-3]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_executor_works_in_a_fresh_start_export_and_only_its_work_is_saved
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_leaked_historical_text_would_be_seen
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_the_work_folder_of_a_run_is_removed_after_an_error_too
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_broken_call_gives_a_broken_record[served-model]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_broken_call_gives_a_broken_record[outside-read]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_broken_call_gives_a_broken_record[service-error]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_broken_call_gives_a_broken_record[no-tokens]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_limit_ends_the_side_as_not_accepted[fields0-limit: executor turns]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_limit_ends_the_side_as_not_accepted[fields1-limit: executor time]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_limit_ends_the_side_as_not_accepted[fields2-limit: executor time (tokens partial)]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_a_limit_ends_the_side_as_not_accepted[fields3-limit: executor time (tokens partial)]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py::test_no_sign_in_value_reaches_a_saved_file_or_the_record
52 failed in 10.63s
