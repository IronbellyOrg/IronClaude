# Task 2: the stage-planner test fails on the base code

- Base revision: `375511979e5648a9e61cb0c21b96c771ff888900`. The planner files (`vcs.py`,
  `vcs_plan.py`, `vcs_rules.py`) had no local changes when the test ran.
- Test: `tests/vcs/test_stage_plan_bulky_evidence.py`.
- Command, which runs the test as if it had no expected-failure mark:
  `uv run pytest tests/vcs/test_stage_plan_bulky_evidence.py --runxfail -p no:cacheprovider -q --tb=line`
- Outcome: 4 of 4 cases failed. The planner accepted the bulky file where a refusal was wanted:
  `assert ('ok', None) == ('refused', 'bulky-evidence')`.

The four cases are a 400 KiB log and a 5,000-line saved prompt, each staged and then planned
both with the path named and with no path.

With the strict expected-failure mark in place the whole `tests/vcs` folder gave
961 passed, 14 skipped, 4 expected failures.
