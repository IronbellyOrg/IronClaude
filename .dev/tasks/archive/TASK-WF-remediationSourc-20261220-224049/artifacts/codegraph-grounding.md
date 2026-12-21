# Codegraph grounding

## Run state

- index_state: fresh (MCP status: changes since index 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-20T22:39:22Z (the readiness check of the troubleshoot run that wrote the source; this workflow run reuses it and adds no second check)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1363
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1363
- access: mcp
- tokens: graph:ambiguous (the name `policy_of` also names a test helper at tests/issue_pipeline/test_membership_parity.py:154; the sweep definition was selected by file)

## Resolved symbols

- `_freeze_codes` at src/superclaude/cli/sweep/classify.py:189-190 (codegraph_search and Read)
- `policy_of` at src/superclaude/cli/sweep/classify.py:528-540 (codegraph_search with file, Read)
- `_rule_waiting_signal` at src/superclaude/cli/sweep/classify.py:293-315
- `_stop_codes` at src/superclaude/cli/sweep/classify.py:184-186, `_RESUME_CODE` at :104, `_RULING_HALT_CODES` at :105
- `classify_all` at src/superclaude/cli/sweep/classify.py:1036 (calls `policy_of` at :1111 and :1140)
- tests: `test_resume_needed_alone_is_not_a_frozen_plan` at tests/sweep/test_classify.py:444, `test_policy_of_is_independent_of_the_class` at :461 (parameters at :450-460), `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` at :2207

## Dependents

Direct callers (codegraph_callers, call sites read and confirmed):

- `_freeze_codes` is called by `_rule_waiting_signal` (classify.py:305) and `policy_of` (classify.py:533).
- `policy_of` is called by `classify_all` (classify.py:1111 and :1140), by the tests tests/sweep/test_classify.py:444 and :461 and by tests/sweep/test_report.py (helper at :209).

Dependents of the `policy` value (the field, read by name; Grep confirmed): src/superclaude/cli/sweep/report.py:652 and :1028, src/superclaude/cli/sweep/models.py:397, src/superclaude/cli/coord_watch/observation.py:109, src/superclaude/cli/observe/view.py:766. None needs an edit: the value set stays `frozen` or none.

Impact (depth 2, impact report in the troubleshoot folder): `policy_of` reaches 84 symbols, almost all tests that run the sweep; `_freeze_codes` reaches 12. Production reach is `classify_all` and, through it, src/superclaude/cli/sweep/module.py (`classify_step`, line 66) and commands.py.

## Pre-check

Run after the plan passed the gate (read-only; the plan was not edited):

- Files named by the tasks exist: src/superclaude/cli/sweep/classify.py and tests/sweep/test_classify.py (both read this run).
- Symbols named by the tasks resolve: `_freeze_codes` (:189), `policy_of` (:528), `_rule_waiting_signal` (:293), `_stop_codes` (:184), `_RESUME_CODE` (:104), `_RULING_HALT_CODES` (:105), `classify_all` (:1036); test names at tests/sweep/test_classify.py:444, :461 and :2207, and the helpers `row`, `contract`, `orca`, `make_ctx`, `run`, `sweep_input`, `wtree` and `by_id` used by the existing tests nearby.
- Dependents of the touched symbols that no task edits and that need no edit: classify_all (:1111, :1140), report.py:652 and :1028, models.py:397, coord_watch/observation.py:109, observe/view.py:766, sweep/module.py:66; the value set stays `frozen` or none.
- Unnamed dependents that could break: none found; tests/sweep/test_report.py builds rows through the classifier and is run by Task 5 (`uv run pytest tests/sweep -q`).
- Result: 5 tasks, 0 unresolved names, 0 unnamed production dependents. No `graph:*` note beyond `graph:ambiguous` for the second `policy_of` definition in a test helper.
