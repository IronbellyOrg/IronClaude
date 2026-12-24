# Codegraph grounding: TASK-WF-designSpec-20261224-004032

## Run state

- index_state: fresh
- checked_at: 2026-12-24T00:33:41Z (no product code changed since)
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1715
- access: mcp
- tokens: none
- code commit read: ac7e461bf
- replaces: TASK-WF-designSpec-20261224-003316 (archived): the owner added the two-organization rule after its review

## Resolved symbols

Paths under `src/superclaude/cli/issue_watch/` unless stated.

- `cycle.py`: `load_config` (246), `validate_setup` (493), `load_approvers` (605), `approver_policy` (654), `roster_report` (681), `_LastResult` (965), `_Cycle._steps` (1208)
- `defaults.py`: `BUILTIN_ALLOWED_OWNERS` (36), `load_defaults` (120)
- `repos.py`: `list_repos` (106)
- `first_run.py`: `STEPS` (47), `first_run` (184); `generate.py`: `ensure_config` (175)
- `dispatch.py`: `SKIP_REASONS` (66), `_enabled` (212), `run_sweep` (350)
- `cli.py`: `check_config_command` (333), `_report` (552)
- `src/superclaude/cli/issue_pipeline/cli.py`: `_static_approver_ids` (682)
- `scripts/worktree_cleanup.py`: `OWNERS` (86), run with `uv run --no-project`

## Dependents

- `load_config`: `first_run`, `_enable`, `failed_step`, `ensure_config`, `run_sweep`, `_opened_this_sweep`, `_child_next_permitted`, `cli._load_config`, `_load_stage_inputs`, `_load_pending_inputs`, `_load_claim_inputs`
- `load_approvers`: `first_run`, `check_config_command`, `_static_approver_ids`, `_Cycle._load_source_approvers`
- `approver_policy`: `_load_stage_inputs`, `_load_claim_inputs`, `_roster_read_lines`, `_Cycle._steps`
- `roster_report`: `first_run`, `check_config_command`
- `list_repos`: `run_sweep`; `load_defaults`: the `run-all` command (Grep before editing)

## Pre-check

- Files and symbols the nine tasks name exist (Grep and Read at ac7e461bf).
- Test dependents: `tests/issue_watch/test_dispatch.py:636-721` (skip reasons), `test_first_run.py:163,196,364` (step lists), `test_cycle.py:6191` `_OTHER_REPO`.
- Count: 9 tasks checked, 0 missing files, 0 unresolved symbols.
