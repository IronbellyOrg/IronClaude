---
status: partial
caller: sc-reflect-protocol
index_state: fresh
checked_at: 2026-12-25T20:59:56Z
advisory: false
degraded: [graph:unresolved]
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/reflect/post-TASK-WF-remediationSourc-20261225-150430-20261225205456/artifacts/impact/return-contract.yaml
---

## Summary

Diff against 81a417daaff0919dfb62222eb0f9f1cbacde0e54: 14 changed files, 5 of them indexed (Python). 32 changed symbols mapped by hunk. Production dependents found in the index: 1 (0 shown: the one row failed the call-site check). Test dependents found in the index: 84. The four shell scripts, the four Markdown files and one JSON file are not indexed.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| GUARD_VERSION_LINE | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022-1022 | 0/1 | 0/0 | 1 | false |
| ORCA_IDE_NAMES | tests/hooks/test_launch_level_guard.py:163-163 | 0/0 | 3/3 | 3 | false |
| _ORCA_WORD | tests/hooks/test_launch_level_guard.py:164-164 | 0/0 | 1/1 | 1 | false |
| _orca_as | tests/hooks/test_launch_level_guard.py:167-178 | 0/0 | 2/2 | 2 | false |
| swap | tests/hooks/test_launch_level_guard.py:175-176 | 0/0 | 1/1 | 1 | false |
| _second_name_rows | tests/hooks/test_launch_level_guard.py:181-184 | 0/0 | 3/3 | 3 | false |
| test_script_is_executable_with_version_line | tests/hooks/test_launch_level_guard.py:287-291 | 0/0 | 0/0 | 0 | false |
| test_the_guard_and_its_mirror_carry_stamp_six_and_agree | tests/hooks/test_launch_level_guard.py:4951-4959 | 0/0 | 0/0 | 0 | false |
| test_the_name_helper_rewrites_only_the_program_word | tests/hooks/test_launch_level_guard.py:5084-5097 | 0/0 | 0/0 | 0 | false |
| _REFUSED_ORCA_ROWS | tests/hooks/test_launch_level_guard.py:5100-5115 | 0/0 | 0/0 | 0 | false |
| test_second_name_escape_rows_are_refused | tests/hooks/test_launch_level_guard.py:5119-5120 | 0/0 | 0/0 | 0 | false |
| IDE_PATH | tests/hooks/test_launch_level_guard_worker.py:705-705 | 0/0 | 0/0 | 0 | false |
| IDE_SEND | tests/hooks/test_launch_level_guard_worker.py:706-706 | 0/0 | 0/0 | 0 | false |
| ORCA_SEND | tests/hooks/test_launch_level_guard_worker.py:707-707 | 0/0 | 0/0 | 0 | false |
| _rows_of | tests/hooks/test_launch_level_guard_worker.py:710-713 | 0/0 | 1/1 | 1 | false |
| test_second_name_rows_of_the_refuse_lists_are_refused | tests/hooks/test_launch_level_guard_worker.py:723-727 | 0/0 | 0/0 | 0 | false |
| test_second_name_launch_and_address_forms_are_refused | tests/hooks/test_launch_level_guard_worker.py:740-744 | 0/0 | 0/0 | 0 | false |
| test_second_name_forms_refused_before_the_name_was_seen_stay_refused | tests/hooks/test_launch_level_guard_worker.py:759-765 | 0/0 | 0/0 | 0 | false |
| test_second_name_allowed_forms_and_lookalikes_stay_allowed | tests/hooks/test_launch_level_guard_worker.py:782-784 | 0/0 | 0/0 | 0 | false |
| test_a_send_whose_quoted_text_holds_the_first_names_send_words | tests/hooks/test_launch_level_guard_worker.py:787-808 | 0/0 | 0/0 | 0 | false |
| IDE_PATH | tests/hooks/test_require_orca_worktree_agent.py:210-210 | 0/0 | 2/2 | 2 | false |
| _ORCA_WORD | tests/hooks/test_require_orca_worktree_agent.py:211-211 | 0/0 | 1/1 | 1 | false |
| _as_ide | tests/hooks/test_require_orca_worktree_agent.py:214-218 | 0/0 | 1/1 | 1 | false |
| BLOCKED_IDE | tests/hooks/test_require_orca_worktree_agent.py:221-226 | 0/0 | 1/1 | 1 | false |
| ALLOWED_IDE | tests/hooks/test_require_orca_worktree_agent.py:228-233 | 0/0 | 0/0 | 0 | false |
| test_second_name_blocked_list_holds_the_named_rows_in_both_forms | tests/hooks/test_require_orca_worktree_agent.py:236-247 | 0/0 | 0/0 | 0 | false |
| test_blocked_second_name | tests/hooks/test_require_orca_worktree_agent.py:251-255 | 0/0 | 0/0 | 0 | false |
| test_allowed_second_name | tests/hooks/test_require_orca_worktree_agent.py:259-263 | 0/0 | 0/0 | 0 | false |
| test_first_name_create_before_a_second_name_call_stays_blocked | tests/hooks/test_require_orca_worktree_agent.py:266-273 | 0/0 | 0/0 | 0 | false |
| launch_scene | tests/skills/test_issue_orca_worktree.py:1468-1494 | 0/0 | 67/67 | 67 | false |
| IR4_CASES | tests/skills/test_issue_orca_worktree.py:2297-2421 | 0/0 | 1/1 | 1 | false |
| test_ir4_rejects_pre_integration_guard_version | tests/skills/test_issue_orca_worktree.py:2475-2503 | 0/0 | 0/0 | 0 | false |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Readiness

