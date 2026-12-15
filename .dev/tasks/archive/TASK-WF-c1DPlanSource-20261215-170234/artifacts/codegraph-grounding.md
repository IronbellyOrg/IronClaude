# Codegraph grounding

## Run state

- index_state: fresh (`codegraph_status` at the start of Wave 1: 0 added, 0 modified, 0 removed since the index; last file indexed 2026-12-15T15:58:23Z); access mcp. Tokens: none.
- checked_at: 2026-12-15T17:02Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- The symbols this plan touches are Markdown and JSON text, test helpers and one driver function that is only read (`_feature_files`), so Glob, Grep and Read did the lookups; no graph row is cited.

## Resolved symbols

- `READ_CONTRACT`, `unwritten_keys`, `_files_under` (line 325), `plan_hash` (line 346) in `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py`.
- `_feature_files` (line 2328) and its use in the text step (line 2459) in `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py` (read only); `write_contract` (line 770) in `scripts/lib/state.py` (read only).
- `check_read_section`, `READ_SECTION_BREAKS`, `_read_section`, `_read_blocks`, `RETURN_CONTRACT_REF` in `tests/skills/iteration_clickup/test_inputs_contract.py`; `load_iterclick`, `load_lib`, `REPO`, `SKILL` in `tests/skills/iteration_clickup/loader.py`.
- `check_error_codes`, `EXPECTED_CODES`, `ERROR_CODE_BREAKS` in `tests/skills/iteration_clickup/test_data_files.py`.
- The told-versus-data comparison in `tests/skills/test_iteration_clickup_protocol.py`.

## Dependents

- `data/error-codes.json` is read by the tests of `tests/skills/iteration_clickup/`, by `scripts/iterclick.py` (`_CODES`, kind and exit) and by `tests/skills/test_iteration_clickup_protocol.py` (told cells against `refs/errors.md`). A reworded told sentence must be equal in `refs/errors.md`.
- `refs/return-contract.md` is parsed by `check_read_section` (`### <file>` headings, `- read:` and `- not read:` bullets of backticked tokens); the layout stays.
- The existing behaviour test of the feature files is `test_a_run_whose_planning_folder_has_feature_files_passes_only_those_that_exist` in `tests/skills/iteration_clickup/test_texts_verbs.py`; `test_inputs_contract.py` already pins `inputs.unwritten_keys()`.
- No test reads `docs/designs/sc-iteration-clickup.md` (grep of `tests/` finds none).

## Pre-check

Checked by Glob, Grep and Read (no graph row cited). Every file and symbol the tasks name exists at head `519bba5da`, except one: the plan first named `tests/skills/test_frontmatter_delimiters.py`, which is `tests/commands/test_frontmatter_delimiters.py`; Task 9 was corrected. The recorded run `.dev/tasks/done/TASK-WF-incrementC1Cv2-20261215-055028/artifacts/t11-tests.log` and the C-1c merged verdict exist. The existing failing-case dict `ERROR_CODE_BREAKS` is a dict of lambdas over the list of codes (Task 6 follows that form). No dependent of a touched symbol was found that no task names.
