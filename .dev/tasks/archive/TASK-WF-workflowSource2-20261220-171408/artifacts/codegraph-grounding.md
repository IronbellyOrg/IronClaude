# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-20T17:15:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
- access: MCP (`codegraph_status`: 5440 files, 0 added, 0 modified, 0 removed since index)
- tokens: graph:empty for shell functions (`expand_rows`, `cmd_rows`, `build_rows`: shell scripts are not indexed); those come from Grep and Read.

## Resolved symbols

Shell (Grep and Read, `src/superclaude/skills/sc-release-testing-protocol/`):
- `scripts/common.sh` `expand_rows` (comment 405-406, function 407, `GnnC` branch 435-442).
- `scripts/file-tests.sh` header 63-67 and 87; `cmd_rows` 471 calls `expand_rows` at 500.
- `scripts/record.sh` `build_rows` 656-657 calls `expand_rows`; group capture at 672 (not edited).
- `scripts/run-test.sh` header 9; refusal case `R1 | A5 | G[0-9][0-9]C` at 101.
- `SKILL.md` reactions table: `TEMPLATE_BUILD` row 104.
- `refs/run.md` 7-12 ("Who runs a row"), 17 (SKIP counts as no result), 33 (merge reactions row clause).
- `refs/promote.md` 71 (person makes the version active and updates the test workspace).
- `refs/helpers.md` 36-40 (who starts a live session, stand-in, `GnnC` and waiver lines).
- `templates/catalogue.md` line 1 comment.

Step files (`docs/testing/release/`): `G01-routing-help.md` 68 (presence loop), 152-156 (Step 8), 206 (Step 13); `G06-pr-git-closeout.md` 17, 171, 295 (Step 5); `G15-freshness-hooks.md` 279-287 (Step 23); `G17-session-ccsession.md` Step 8, Step 14; `XC-cross-cutting.md` 232-368 (A5; 236, 249-273, 276, 289-291, 296-339, 342, 357, 364-366); `README.md` 20-24, 29, 80; `rehearsal.md` 79.

Python tests (`codegraph_search` and Grep):
- `tests/skills/test_release_testing_file_tests.py`: `DEFAULT_IDS` 887; `test_rows_rerun_finds_every_row_by_its_marker_and_creates_nothing` 1278; `test_rows_ignores_a_lookalike_of_another_author_or_another_parent` 1312; `test_rows_reads_a_paginated_sub_issue_list` 1338; `test_rows_a_created_row_that_is_not_listed_is_an_orphan` 1356; `test_rows_unset_counts_every_unset_line_and_exit_code_follows` 1468; `test_rows_a_failed_view_is_an_unset_for_type_label_and_body` 1521; plus the 13 tests the first plan named.
- `tests/skills/test_release_testing_e2e_install.py`: `test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts` 839 (list at 849-857).
- `tests/skills/test_release_testing_build_template.py`: `test_the_g01_presence_loop_lists_the_script_after_record_sh_and_keeps_its_expected_result` 1762 (asserts 1770-1777).
- `tests/skills/test_release_testing_protocol.py`: `test_the_run_md_merged_row_starts_one_build_per_cycle_for_merge_and_nothing_for_run` 1016 (pins 1032-1035); `test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_states` 1054 (pin 1086); asserts 1320-1321; `test_helpers_md_names_template_equals_only_with_a_template_build_full_form` 1104; `test_helpers_names_a5_as_needing_an_interactive_session_and_missing_without_one` 1503; `skill_files` 135-140 and the branch-word scans 596, 608.
- `tests/skills/test_release_testing_promote.py`: `BRANCH_WORDS` 448, script scan 469-477.
- `tests/skills/test_release_testing_record.py`: `BUILD_CATALOGUE` 1012, `ROW_NUMS` 1038.
- `tests/skills/test_release_testing_coverage.py`: `row_counts` 329, `test_the_catalogue_expands_to_the_expected_row_count` 438, sample at 638.
- `tests/skills/test_release_testing_step_files.py`: A5 checks 53, 55; `RUNBOOK_ADDITIONS` 622; `tier_c_group_rows` 941; seed-paragraph test 1008.

## Dependents

- `expand_rows`: callers `file-tests.sh cmd_rows` (500) and `record.sh build_rows` (657); tests `test_release_testing_file_tests.py`, `test_release_testing_record.py`, `test_release_testing_coverage.py`, `test_release_testing_run_test.py`.
- Script folder contents: `test_release_testing_e2e_install.py:849-857` (exact list), `test_release_testing_build_template.py:1770-1777` (G01 presence loop), `test_release_testing_protocol.py:596`, `:608` and `test_release_testing_promote.py:469-477` (branch-word scans).
- Removed skill prose: pins at `test_release_testing_protocol.py:1032-1035`, `:1086`, `:1104`, `:1320-1321`, `:1503`; `a5_problems` in `test_release_testing_step_files.py`.

## Pre-check

Run 2026-12-20, read-only (Grep, Read; no new readiness check):
- Files named by tasks: 32 checked, 0 missing (`live-session.sh` and `test_release_testing_live_session.py` are new files of Task 4).
- Test symbols named by tasks: 21 checked, 0 unresolved.
- Dependents of touched symbols that no task names: none found (the branch-word scans of `test_release_testing_protocol.py` and `test_release_testing_promote.py` are run in Tasks 4 to 6; `make verify-sync` exists).

Result: 0 missing, 0 unresolved, 0 unnamed dependents.
