# Batch 36 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/hooks/__init__.py` — package imported at tests/hooks/test_launch_level_guard_l2_tokens.py:13
- `tests/hooks/fixtures/launch_level/live_probe.py` — loaded by path at tests/hooks/test_launch_job_identity.py:1572
- `tests/hooks/fixtures/launch_level/ob_ctx_check.py` — loaded by path at tests/hooks/test_ob_ctx_check.py:9
- `tests/hooks/git_mode.py` — imported at tests/hooks/test_ask_format_check.py:19
- `tests/hooks/test_ask_format_check.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_ask_format_check_registration.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_auggie_first.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_auggie_flag_clear_mcp_prefix.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_block_bare_python.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_block_detached_background.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_estimate_agent_guard.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_freshness_pre_edit_create_case.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_freshness_subagent_start_policy.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_git_mode.py` — pytest collects it (pyproject.toml:103); tests the helper tests/hooks/git_mode.py
- `tests/hooks/test_launch_job_identity.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_launch_level_guard.py` — pytest collects it (pyproject.toml:103); imported at tests/hooks/test_launch_level_guard_l2_tokens.py:14
- `tests/hooks/test_launch_level_guard_l2_tokens.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_launch_level_guard_registration.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_launch_level_guard_with_identity.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_launch_level_guard_worker.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_launch_level_observations.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_launch_level_pre_push.py` — pytest collects it (pyproject.toml:103); imported at tests/hooks/test_launch_level_guard_l2_tokens.py:13
- `tests/hooks/test_launch_level_pre_push_probes.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_launch_level_pre_push_records.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_ob_ctx_check.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_pragmatic_subagent.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_require_orca_worktree_agent.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_require_orca_worktree_agent_governed.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_worker_stop_guard.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_worker_stop_guard_block.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_worker_stop_guard_cap.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_worker_stop_guard_identity.py` — pytest collects it: pyproject.toml:103
- `tests/hooks/test_worker_stop_guard_registration.py` — pytest collects it: pyproject.toml:103
- `tests/identity/__init__.py` — makes the relative import at tests/identity/test_no_typed_names.py:15 work
- `tests/identity/conftest.py` — shared test setup that pytest loads automatically: pyproject.toml:103
- `tests/identity/test_ci_trial_workflow.py` — pytest collects it (pyproject.toml:103); cited at .github/workflows/ci-trial.yml:7
- `tests/identity/test_github_files_and_floors.py` — pytest collects it (pyproject.toml:103); imported at tests/identity/test_no_typed_names.py:15
- `tests/identity/test_no_typed_names.py` — pytest collects it: pyproject.toml:103
- `tests/identity/test_roles_file.py` — pytest collects it: pyproject.toml:103
- `tests/identity/test_split_graph_wired.py` — pytest collects it: pyproject.toml:103
- `tests/identity/test_staging_parity.py` — pytest collects it: pyproject.toml:103
- `tests/identity/test_workflow_aggregators.py` — pytest collects it: pyproject.toml:103
- `tests/integration/__init__.py` — package marker for a folder under pytest's test path: pyproject.toml:103
- `tests/integration/test_pytest_plugin.py` — pytest collects it: pyproject.toml:103
- `tests/issue_pipeline/__init__.py` — package imported at tests/issue_pipeline/test_pending_list_cli.py:20
- `tests/issue_pipeline/test_approval_concurrency.py` — pytest collects it: pyproject.toml:103
- `tests/issue_pipeline/test_approval_crash.py` — pytest collects it: pyproject.toml:103
- `tests/issue_pipeline/test_approval_line.py` — pytest collects it: pyproject.toml:103
- `tests/issue_pipeline/test_approval_record.py` — pytest collects it: pyproject.toml:103
- `tests/issue_pipeline/test_brief.py` — pytest collects it: pyproject.toml:103

## Add to .gitignore
- none

## Remaining / Not Audited
- none (only the top of each file was read; tests were not run; the test skip list names none of these folders)

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
