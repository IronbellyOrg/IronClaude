0ae4b56ab43c0c915b84ce62febca67dd48c377d
family: count-rule-targets
defect form: the count rule judges one target iteration and drops stories that have another.
command: grep -n "def count_rule" -A30 src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
before: one `target` from facts; moved keys removed from the count without a log line.
coupled sites: tests of the count rule in test_apply.py, apply-log.md lines.
family: apply-start-left-listing
defect form: a held-back story is listed only by plan-writes, never by apply.
command: grep -rn "start left" src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
before: no hit.
coupled sites: approved_run (log header), the held-back test.
family: eight-kinds-replay
defect form: the full-replay case lacks one kind of the eight.
command: grep -n "kinds ==" tests/skills/iteration_plan/test_apply.py
before: a set of seven kinds.
coupled sites: the assignee-remove ruling and the two-assignee world of the removal test.
after (count-rule-targets): count_rule groups the planned stories by target (the run's iteration, or the title of a move ruling) and logs each subtraction; tests: the moved story is counted in Iteration 5 and fails the rule when the board differs.
after (apply-start-left-listing): approved_run logs each plan-writes start_left line into apply-log.md; the held-back test asserts it.
after (eight-kinds-replay): test_a_full_replay_with_all_eight_kinds_exits_0_and_the_counts_add_up holds an assignee-remove ruling and asserts the eight kinds.
