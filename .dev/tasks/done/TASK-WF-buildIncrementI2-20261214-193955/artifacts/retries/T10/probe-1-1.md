13c3bd3deac4109f6a4c35d1ef755f971c4de7f1
family: passing-order-test
defect form: the one test of the passing order approve, live, plan-writes, apply applies under a new approval instead of the first and does not check the plan bytes.
command: grep -n 'approve(planned, "A2")' tests/skills/iteration_plan/test_apply.py
before: 1 hit (test_a_live_read_made_after_the_plan_was_written_is_refused_as_stale)
coupled sites: the helper refused() and the `planned` fixture in the same file.
family: evidence-missing
defect form: an acceptance criterion names a run whose log is not saved in artifacts.
command: ls .dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-193955/artifacts/t10-*.log
before: t10-lint.log t10-test.log (no protocol log)
coupled sites: the notes file of the task (the cases of the protocol test that Task 23 updates).
after (passing-order-test): grep -n 'approve(planned, "A2")' test_apply.py -> no hit; the passing-order test applies under A1 after live and plan-writes and checks the bytes.
after (evidence-missing): artifacts/t10-protocol.log holds the run of tests/skills/test_iteration_plan_protocol.py (72 passed, no case waits for Task 23).
