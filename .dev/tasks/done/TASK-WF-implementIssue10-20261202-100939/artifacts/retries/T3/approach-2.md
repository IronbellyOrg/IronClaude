implementer claims (A1 + A2 fix pass), not verified:
- Built legs C, D and E in tests/review/test_review_cross_caller.py: real merge and cluster runs for leg C, a skip-until-GRADING_STATEMENT helper, a joint-merge body, four leg D cases in a GRADING_CASES table, and a static leg E check.
- Chose to run each rule's parser check (findings-v2 parse_block) after confirming a keyword of the rule appears in GRADING_STATEMENT, because RP-5's final interface is "Not known yet" (source.md:39) and could be prose.
- Believed met: T3.AC1 (real merge/cluster, row id and anchor asserted), T3.AC3 (STATIC and 520 in docstring), T3.AC4 (7 passed, 6 skipped).
- Believed met but reviewer disagrees: T3.AC2 (cases have real bodies and skip naming issue 1002; the expected outcomes are written by the test author in _check_*, not read from RP-5).
