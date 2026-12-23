# Task 14: each requirement and the test that pins it

Source: section 5 (Traceability) of `./source.md`, the design of issue 1456. The test `test_each_requirement_has_a_named_test` in `tests/skills/test_issue_precedent.py` (line 2428) holds the same table, asserts that every named function is defined in one of the four test files, asserts that the table's names equal the names section 5 lists (the four names of row R16, R19 that section 5 gives as prose are listed apart in the test), and shows that removing or renaming one named function makes the check fail.

Files: P = `tests/skills/test_issue_precedent.py`, C = `tests/skills/test_closeout_protocol.py`, W = `tests/skills/test_issue_protocol.py`, M = `tests/commands/test_closeout_command.py`.

| Requirement | Test (file:line) |
|---|---|
| R1, R2 (REQ-1456001, 002) | `test_entry_has_every_field` (C:6223), `test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof` (C:6325), `test_stale_evidence_directory_refused` (C:6348), `test_precedent_writes_after_already_closed_merge_close` (C:6265) |
| R3 (001, 006) | `test_reader_drops_other_repo_non_collaborator_failed_lookup_and_reopened` (P:672) |
| R4, R6 (002) | `test_precedent_posts_one_comment_then_already_present` (C:6571), `test_conflict_posts_nothing` (C:6585), `test_post_failure_unknown_outcome_and_failed_readback` (C:6623), `test_precedent_writes_no_checkout_file` (C:6522) |
| R5 (002) | `test_existing_steps_output_and_gh_call_sequence_unchanged` (C:2668), `test_terminal_output_unchanged_when_precedent_ran` (C:6745) |
| R7, R8 (003) | `test_complete_scan_or_unavailable` (P:779), `test_find_ranks_by_kind_and_path_words` (P:995), `test_two_matches_disagreeing_fill_no_flag` (P:1028), `test_model_swap_summary_falls_back_then_found_by_kind` (P:1650), `test_several_prs_one_precedent` (P:1046), `test_named_precedent_like_926_skips_scan` (P:891), `test_derived_entry_for_note_less_closed_issue` (P:1100) |
| R9, R10, R11, R12 (004) | `test_wave_1c_after_1b_and_waves_1a_1b_text_untouched` (W:3460), `test_overlap_ruling_names_chosen_precedent` (W:3528), `test_flags_decision_table` (P:1825), `test_route_flag_omitted_with_and_without_precedent` (W:3606), `test_render_four_lines_surviving_paths_only_and_no_summary` (P:1905), `test_spawns_counts_roles_and_separates_retries` (P:2277) |
| R13 (005) | `test_claim_precedent_file_then_append_after_wave_4_is_idempotent` (W:3702) |
| R14, R15, R17 (006) | `test_missing_symlink_unsafe_and_deleted_paths` (P:1304), `test_zero_surviving_files_unusable` (P:1333), `test_missing_merge_object_unavailable` (P:1340), `test_instruction_like_text_never_reaches_artifacts` (P:1460), `test_reverted_precedent_unusable` (P:1351) |
| R16, R19 (007, 002) | `test_closeout_plugin_mirror_is_a_byte_copy_of_src` (M:159); the existing closeout command tests `test_command_is_at_most_100_lines` (M:112) and `test_boundaries_match_the_skill_will_do_and_will_not_do` (M:139); the cross test `test_the_comment_settle_posts_is_accepted_and_every_field_round_trips` (P:1617), which feeds the comment a real `settle.sh` posts into the reader; and `test_each_requirement_has_a_named_test` (P:2428) for R16 itself |
| R18 (004) | none in CI: it is an acceptance run, the pair of section 7 of the design (see the hand-over item below) |

How the names were reached: section 5 of the design names 29 functions that the earlier tasks had not used. Where one existing test matched, it was renamed to the design's name (the old names are listed at the end of this file); where a name joins several cases, one parametrized test now covers them (`test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof` replaces three tests, `test_post_failure_unknown_outcome_and_failed_readback` replaces three, and `test_reader_drops_other_repo_non_collaborator_failed_lookup_and_reopened` gained the failed permission lookup). No test of a caller, the route test of Task 12 included, is cited as meeting the create criterion: R18 stays an acceptance run.

## Hand-over item for the coordinator: the acceptance pair (not run by this plan)

What to run: two real `/sc:issue --create` runs on one frozen description at standard depth, with `--mode` and `--type` omitted: one with the words "like 926" in the description and one without them. Count the Agent calls of each session transcript with `precedent_lookup.py spawns --transcript <file>`.

