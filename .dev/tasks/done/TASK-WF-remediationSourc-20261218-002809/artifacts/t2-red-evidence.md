# T2 evidence: the intended red state of the new tick-level tests on the unfixed code

Source: `./t2-test-before.log` (pytest on `tests/coord_watch/test_module.py` run before Task 4 exists). Task 2 wants the live-shaped first-scan test to FAIL with `not_seeded` now, and the outside-root negative witness to PASS before and after Task 4. This file is a hand-made reading of the log, not a test log.
Result of the run: 2 failed, 25 passed (the 2 are the live-shaped cases the AC names; the existing tests, `test_a_first_scan_that_is_read_but_not_complete_is_not_seeded_and_says_so` and the `stuck_partial` test, are among the 25 and unchanged).

| Test | Result before Task 4 | Why |
|---|---|---|
| test_a_live_shaped_first_scan_seeds_and_sends_nothing (tests/coord_watch/test_module.py:412) | FAILS: `assert (True, 'not_seeded') == (True, None)` | 13 settled rows are unread (`src/superclaude/cli/coord_watch/observation.py:190`), the scan is incomplete, nothing is seeded |
| test_a_live_shaped_scan_seen_again_and_again_is_never_stuck_and_sends_nothing (:420) | FAILS: every scan gives `not_seeded` instead of `None` | same cause |
| test_a_live_shaped_scan_with_one_outside_root_row_is_not_seeded (:433) | PASSES, before and after Task 4 | the `outside root` row must stay unread; this is the negative witness |
