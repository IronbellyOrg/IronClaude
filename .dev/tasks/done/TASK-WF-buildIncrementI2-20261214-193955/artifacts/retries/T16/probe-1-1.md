56f659582efd1c5be5517fbbeedeaec51abe43c0
family: vacuous-neutralise-test
defect form: a test whose name claims a property of the output never drives the code that makes it.
command: grep -n "unneutralised" -A12 tests/skills/iteration_plan/test_ready_check.py
before: the run uses `without approved`, so check() never reads _start_left_reasons.
coupled sites: the held-back world (open blocker) used by the start-left tests; readycheck.check branches.
after (vacuous-neutralise-test): the test now runs on the held-back world, patches the reason line that check() reads, and fails when render.untrusted_title is taken off that line (checked by hand).
