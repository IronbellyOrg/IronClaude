# Codegraph grounding

## Run state

- index_state: fresh at the readiness check of the first plan of this increment (`codegraph_status`: no changes since the index); access mcp. Tokens: none. The symbols this plan touches are test helpers and data files, so Grep and Read did the lookups; no graph row is cited.
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1

## Resolved symbols

- `check_error_codes`, `EXPECTED_CODES`, `KIND_COUNTS`, `SECOND_FIELDS`, `ERROR_CODE_BREAKS` in `tests/skills/iteration_clickup/test_data_files.py`.
- `READ_CONTRACT`, `_waves_ended`, `_approved`, `_facts_iteration`, `plan_hash`, `plan_projection`, `previous_projection` in `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py`.
- `_as_stop`, `_duplicate_scan` (about line 3328), its caller (about line 3611) in `scripts/iterclick.py` (read only).
- `done_world`, `exit_of`, `FakeClickUp`, `http`, `TIMEOUT` in `tests/skills/iteration_clickup/`; `MAX_WAIT_SECONDS` in `lib/clickup_api.py`.

## Dependents

- `data/error-codes.json` is read by the tests of `tests/skills/iteration_clickup/`, by `lib/inputs.py` (exit only) and by `tests/skills/test_iteration_clickup_protocol.py`. The planning skill's test module `tests/skills/test_iteration_plan_protocol.py` reads the planning skill's own error-codes file, not this one (review finding, settled in the first review).
- The told sentence of each code is compared with `refs/errors.md` by `tests/skills/test_iteration_clickup_protocol.py`.

## Pre-check

Every file and line a task names exists at this commit (checked by the first review's reviewers and re-read by its evidence validator). No dependent of a touched symbol was found that no task names.
