# Codegraph grounding

## Run state

- index_state: fresh (status call at 2026-11-30T21:20Z: 0 added, 0 modified, 0 removed; latest file indexed 2026-11-30T21:10:31Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-915
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-915
- access mode: MCP

## Resolved symbols

The plan changes one Markdown page and adds scripts and data under the package `artifacts/`. No Python symbol is changed. Files read directly (Grep, Read): `docs/reference/model-aliases.md` (section "Agent-call limit and agent-file route" starts at line 60), `tests/skills/test_model_alias_policy.py` (`MODEL_ID_LOCATIONS` line 39, `OWNER_MODEL_PINS` line 34, `test_mapping_document_states_the_exports_and_tiers_exist` line 269).

## Dependents

`tests/skills/test_model_alias_policy.py::test_mapping_document_states_the_exports_and_tiers_exist` reads `docs/reference/model-aliases.md`; Task 3 and Task 4 must keep it passing. No other test reads the page (not looked up through codegraph, which indexes code symbols, not Markdown).

## Pre-check

Checked 2026-11-30 with test -e and Read: every repo file the plan names exists (`docs/reference/model-aliases.md`, `tests/skills/test_model_alias_policy.py`, `.dev/issues/915/part2/probe-evidence.md`, `.dev/issues/915/part2/smoke-proxy-window.log`); six scratch agent files exist (the seventh is written by Task 2); no Python symbol is changed, so no unnamed dependents. 4 tasks, 0 gaps.
