# Codegraph grounding: TASK-WF-designSpec-20261224-003316

## Run state

- index_state: fresh
- checked_at: 2026-12-24T00:33:41Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1715
- access: mcp
- tokens: none
- code commit read: ac7e461bf

## Resolved symbols

Paths under `src/superclaude/cli/issue_watch/` unless stated.

- `cycle.py`: `load_config` (246), `_approvers_source` (225), `validate_setup` (493), `load_approvers` (605), `approver_policy` (654), `roster_report` (681), `_roster_read_lines` (722), `_LastResult` (965), `_Cycle._steps` (1208), `_Cycle._login_step` (1277)
- `predicates.py`: `ApproverPolicy` (238), `verdict` (298)
- `first_run.py`: `STEPS` (47), `failed_step` (96), `first_run` (184)
- `generate.py`: `ensure_config` (175)
- `dispatch.py`: `SKIP_REASONS` (66), `run_sweep` (350)
- `cli.py`: `check_config_command` (333), `_report` (552), `run_all_command` (621)
- `github.py`: `rate_limit_wait` (679), `approver_snapshot` (1072)
- `src/superclaude/cli/issue_pipeline/cli.py`: `_static_approver_ids` (682)

## Dependents

- `load_config` (62 callers): `first_run`, `_enable`, `failed_step`, `ensure_config`, `run_sweep`, `_opened_this_sweep`, `_child_next_permitted`, `cli._load_config`, `issue_pipeline` `_load_stage_inputs`, `_load_pending_inputs`, `_load_claim_inputs`; tests in `tests/issue_watch/`
- `load_approvers`: `first_run`, `check_config_command`, `_static_approver_ids`, `_Cycle._load_source_approvers`
- `validate_approvers` (34 callers, 20 listed): `validate_setup`, `load_approvers`, `approvers_summary`, `_static_approver_ids`, and tests
- `approver_policy`: `_load_stage_inputs`, `_load_claim_inputs`, `_roster_read_lines`, `_Cycle._steps`
- `roster_report`: `first_run`, `check_config_command`
- `ensure_config` (the `issue_watch` one): `run_sweep`; `tests/issue_watch/test_generate.py`
- `first_run`: `run_sweep`; `tests/issue_watch/test_first_run.py`
- `_static_approver_ids`: `_load_stage_inputs`, `_load_claim_inputs`

## Pre-check
