# T5 evidence: the intended red state of the cleaned-row tests before Task 6

Source: `./t5-test-before-t6.log` (pytest on `tests/coord_watch/test_observation.py` and `tests/coord_watch/test_module.py`, run with Task 4 in place and Task 6 not yet written). Task 5 wants the guard cases to FAIL on the Task 4 code and the working-baseline and new_decision cases to pass once Task 6 is done. This file is a hand-made reading of the log, not a test log.
Result of the run: 10 failed, 135 passed. Nine failures are in `test_observation.py` (the tests build `Row(cleaned=...)` or read `Row.cleaned`, which Task 6 adds) and one is in `test_module.py`.

| Test | Result before Task 6 | Why |
|---|---|---|
| test_a_cleaned_row_against_a_finished_baseline_reports_no_change (tests/coord_watch/test_observation.py:686) | FAILS | `Row` has no `cleaned` keyword (TypeError) |
| test_the_same_row_that_is_not_cleaned_still_reports_its_change (:692) | FAILS | same |
| test_a_cleaned_row_against_a_working_baseline_still_reports_its_change (:702) | FAILS | same; passes once Task 6 adds the field |
| test_cleaned_is_not_a_fingerprint_field_and_a_row_without_it_is_valid (:712) | FAILS | same |
| test_only_the_removed_worktree_exemption_marks_a_row_cleaned (:735, 5 cases) | 5 FAIL | `Row.cleaned` does not exist |
| test_a_finished_row_cleaned_up_after_seeding_sends_nothing_and_is_never_stuck (tests/coord_watch/test_module.py:457) | FAILS: the watcher sends a `status` wake (the false class change) | the cleaned-up row diffs against its `finished` baseline and the candidate is confirmed by the second scan |
| test_a_working_row_that_is_cleaned_up_still_sends_its_change_once (:469) | passes before and after | a working baseline does change when its worker is cleaned up |
| test_a_cleaned_row_that_gains_a_waiting_kind_still_sends_a_new_decision (:480) | passes before and after | `new_decision` is decided before `diff_fields` runs (`src/superclaude/cli/coord_watch/changes.py:298-302`) |