| field | value |
|---|---|
| access | mcp |
| index_state | fresh |
| checked_at | 2026-12-25T20:59:56Z |
| cli_version | 1.6.2 |
| pin | 1.6.2 |
| pin_match | true |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1853 |
| project_path | /home/coder/workspaces/worktrees/IronClaude/issue-1853 |
| worktree_relation | own |

## Input

Changed files:

- .dev/troubleshoot/diagnosability-rounds.json
- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
- docs/developer-guide/branch-protection.md
- docs/developer-guide/release-pipeline.md
- docs/user-guide/freshness-hooks.md
- plugins/superclaude/hooks/scripts/launch-level-guard.sh
- plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh
- src/superclaude/hooks/scripts/launch-level-guard.sh
- src/superclaude/hooks/scripts/require-orca-worktree-agent.sh
- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
- tests/hooks/test_launch_level_guard.py
- tests/hooks/test_launch_level_guard_worker.py
- tests/hooks/test_require_orca_worktree_agent.py
- tests/skills/test_issue_orca_worktree.py

| name | file | start | end | mapped_by |
|---|---|---|---|---|
| GUARD_VERSION_LINE | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py | 1022 | 1022 | hunk |
| ORCA_IDE_NAMES | tests/hooks/test_launch_level_guard.py | 163 | 163 | hunk |
| _ORCA_WORD | tests/hooks/test_launch_level_guard.py | 164 | 164 | hunk |
| _orca_as | tests/hooks/test_launch_level_guard.py | 167 | 178 | hunk |
| swap | tests/hooks/test_launch_level_guard.py | 175 | 176 | hunk |
| _second_name_rows | tests/hooks/test_launch_level_guard.py | 181 | 184 | hunk |
| test_script_is_executable_with_version_line | tests/hooks/test_launch_level_guard.py | 287 | 291 | hunk |
| test_the_guard_and_its_mirror_carry_stamp_six_and_agree | tests/hooks/test_launch_level_guard.py | 4951 | 4959 | hunk |
| test_the_name_helper_rewrites_only_the_program_word | tests/hooks/test_launch_level_guard.py | 5084 | 5097 | hunk |
| _REFUSED_ORCA_ROWS | tests/hooks/test_launch_level_guard.py | 5100 | 5115 | hunk |
| test_second_name_escape_rows_are_refused | tests/hooks/test_launch_level_guard.py | 5119 | 5120 | hunk |
| IDE_PATH | tests/hooks/test_launch_level_guard_worker.py | 705 | 705 | hunk |
| IDE_SEND | tests/hooks/test_launch_level_guard_worker.py | 706 | 706 | hunk |
| ORCA_SEND | tests/hooks/test_launch_level_guard_worker.py | 707 | 707 | hunk |
| _rows_of | tests/hooks/test_launch_level_guard_worker.py | 710 | 713 | hunk |
| test_second_name_rows_of_the_refuse_lists_are_refused | tests/hooks/test_launch_level_guard_worker.py | 723 | 727 | hunk |
| test_second_name_launch_and_address_forms_are_refused | tests/hooks/test_launch_level_guard_worker.py | 740 | 744 | hunk |
| test_second_name_forms_refused_before_the_name_was_seen_stay_refused | tests/hooks/test_launch_level_guard_worker.py | 759 | 765 | hunk |
| test_second_name_allowed_forms_and_lookalikes_stay_allowed | tests/hooks/test_launch_level_guard_worker.py | 782 | 784 | hunk |
| test_a_send_whose_quoted_text_holds_the_first_names_send_words | tests/hooks/test_launch_level_guard_worker.py | 787 | 808 | hunk |
| IDE_PATH | tests/hooks/test_require_orca_worktree_agent.py | 210 | 210 | hunk |
| _ORCA_WORD | tests/hooks/test_require_orca_worktree_agent.py | 211 | 211 | hunk |
| _as_ide | tests/hooks/test_require_orca_worktree_agent.py | 214 | 218 | hunk |
| BLOCKED_IDE | tests/hooks/test_require_orca_worktree_agent.py | 221 | 226 | hunk |
| ALLOWED_IDE | tests/hooks/test_require_orca_worktree_agent.py | 228 | 233 | hunk |
| test_second_name_blocked_list_holds_the_named_rows_in_both_forms | tests/hooks/test_require_orca_worktree_agent.py | 236 | 247 | hunk |
| test_blocked_second_name | tests/hooks/test_require_orca_worktree_agent.py | 251 | 255 | hunk |
| test_allowed_second_name | tests/hooks/test_require_orca_worktree_agent.py | 259 | 263 | hunk |
| test_first_name_create_before_a_second_name_call_stays_blocked | tests/hooks/test_require_orca_worktree_agent.py | 266 | 273 | hunk |
| launch_scene | tests/skills/test_issue_orca_worktree.py | 1468 | 1494 | hunk |
| IR4_CASES | tests/skills/test_issue_orca_worktree.py | 2297 | 2421 | hunk |
| test_ir4_rejects_pre_integration_guard_version | tests/skills/test_issue_orca_worktree.py | 2475 | 2503 | hunk |

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| GUARD_VERSION_LINE | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022-1022 | variable | hunk |
| ORCA_IDE_NAMES | tests/hooks/test_launch_level_guard.py:163-163 | variable | hunk |
| _ORCA_WORD | tests/hooks/test_launch_level_guard.py:164-164 | variable | hunk |
| _orca_as | tests/hooks/test_launch_level_guard.py:167-178 | function | hunk |
| swap | tests/hooks/test_launch_level_guard.py:175-176 | function | hunk |
| _second_name_rows | tests/hooks/test_launch_level_guard.py:181-184 | function | hunk |
| test_script_is_executable_with_version_line | tests/hooks/test_launch_level_guard.py:287-291 | function | hunk |
| test_the_guard_and_its_mirror_carry_stamp_six_and_agree | tests/hooks/test_launch_level_guard.py:4951-4959 | function | hunk |
| test_the_name_helper_rewrites_only_the_program_word | tests/hooks/test_launch_level_guard.py:5084-5097 | function | hunk |
| _REFUSED_ORCA_ROWS | tests/hooks/test_launch_level_guard.py:5100-5115 | variable | hunk |
| test_second_name_escape_rows_are_refused | tests/hooks/test_launch_level_guard.py:5119-5120 | function | hunk |
| IDE_PATH | tests/hooks/test_launch_level_guard_worker.py:705-705 | variable | hunk |
| IDE_SEND | tests/hooks/test_launch_level_guard_worker.py:706-706 | variable | hunk |
| ORCA_SEND | tests/hooks/test_launch_level_guard_worker.py:707-707 | variable | hunk |
| _rows_of | tests/hooks/test_launch_level_guard_worker.py:710-713 | function | hunk |
| test_second_name_rows_of_the_refuse_lists_are_refused | tests/hooks/test_launch_level_guard_worker.py:723-727 | function | hunk |
| test_second_name_launch_and_address_forms_are_refused | tests/hooks/test_launch_level_guard_worker.py:740-744 | function | hunk |
| test_second_name_forms_refused_before_the_name_was_seen_stay_refused | tests/hooks/test_launch_level_guard_worker.py:759-765 | function | hunk |
| test_second_name_allowed_forms_and_lookalikes_stay_allowed | tests/hooks/test_launch_level_guard_worker.py:782-784 | function | hunk |
| test_a_send_whose_quoted_text_holds_the_first_names_send_words | tests/hooks/test_launch_level_guard_worker.py:787-808 | function | hunk |
| IDE_PATH | tests/hooks/test_require_orca_worktree_agent.py:210-210 | variable | hunk |
| _ORCA_WORD | tests/hooks/test_require_orca_worktree_agent.py:211-211 | variable | hunk |
| _as_ide | tests/hooks/test_require_orca_worktree_agent.py:214-218 | function | hunk |
| BLOCKED_IDE | tests/hooks/test_require_orca_worktree_agent.py:221-226 | variable | hunk |
| ALLOWED_IDE | tests/hooks/test_require_orca_worktree_agent.py:228-233 | variable | hunk |
| test_second_name_blocked_list_holds_the_named_rows_in_both_forms | tests/hooks/test_require_orca_worktree_agent.py:236-247 | function | hunk |
| test_blocked_second_name | tests/hooks/test_require_orca_worktree_agent.py:251-255 | function | hunk |
| test_allowed_second_name | tests/hooks/test_require_orca_worktree_agent.py:259-263 | function | hunk |
| test_first_name_create_before_a_second_name_call_stays_blocked | tests/hooks/test_require_orca_worktree_agent.py:266-273 | function | hunk |
| launch_scene | tests/skills/test_issue_orca_worktree.py:1468-1494 | function | hunk |
| IR4_CASES | tests/skills/test_issue_orca_worktree.py:2297-2421 | variable | hunk |
| test_ir4_rejects_pre_integration_guard_version | tests/skills/test_issue_orca_worktree.py:2475-2503 | function | hunk |

