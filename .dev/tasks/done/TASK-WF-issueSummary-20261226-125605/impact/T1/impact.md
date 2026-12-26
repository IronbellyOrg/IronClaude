---
status: success
caller: sc-implement-protocol
index_state: fresh
checked_at: 2026-12-26T13:12:54Z
advisory: false
degraded: [graph:unresolved]
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1678/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-125605/impact/T1/return-contract.yaml
---

## Summary

`adopt_create` has one production caller (the `adopt-create` command) and 51 test callers in 10 test files.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| adopt_create | src/superclaude/cli/issue_pipeline/approval_record.py:283-351 | 1/1 | 51/51 | 0 | false |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Readiness

| field | value |
|---|---|
| access | mcp |
| index_state | fresh |
| checked_at | 2026-12-26T13:12:54Z |
| cli_version | 1.6.2 |
| pin | 1.6.2 |
| pin_match | true |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1678 |
| project_path | /home/coder/workspaces/worktrees/IronClaude/issue-1678 |
| worktree_relation | own |

## Input

Symbols: `adopt_create` (depth 1, limit 10, re-queried once with limit 52).

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| adopt_create | src/superclaude/cli/issue_pipeline/approval_record.py:283-351 | function | name |

## Production dependents

| caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|
| adopt_create_command | src/superclaude/cli/issue_pipeline/cli.py | 142 | 147 | call-site-verified | 1 | callers |

## Test dependents

All rows: resolution `def-line`, hop 1, source `callers`. Written as `caller:def_line` per file.

| file | callers |
|---|---|
| tests/hooks/test_launch_level_guard_worker.py | _approvals_without_row:358 |
| tests/issue_pipeline/test_approval_concurrency.py | _adopt_worker:39, test_concurrent_record_create_makes_one_row_and_one_winner:61, _settled_round_1:85, _one_creator:92 |
| tests/issue_pipeline/test_approval_crash.py | test_a_killed_record_create_is_on_disk_as_recorded:35, test_a_kill_between_worker_start_and_adopt_mark_blocks_a_second_start:46, test_a_kill_after_the_round_2_reserve_blocks_a_second_start_and_makes_no_round_3:63, test_duplicate_approval_and_a_crash_before_the_reply_give_at_most_one_instruction:92 |
| tests/issue_pipeline/test_approval_record.py | _adopt_started:28, test_adoption_reserve_start_and_uncertain_paths:148, test_started_needs_a_valid_dispatch_id:169, test_a_symlinked_row_is_refused:216, test_a_structurally_damaged_adoption_row_is_a_closed_refusal:409, test_a_level_none_settle_path_works_with_no_handoff:809, test_a_settle_checks_the_id_shape_before_it_reads_any_row:829, _settle_round_1:979, test_round_2_is_created_after_round_1_is_started_then_settled:985, test_the_first_create_is_round_1_with_the_legacy_row:998, test_the_same_round_twice_is_refused_by_its_state:1004, test_an_explicit_round_2_while_round_1_is_not_settled_is_round_unsettled:1021, test_a_default_create_while_the_latest_round_is_not_settled_keeps_todays_words:1034, test_create_with_an_explicit_round_that_is_not_a_positive_int_is_bad_round:1046, test_an_explicit_round_with_a_gap_or_with_no_row_is_bad_round:1057, test_an_explicit_round_naming_a_settled_round_is_already_started_and_writes_nothing:1069, test_an_explicit_round_2_on_a_settled_round_1_creates_round_2:1092, test_repeated_default_creates_on_a_settled_pair_open_the_next_round:1098, test_create_over_a_damaged_history_is_row_invalid_and_writes_nothing:1114, test_a_round_1_only_folder_creates_and_shows_as_today:1128, test_round_3_is_created_after_two_settled_rounds_and_round_4_is_refused:1147, test_a_round_that_is_not_settled_is_refused_by_its_state_not_by_the_limit:1162, test_the_count_comes_from_the_adoption_records_only:1171, test_another_stage_and_another_issue_are_not_affected_by_the_limit:1183, test_round_5_is_refused_again_after_an_approved_round_4:1192 |
| tests/issue_pipeline/test_discover.py | test_each_adoption_state_is_adopted_and_not_listed:198, test_an_adoption_row_for_another_stage_does_not_adopt_this_one:221, _settle:234, test_touching_the_claim_files_does_not_reset_the_round_count:426, test_the_all_mode_adds_the_adopted_and_governed_rows:1049, test_the_counts_match_the_lists:1411, test_build_is_read_only_and_leaves_every_tree_unchanged:1435 |
| tests/issue_pipeline/test_pending_list_cli.py | populate:95, test_the_verb_is_read_only_through_the_real_cli:304 |
| tests/issue_pipeline/test_publish_ok.py | test_existing_verbs_are_untouched:237 |
| tests/issue_pipeline/test_release.py | _approvals:40 |
| tests/issue_pipeline/test_stage_status.py | test_label_and_comment_make_one_key_and_one_row:505, test_a_settled_latest_adoption_row_prints_as_settled:537 |
| tests/issue_pipeline/test_start_fault.py | _reach_lost_reply:69, test_a_lost_worker_start_reply_blocks_a_second_start:100, test_recovery_after_a_lost_reply_finds_the_dispatch_and_starts_nothing:133, test_a_second_handoff_after_a_settled_first_one_reserves_round_2:208 |

## Limits

Production 1/1, test 51/51, no truncation. Transitive at depth 1 added no row beyond the direct callers. Call-site budget: verified 1, unresolved 0, dropped 0 (test rows are not confirmed and stay `def-line`).

## Degraded and fallbacks

- `graph:unresolved`: test rows were counted, not confirmed at their call sites; no fallback was needed.
