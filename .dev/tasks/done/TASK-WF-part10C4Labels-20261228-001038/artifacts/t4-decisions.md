Each decision of "## The labelling" and the test in `tests/test_labels.py` that asserts it.

| Decision | Test |
|---|---|
| L1 | `test_the_sheet_holds_every_kind_the_scorer_asks_for_and_nothing_that_names_a_method`, `test_a_damaged_study_gives_no_sheet` (drop_row, double_row), `test_a_bad_or_unfrozen_study_name_is_refused` |
| L2 | `test_the_sheet_holds_every_kind_the_scorer_asks_for_and_nothing_that_names_a_method`, `test_of_two_proposed_fixes_the_one_with_the_lowest_hash_is_shown` |
| L3 | `test_a_damaged_study_gives_no_sheet` (drop_text, change_text), `test_a_case_file_that_differs_from_its_record_gives_no_sheet` |
| L4 | `test_the_sheet_holds_every_kind_the_scorer_asks_for_and_nothing_that_names_a_method` (reads the sheet from the private folder) |
| L5 | `test_wrong_answers_are_refused_with_nothing_written`, `test_labels_are_written_once_and_only_for_the_sheet_that_was_read`, `test_an_entry_with_a_secret_pattern_keeps_its_text_out_of_the_committed_file` |
| L6 | `test_large_files_are_listed_and_ignored_and_a_tracked_one_is_refused` |
| L7 | `test_a_bad_or_unfrozen_study_name_is_refused`, the refusal tests above (exit 1) |

The failing run `t1-red.md` is shared by tasks 1 to 3: the whole test file was written first and failed because `ftd.labels` did not exist. There is no separate `t2-red.md` or `t3-red.md`.
