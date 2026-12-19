# T4: existing tests that had to change, and why

Run of the whole folder `tests/skills/iteration_plan/` plus `tests/skills/test_iteration_plan_protocol.py` and `tests/skills/test_iteration_plan_return_contract.py` after the fix: one failure, then two tests changed.

1. `tests/skills/iteration_plan/test_ongoing_live.py`, test `test_a_live_read_that_matches_the_last_one_after_a_drift_is_clean` (replaced by `test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check`). The old test asserted that a second `live` after a drift exits 0. That is the defect (D-4) itself, so the assertion is reversed: the second `live` exits 1 with `E-ITER-LIVE-DRIFT`, `--require-fresh` exits 4 with `E-ITER-LIVE-STALE`, and a changed `plan/map.json` clears it.
2. `tests/skills/iteration_plan/test_brief.py`, test `test_a_left_alone_row_needs_its_section_in_the_brief`. It ran `live` (drift, exit 1) and then `refresh` (`live` then `plan-writes`) with the same map, and so relied on the second `live` being clean. A person who sees the drift rebuilds the map, so the test now changes `plan/map.json` by one byte between the two (an added line break), with a comment that says why. The rest of the test is unchanged.

No other test changed. The three new tests are in `test_ongoing_live.py`: the one named above, `test_a_ruling_answers_a_drift_that_was_reported_before` and `test_a_second_drift_of_another_story_does_not_hide_the_first_one`.