The pair passes when all of these hold, with attempts and retries reported separately:
- the screen and judge counts of the two runs are equal (`judge_attempts`);
- the run with the precedent has exactly one fewer non-judge call (`non_judge_attempts`: the flag chooser);
- no validation call was added to the run with the precedent.

The figure of 35.6 percent fewer calls is a ceiling taken from the design's measurement, not a result of this plan.

State of the item: the pair has NOT been run by this plan. The create criterion of issue 1456 ("one worker instead of six, skips the related-issue judge") stays unmet until the pair has been run and the owner has amended the requirement (the owner item REQ-1456004: the pull request says `Refs`, not `Fixes`, and the second marked comment kind on solved issues is accepted). The route test of Task 12 compares planned calls built from the text of `refs/create.md`; it is not a measurement of a create run and is not cited as one.

## Renamed tests (old name, new name)

- `test_precedent_posts_one_comment_with_the_marker_and_every_field` is now `test_entry_has_every_field`
- `test_precedent_refuses_evidence_older_than_the_merge` is now `test_stale_evidence_directory_refused`
- `test_precedent_records_after_the_issue_step_found_the_issue_already_closed` is now `test_precedent_writes_after_already_closed_merge_close`
- `test_precedent_second_run_finds_the_entry_and_posts_nothing` is now `test_precedent_posts_one_comment_then_already_present`
- `test_precedent_different_trusted_payload_is_a_conflict_and_posts_nothing` is now `test_conflict_posts_nothing`
- `test_precedent_leaves_the_checkout_and_the_issue_result_unchanged` is now `test_precedent_writes_no_checkout_file`
- `test_reopen_guard_keeps_its_line_exit_code_and_gh_calls` is now `test_existing_steps_output_and_gh_call_sequence_unchanged`
- `test_precedent_failures_leave_the_issue_task_and_terminal_lines_unchanged` is now `test_terminal_output_unchanged_when_precedent_ran`
- `test_entries_that_fail_a_check_are_dropped_and_counted` is now `test_reader_drops_other_repo_non_collaborator_failed_lookup_and_reopened`
- `test_a_failed_read_is_unavailable_never_none` is now `test_complete_scan_or_unavailable`
- `test_more_shared_path_words_rank_before_a_higher_pull_request` is now `test_find_ranks_by_kind_and_path_words`
- `test_two_matches_that_disagree_on_mode_or_area_fill_no_flag_but_keep_both_lists` is now `test_two_matches_disagreeing_fill_no_flag`
- `test_a_summary_that_fell_back_to_the_neutral_sentence_is_found_by_kind_and_path_words` is now `test_model_swap_summary_falls_back_then_found_by_kind`
- `test_all_entries_of_one_matching_issue_come_back_together_and_at_most_three_issues` is now `test_several_prs_one_precedent`
- `test_a_named_issue_is_read_without_scanning_every_closed_issue` is now `test_named_precedent_like_926_skips_scan`
- `test_a_named_issue_without_a_note_gets_a_derived_entry_from_its_one_closing_pr` is now `test_derived_entry_for_note_less_closed_issue`
- `test_the_stale_check_keeps_regular_files_and_drops_the_rest_with_a_reason` is now `test_missing_symlink_unsafe_and_deleted_paths`
- `test_an_entry_with_no_surviving_file_is_unusable` is now `test_zero_surviving_files_unusable`
- `test_a_merge_commit_missing_from_the_object_store_is_unavailable_not_unchanged` is now `test_missing_merge_object_unavailable`
- `test_instruction_like_text_never_reaches_the_result_or_stdout` is now `test_instruction_like_text_never_reaches_artifacts`
- `test_a_reverted_precedent_is_unusable` is now `test_reverted_precedent_unusable`
- `test_claim_wave_4_names_the_precedent_as_data_and_appends_after_the_worker` is now `test_claim_precedent_file_then_append_after_wave_4_is_idempotent`
- `test_precedent_refuses_a_pull_request_that_has_not_merged`, `test_precedent_refuses_an_issue_that_is_not_closed_as_completed` and `test_precedent_without_a_verdict_or_a_marker_has_no_proof` are now the four cases of `test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof`
- `test_precedent_failed_post_is_failed_and_posts_nothing_more`, `test_precedent_unknown_post_result_that_landed_is_read_not_retried` and `test_precedent_read_back_that_differs_is_a_mismatch` are now the three cases of `test_post_failure_unknown_outcome_and_failed_readback`