## Production dependents

None shown. One row was found and dropped by the call-site check (CS5): `enforcement_preflight` (src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py, definition line 1138) reads the variable `GUARD_VERSION_LINE`; it is a variable read, not a call, so the call pattern of CS2 has no match.

## Test dependents

| symbol | caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|---|
| BLOCKED_IDE | test_second_name_blocked_list_holds_the_named_rows_in_both_forms | tests/hooks/test_require_orca_worktree_agent.py | 236 |  | def-line | 1 | callers |
| IDE_PATH | BLOCKED_IDE | tests/hooks/test_require_orca_worktree_agent.py | 221 |  | def-line | 1 | callers |
| IDE_PATH | test_second_name_blocked_list_holds_the_named_rows_in_both_forms | tests/hooks/test_require_orca_worktree_agent.py | 236 |  | def-line | 1 | callers |
| IR4_CASES | test_ir4_each_failing_condition_refuses_the_launch | tests/skills/test_issue_orca_worktree.py | 2425 |  | def-line | 1 | callers |
| ORCA_IDE_NAMES | _second_name_rows | tests/hooks/test_launch_level_guard.py | 181 |  | def-line | 1 | callers |
| ORCA_IDE_NAMES | test_the_name_helper_rewrites_only_the_program_word | tests/hooks/test_launch_level_guard.py | 5084 |  | def-line | 1 | callers |
| ORCA_IDE_NAMES | test_launch_level_guard_worker.py | tests/hooks/test_launch_level_guard_worker.py | 1 |  | def-line | 1 | callers |
| _ORCA_WORD | _orca_as | tests/hooks/test_launch_level_guard.py | 167 |  | def-line | 1 | callers |
| _ORCA_WORD | _as_ide | tests/hooks/test_require_orca_worktree_agent.py | 214 |  | def-line | 1 | callers |
| _as_ide | BLOCKED_IDE | tests/hooks/test_require_orca_worktree_agent.py | 221 |  | def-line | 1 | callers |
| _orca_as | _second_name_rows | tests/hooks/test_launch_level_guard.py | 181 |  | def-line | 1 | callers |
| _orca_as | test_the_name_helper_rewrites_only_the_program_word | tests/hooks/test_launch_level_guard.py | 5084 |  | def-line | 1 | callers |
| _rows_of | test_launch_level_guard_worker.py | tests/hooks/test_launch_level_guard_worker.py | 1 |  | def-line | 1 | callers |
| _second_name_rows | test_launch_level_guard.py | tests/hooks/test_launch_level_guard.py | 1 |  | def-line | 1 | callers |
| _second_name_rows | test_the_name_helper_rewrites_only_the_program_word | tests/hooks/test_launch_level_guard.py | 5084 |  | def-line | 1 | callers |
| _second_name_rows | test_launch_level_guard_worker.py | tests/hooks/test_launch_level_guard_worker.py | 1 |  | def-line | 1 | callers |
| launch_scene | test_ir7_l2_switch | tests/skills/test_issue_l2_install.py | 598 |  | def-line | 1 | callers |
| launch_scene | test_la1_launch_argument_list_is_exact | tests/skills/test_issue_orca_worktree.py | 1536 |  | def-line | 1 | callers |
| launch_scene | test_la2_launch_record_is_private_and_published_before_the_launch | tests/skills/test_issue_orca_worktree.py | 1572 |  | def-line | 1 | callers |
| launch_scene | test_la2_launch_nonce_is_fresh_for_every_launch | tests/skills/test_issue_orca_worktree.py | 1596 |  | def-line | 1 | callers |
| launch_scene | test_la3_launch_failure_removes_the_record_and_prints_a_hand_command | tests/skills/test_issue_orca_worktree.py | 1644 |  | def-line | 1 | callers |
| launch_scene | test_la3_launch_with_an_unwritable_record_store_makes_no_launch_call | tests/skills/test_issue_orca_worktree.py | 1662 |  | def-line | 1 | callers |
| launch_scene | test_la4_launch_entry_gives_already_launched_without_any_orca_call | tests/skills/test_issue_orca_worktree.py | 1673 |  | def-line | 1 | callers |
| launch_scene | test_la4_launch_record_update_failure_never_says_to_rerun_the_claim | tests/skills/test_issue_orca_worktree.py | 1690 |  | def-line | 1 | callers |
| launch_scene | test_la4_launch_entry_is_written_even_when_the_shim_check_fails | tests/skills/test_issue_orca_worktree.py | 1708 |  | def-line | 1 | callers |
| launch_scene | test_la5_launch_shim_check_passes_on_either_text | tests/skills/test_issue_orca_worktree.py | 1732 |  | def-line | 1 | callers |
| launch_scene | test_la5_launch_shim_check_retries_up_to_five_times | tests/skills/test_issue_orca_worktree.py | 1744 |  | def-line | 1 | callers |
| launch_scene | test_la5_launch_shim_check_passes_on_the_session_name_in_the_tab_title | tests/skills/test_issue_orca_worktree.py | 1758 |  | def-line | 1 | callers |
| launch_scene | test_la5_launch_shim_check_ignores_a_title_that_is_not_ccsessions | tests/skills/test_issue_orca_worktree.py | 1796 |  | def-line | 1 | callers |
| launch_scene | test_la5_launch_shim_check_title_may_appear_on_a_later_try | tests/skills/test_issue_orca_worktree.py | 1830 |  | def-line | 1 | callers |
| launch_scene | test_la5_launch_shim_check_failure_keeps_the_launch_and_warns | tests/skills/test_issue_orca_worktree.py | 1854 |  | def-line | 1 | callers |
| launch_scene | test_la5_launch_without_a_terminal_handle_warns_and_reads_nothing | tests/skills/test_issue_orca_worktree.py | 1866 |  | def-line | 1 | callers |
| launch_scene | test_la5_launch_handle_is_found_anywhere_in_the_result | tests/skills/test_issue_orca_worktree.py | 1878 |  | def-line | 1 | callers |
| launch_scene | test_la6_launch_without_an_executable_hook_is_refused | tests/skills/test_issue_orca_worktree.py | 1905 |  | def-line | 1 | callers |
| launch_scene | test_la6_launch_with_the_hook_installed_has_only_the_l2_warning | tests/skills/test_issue_orca_worktree.py | 1921 |  | def-line | 1 | callers |
| launch_scene | test_la6_launch_refusal_comes_before_any_shim_check | tests/skills/test_issue_orca_worktree.py | 1936 |  | def-line | 1 | callers |
| launch_scene | test_ir6_launched_result_states_the_release_and_both_layers | tests/skills/test_issue_orca_worktree.py | 1949 |  | def-line | 1 | callers |
| launch_scene | test_ir6_refused_launch_has_no_release_or_layers | tests/skills/test_issue_orca_worktree.py | 1985 |  | def-line | 1 | callers |
| launch_scene | test_launch_result_file_equals_the_printed_launched_json | tests/skills/test_issue_orca_worktree.py | 1994 |  | def-line | 1 | callers |
| launch_scene | test_launch_result_file_holds_a_refused_launch | tests/skills/test_issue_orca_worktree.py | 2005 |  | def-line | 1 | callers |
| launch_scene | test_launch_result_file_is_not_rewritten_by_an_already_launched_call | tests/skills/test_issue_orca_worktree.py | 2016 |  | def-line | 1 | callers |
| launch_scene | test_launch_result_file_write_failure_leaves_the_printed_json_unchanged | tests/skills/test_issue_orca_worktree.py | 2028 |  | def-line | 1 | callers |
| launch_scene | test_ir6_l2_status_follows_the_git_hook_path | tests/skills/test_issue_orca_worktree.py | 2057 |  | def-line | 1 | callers |
| launch_scene | test_ir7_l2_absent_warns_and_the_launch_proceeds | tests/skills/test_issue_orca_worktree.py | 2097 |  | def-line | 1 | callers |
| launch_scene | test_enforce_ok_changes_nothing_and_starts_no_agent | tests/skills/test_issue_orca_worktree.py | 2136 |  | def-line | 1 | callers |
| launch_scene | test_enforce_names_w_l2_absent_exactly_when_l2_is_not_owned | tests/skills/test_issue_orca_worktree.py | 2152 |  | def-line | 1 | callers |
| launch_scene | test_enforce_fails_with_w_enforcement_absent_and_names_the_condition | tests/skills/test_issue_orca_worktree.py | 2164 |  | def-line | 1 | callers |
| launch_scene | test_enforce_refuses_a_worktree_prompt_that_differs_from_the_source | tests/skills/test_issue_orca_worktree.py | 2178 |  | def-line | 1 | callers |
| launch_scene | test_enforce_refuses_a_chain_that_breaks_the_route_floor | tests/skills/test_issue_orca_worktree.py | 2193 |  | def-line | 1 | callers |
| launch_scene | test_enforce_without_the_superclaude_command_is_not_checked | tests/skills/test_issue_orca_worktree.py | 2209 |  | def-line | 1 | callers |
| launch_scene | test_enforce_passes_a_held_chain_through_the_real_check | tests/skills/test_issue_orca_worktree.py | 2222 |  | def-line | 1 | callers |
| launch_scene | test_enforce_exempts_a_rendered_stage_block_from_the_route_floor | tests/skills/test_issue_orca_worktree.py | 2235 |  | def-line | 1 | callers |
| launch_scene | test_ir4_each_failing_condition_refuses_the_launch | tests/skills/test_issue_orca_worktree.py | 2425 |  | def-line | 1 | callers |
| launch_scene | test_ir4_a_missing_guard_command_refuses_the_launch | tests/skills/test_issue_orca_worktree.py | 2446 |  | def-line | 1 | callers |
| launch_scene | test_ir4_stale_registrations_name_the_force_flag | tests/skills/test_issue_orca_worktree.py | 2464 |  | def-line | 1 | callers |
| launch_scene | test_ir4_non_linux_host_is_refused | tests/skills/test_issue_orca_worktree.py | 2506 |  | def-line | 1 | callers |
| launch_scene | test_la7_launch_without_a_usable_worktree_record_calls_nothing | tests/skills/test_issue_orca_worktree.py | 2571 |  | def-line | 1 | callers |
| launch_scene | test_launch_adds_only_the_launch_result_file_to_the_source_directory | tests/skills/test_issue_orca_worktree.py | 2595 |  | def-line | 1 | callers |
| launch_scene | test_pr425_launch_record_never_follows_a_planted_temp_symlink | tests/skills/test_issue_orca_worktree.py | 2717 |  | def-line | 1 | callers |
| launch_scene | test_pr425_launch_is_remembered_when_the_issue_is_reclaimed_inside_the_worktree | tests/skills/test_issue_orca_worktree.py | 2730 |  | def-line | 1 | callers |
| launch_scene | test_pr425_launch_is_remembered_in_the_worktree_for_a_later_main_checkout_claim | tests/skills/test_issue_orca_worktree.py | 2753 |  | def-line | 1 | callers |
| launch_scene | test_pr425_a_replacement_worktree_does_not_inherit_the_old_launch_entry | tests/skills/test_issue_orca_worktree.py | 2767 |  | def-line | 1 | callers |
| launch_scene | test_pr425_round2_prompt_of_a_live_launch_is_kept | tests/skills/test_issue_orca_worktree.py | 2811 |  | def-line | 1 | callers |
| launch_scene | test_c9_handback_round_two_renders_past_a_kept_prompt | tests/skills/test_issue_orca_worktree.py | 2823 |  | def-line | 1 | callers |
| launch_scene | test_pr425_round2_prompt_is_rendered_again_for_a_replacement_worktree | tests/skills/test_issue_orca_worktree.py | 2844 |  | def-line | 1 | callers |
| launch_scene | test_pr425_round2_prompt_without_a_launch_entry_is_written | tests/skills/test_issue_orca_worktree.py | 2863 |  | def-line | 1 | callers |
| launch_scene | test_pr425_round3_a_tracked_older_prompt_blocks_the_launch | tests/skills/test_issue_orca_worktree.py | 2882 |  | def-line | 1 | callers |
| launch_scene | test_pr425_round3_an_untracked_older_prompt_blocks_the_launch_too | tests/skills/test_issue_orca_worktree.py | 2902 |  | def-line | 1 | callers |
| launch_scene | test_pr425_round3_a_missing_prompt_blocks_the_launch | tests/skills/test_issue_orca_worktree.py | 2912 |  | def-line | 1 | callers |
| launch_scene | test_pr425_round3_a_source_without_a_rendered_prompt_blocks_the_launch | tests/skills/test_issue_orca_worktree.py | 2921 |  | def-line | 1 | callers |
| launch_scene | test_pr425_round3_a_symlinked_prompt_blocks_the_launch | tests/skills/test_issue_orca_worktree.py | 2931 |  | def-line | 1 | callers |
| launch_scene | test_launch_from_a_detached_head_works_below_full_submit_and_fails_at_it | tests/skills/test_issue_orca_worktree.py | 3090 |  | def-line | 1 | callers |
| launch_scene | test_ws_the_file_exists_before_the_agent_starts_and_the_launch_accepts_it | tests/skills/test_issue_orca_worktree.py | 3430 |  | def-line | 1 | callers |
| launch_scene | test_ws_the_launch_fails_when_the_file_was_not_written_before_it | tests/skills/test_issue_orca_worktree.py | 3450 |  | def-line | 1 | callers |
| launch_scene | test_route_floor_refusal_stops_the_launch_before_anything_is_written | tests/skills/test_issue_orca_worktree.py | 3534 |  | def-line | 1 | callers |
| launch_scene | test_route_floor_pass_leaves_the_launch_as_before | tests/skills/test_issue_orca_worktree.py | 3548 |  | def-line | 1 | callers |
| launch_scene | test_route_floor_a_stale_worktree_copy_is_judged_not_the_source | tests/skills/test_issue_orca_worktree.py | 3569 |  | def-line | 1 | callers |
| launch_scene | test_route_floor_a_missing_superclaude_command_is_not_checked | tests/skills/test_issue_orca_worktree.py | 3583 |  | def-line | 1 | callers |
| launch_scene | test_route_floor_a_rendered_stage_block_passes_whatever_the_chain_is | tests/skills/test_issue_orca_worktree.py | 3594 |  | def-line | 1 | callers |
| launch_scene | test_route_floor_the_stub_is_called_with_the_three_worktree_copies | tests/skills/test_issue_orca_worktree.py | 3607 |  | def-line | 1 | callers |
| launch_scene | test_route_floor_the_level_and_submit_do_not_change_the_decision | tests/skills/test_issue_orca_worktree.py | 3626 |  | def-line | 1 | callers |
| launch_scene | test_route_floor_a_design_step_without_output_or_append_is_refused | tests/skills/test_issue_orca_worktree.py | 3646 |  | def-line | 1 | callers |
| launch_scene | test_route_floor_the_verb_handoff_create_and_launch_agree_on_a_held_chain | tests/skills/test_issue_orca_worktree.py | 3658 |  | def-line | 1 | callers |
| swap | _orca_as | tests/hooks/test_launch_level_guard.py | 167 |  | def-line | 1 | callers |

