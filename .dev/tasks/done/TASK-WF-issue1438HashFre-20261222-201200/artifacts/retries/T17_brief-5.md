pick: refactor of advice-4-b.md; runner-up: none; reason: escalation 3
## Task 17: Cover the reflect, workflow and Decide consumers of the review engine

Acceptance criteria:
T17.AC1: The new tests in `tests/review/test_review_cross_caller.py` and `tests/review/test_review_panel_reflect_profile.py` cover the document review loop, reflect default Tier 2, workflow plan review (through the reflect call) and the Decide templates, and each fails if its consumer's resolution changes or a same-family grader is returned.
T17.AC2: `uv run pytest tests/review -v` passes with no pinned fixture edited, and `git diff --stat` shows no change under `src/superclaude/cli/review/decide/`.

Steps:
1. Start from the fourth attempt's two test files (attempt-4.diff), keeping what the reviews showed works: the assert that replaces the skip, each command checked as written, every review kind, executor class, shell and run id, the exact grader checker, the anthropic-only stand-in test and the reflect profile test (attempt-4.diff:152).
2. Add one new fixture file, tests/review/fixtures/consumer-resolutions.json, holding the complete printed resolution of every successful form: the loop (both kinds, every run id, both environments), reflect (every executor class and run id, as written and with --env gateway), and Decide (every template and option set over the run ids RUN_ID, decide-0 to decide-19 and owner30-s1 to owner30-s4). Edit no existing fixture.
3. Generate that file with the source of a commit that has no src/superclaude/cli/review/grader_select.py, extracted with git archive into a temporary folder; print superclaude.__file__ to show the old code ran. If old and new output differ, stop and find out why.
4. In every consumer test and Decide test, assert the hand-written models first, then that the whole output object equals the saved one. For Decide this pins the exact seat order for each run id and each option set.
5. Also check the exact workflow call text in Wave 4 of the workflow skill (/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md, one call, no --tier, --reviewers, --executor-model or --no-escalate in that section).
6. Break things on purpose again: the eighteen breaks of the fourth attempt, plus a changed run-id hash slice for random seats, swapped parts of the seat seed text, and emptied fallback lists. Every break must show failures and no skips.
7. Run the review tests, the Decide tests, lint, format check, the freeze verify and the unchanged-files check, and save everything to the task's t17-test.log.

lessons from A4:
- F4.1 (review-4.md:11): comparing a set of orders over run ids lets a given run id change its reviewers unnoticed; compare each run id's whole output.

differs-by: the whole printed resolution of every form is compared with a saved copy made by the code from before this plan, instead of selected hand-written fields and sets of orders.
