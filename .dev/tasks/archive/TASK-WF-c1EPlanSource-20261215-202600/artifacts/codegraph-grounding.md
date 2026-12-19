# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed; 5857 files)
- checked_at: 2026-12-15T20:26:06Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- access: mcp
- tokens: none (markdown and JSON files of the task are not indexed; Grep and Read are the floor for them)

## Resolved symbols

- `check_error_codes` (tests/skills/iteration_clickup/test_data_files.py:129): data-file check with the closed list of told claims the skill cannot back. Callers (same file): `test_error_codes_file_is_clean`, `_codes`, `test_a_new_valid_code_in_the_data_and_the_expected_table_is_not_a_problem`, `test_the_true_nothing_is_sent_sentences_are_not_flagged`.
- `check_error_codes` (tests/skills/test_iteration_clickup_protocol.py:312): the three-place comparison (the Codes column of the Error handling table of SKILL.md, refs/errors.md, data/error-codes.json). Callers: `test_the_codes_agree_in_the_matrix_the_ref_and_the_data` and the paired negatives `test_a_changed_cell_in_the_error_table_fails`, `test_a_code_dropped_from_the_error_table_fails`.
- `check_read_section` (tests/skills/iteration_clickup/test_inputs_contract.py): callers `test_the_return_contract_ref_states_what_the_contract_says_per_file` and `test_the_read_section_check_fails_on`.
- `RESUMABLE`, `_block_run`, `refuse_if_blocked`, `_next` in src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py (read in full for the plan source).

## Dependents

- A told, meaning or steps cell of src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json and its row of refs/errors.md must stay equal (the protocol test compares them); the SKILL.md Error handling table lists the codes in its Codes column.
- The phrases of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` (test_data_files.py) may not appear in a told or meaning cell: after its retries, nothing was written, nothing more was written, nothing was sent.

## Pre-check

Checked 2026-12-15 (Grep and Read floor; the files are markdown and JSON): all 23 files the plan names exist (SKILL.md, data/error-codes.json, nine refs, the design page and its tracked copy, seven tests, the two lists, the result stub). Symbols resolved: `RESUMABLE` (iterclick.py:652), `refuse_if_blocked` (:826), `_block_run` (:2578), `write_contract` (lib/state.py:771), `check_read_section` (test_inputs_contract.py:486), `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` (test_data_files.py:61). Dependents no task names: `tests/skills/iteration_clickup/test_driver.py` and `test_read.py` may quote driver output, not the cells, so Task 10 runs the whole folder.