## Unmapped files

| file | reason |
|---|---|
| .dev/troubleshoot/diagnosability-rounds.json | not_indexed |
| docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md | not_indexed |
| docs/developer-guide/branch-protection.md | not_indexed |
| docs/developer-guide/release-pipeline.md | not_indexed |
| docs/user-guide/freshness-hooks.md | not_indexed |
| plugins/superclaude/hooks/scripts/launch-level-guard.sh | not_indexed |
| plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh | not_indexed |
| src/superclaude/hooks/scripts/launch-level-guard.sh | not_indexed |
| src/superclaude/hooks/scripts/require-orca-worktree-agent.sh | not_indexed |

## Limits

Production rows 0/1 shown, test rows 84/84 shown, no list truncated (largest list: launch_scene, 67 of 67 with limit 100). Call-site budget: verified 0, unresolved 84, dropped 1. The contract holds 0 dependent rows; 84 are only in this file.

## Degraded and fallbacks

- `graph:unresolved`: rows that were not confirmed at a call site; they are counted, not cited. Test rows are never confirmed (only the first production rows are).
- Status is `partial` because nine changed files are not indexed (shell, Markdown, JSON); no dependent row was invented for them.
- Transport note: readiness came from the MCP status tool; the definition, caller and impact lookups ran as the CLI JSON forms (`codegraph query|callers|impact ... --json`) in one batch against the same index.
