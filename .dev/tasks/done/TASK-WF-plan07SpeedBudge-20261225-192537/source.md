# The speed budget test can fail, and the review-panel test is in its right folder

## In plain words

Background: Two small test faults. A test measures how long it takes to set up a temporary home folder and compares it with a budget of 2 seconds, but when the budget is exceeded it reports "expected failure" and never a failure, so it cannot catch a slowdown. And a test file about the review panel sits in the folder of the evaluation harness tests, where it does not belong. This is part 7 of seven of issue 1763.
What each answer does: No answer needed.
Risks: Low. The recorded setup time is about 0.0025 seconds against a budget of 2 seconds, so a slow machine is very unlikely to fail by accident.

Parent: issue 1763. Audit findings: C-1048, C-1537. Estimated size: about 1.5 hours (an estimate, not measured).
Full requirements: `.dev/brainstorms/20261225-053020-issue-1763-eval-harness/merged-requirements.md`, "Deliverable 7".

## What it delivers

1. C-1048: the `pytest.xfail` call in `tests/cli/eval/test_perf_home_setup.py` (lines 257-265) is removed, so the comparison with the budget decides. The opening text of the file is corrected.
2. C-1537: `tests/cli/eval/test_panel_slots.py` moves, unchanged, with `git mv` to `tests/cli/reflect/test_panel_slots.py`. Its entry in `tests/ci_support/timings.json` (line 644) is renamed and moved to its sorted place.

## Acceptance checks

- With a budget below zero, the speed test fails with an assertion error and not with an expected failure.
- Before the move, the pull request shows the search `git grep -n -F 'test_panel_slots' -- . ':!.dev' ':!.claude-audit'`, and every hit is updated.
- `uv run pytest tests/cli/reflect/test_panel_slots.py` passes the same number of tests as the file did before the move.
- `uv run pytest tests/cli/eval -q` and `make lint` pass. Only allowed files changed.
- The pull request has one line each for C-1048 and C-1537 and says "Refs" with this sub-issue's number.

## Tests that fail before the change

| Test and file | It asserts | Why it fails today |
|---|---|---|
| `test_exceeded_budget_is_a_failure`, `tests/cli/eval/test_perf_home_setup.py` | With a budget below zero and one round, the benchmark raises `AssertionError`; a raised expected failure counts as a failure of this test | `pytest.xfail` fires first |
| The moved file, `tests/cli/reflect/test_panel_slots.py` | The same number of tests passes as before the move | The file is not there |

## Needs first

Nothing to build it.

## Parallel or not

It may be built beside every other part; it shares no file with any of them. It merges after part 1.

## Revision 1

- Replaces package: TASK-WF-plan07SpeedBudge-20261225-191239 (archived under .dev/tasks/archive/TASK-WF-plan07SpeedBudge-20261225-191239/)
- Review report: .dev/reflect/pre-plan07SpeedBudge-20261225191616/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
