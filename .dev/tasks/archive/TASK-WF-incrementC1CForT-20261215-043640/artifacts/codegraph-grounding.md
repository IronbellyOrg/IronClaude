# Codegraph grounding

## Run state

- index_state: fresh at the readiness check (`codegraph_status`: 0 added, 0 modified, 0 removed since the index; no foreign-index message)
- checked_at: 2026-12-15T04:37Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- access: mcp (lookup tools listed)
- tokens: none. The symbols this plan touches are test helpers and a data file, so Grep and Read did the lookups; no graph row is cited.

## Resolved symbols

- `check_error_codes`, `EXPECTED_CODES`, `KIND_COUNTS`, `SECOND_FIELDS`, `ERROR_CODE_BREAKS`, `test_every_expected_code_is_named_once_with_its_exit_and_kind` in `tests/skills/iteration_clickup/test_data_files.py` (lines read directly).
- `READ_CONTRACT`, `_waves_ended`, `_approved`, `_facts_iteration`, `plan_hash`, `plan_projection`, `previous_projection` in `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py`.
- `_as_stop`, `_duplicate_scan` in `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py` (read only; the driver is not changed).
- `done_world`, `exit_of`, `FakeClickUp`, `http`, `TIMEOUT`, `MAX_WAIT_SECONDS` in `tests/skills/iteration_clickup/test_finish.py`, `fake_clickup.py`, `lib/clickup_api.py`.

## Dependents

- `data/error-codes.json` is read by `tests/skills/iteration_clickup/test_data_files.py`, `test_driver.py`, `test_config.py`, `test_intake.py`, `test_read.py` and others in that folder, by `lib/inputs.py` (exit only), and by `tests/skills/test_iteration_plan_protocol.py` (the planning skill's test module, not edited here; it must keep passing).
- The told sentence of each code is compared with `refs/errors.md` by `tests/skills/test_iteration_clickup_protocol.py`.
- The test name `test_router_name_and_allowed_tools_are_exact` has no caller; no reference found outside `.dev/`.

## Pre-check

Every file and line a task names exists at this commit: the six test files, the five ref and data files, the design page lines 125, 226, 235, 255, 1322 and the developer guide lines 1212, 1213, 1251. Task 5's helper names resolve. No dependent of a touched symbol was found that no task names.
