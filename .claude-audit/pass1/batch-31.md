# Batch 31 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/cli/eval/test_mcp_retry_once.py`: [wiring] live pytest test; test helper has optional callable defaulting to None (line 237).
- [ ] `tests/cli/eval/test_pty_lifecycle.py`: [wiring] live pytest test; test helper has optional callable defaulting to None (line 308).
- [ ] `tests/cli/eval/test_runner_class.py`: [wiring] live pytest test; test helper has optional callable defaulting to None (line 194).
- [ ] `tests/cli/eval/test_signal_handling.py`: [wiring] live pytest test; test helper has optional callable defaulting to None (line 389).
- [ ] `tests/cli/reflect/fixtures/__init__.py`: empty package marker; only Python file under `fixtures`; no imports found outside `.dev/` records.

## Keep (verified legitimate)
- `tests/cli/eval/test_home_isolation.py`: pyproject.toml:103 (pytest testpaths)
- `tests/cli/eval/test_home_isolation_extend.py`: pyproject.toml:103
- `tests/cli/eval/test_hook_adapter.py`: pyproject.toml:103
- `tests/cli/eval/test_isolation_dataclass.py`: pyproject.toml:103
- `tests/cli/eval/test_list.py`: pyproject.toml:103
- `tests/cli/eval/test_no_mcp_skip.py`: pyproject.toml:103
- `tests/cli/eval/test_no_pty_exclusion.py`: pyproject.toml:103
- `tests/cli/eval/test_no_shared_state.py`: pyproject.toml:103
- `tests/cli/eval/test_orchestrator.py`: pyproject.toml:103
- `tests/cli/eval/test_panel_slots.py`: pyproject.toml:103; reads `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`, so `.dev` cleanup must keep that file.
- `tests/cli/eval/test_parallel_15.py`: pyproject.toml:103
- `tests/cli/eval/test_path_containment.py`: pyproject.toml:103
- `tests/cli/eval/test_path_traversal.py`: pyproject.toml:103
- `tests/cli/eval/test_perf_home_setup.py`: pyproject.toml:103
- `tests/cli/eval/test_perf_resource_bounds.py`: pyproject.toml:103
- `tests/cli/eval/test_pty_driver.py`: pyproject.toml:103
- `tests/cli/eval/test_pty_stream.py`: pyproject.toml:103
- `tests/cli/eval/test_reporter.py`: pyproject.toml:103
- `tests/cli/eval/test_reporter_contract.py`: pyproject.toml:103
- `tests/cli/eval/test_retention_policy.py`: pyproject.toml:103
- `tests/cli/eval/test_retry_policy.py`: pyproject.toml:103
- `tests/cli/eval/test_run_report.py`: pyproject.toml:103
- `tests/cli/eval/test_run_summary.py`: pyproject.toml:103
- `tests/cli/eval/test_schema_id_rejection.py`: pyproject.toml:103
- `tests/cli/eval/test_schema_load.py`: pyproject.toml:103
- `tests/cli/eval/test_schema_validate.py`: pyproject.toml:103
- `tests/cli/eval/test_scratch_root_allowlist.py`: pyproject.toml:103
- `tests/cli/eval/test_scratch_root_policy.py`: pyproject.toml:103
- `tests/cli/eval/test_scratch_snapshot_race.py`: pyproject.toml:103
- `tests/cli/eval/test_single_command.py`: pyproject.toml:103
- `tests/cli/eval/test_suite_loader.py`: pyproject.toml:103
- `tests/cli/eval/test_suite_runtime.py`: pyproject.toml:103
- `tests/cli/eval/test_summary_schema.py`: pyproject.toml:103
- `tests/cli/eval/test_symlink_attacks.py`: pyproject.toml:103
- `tests/cli/eval/test_tavily_eval_capability.py`: pyproject.toml:103
- `tests/cli/eval/test_validation_commands.py`: pyproject.toml:103
- `tests/cli/reflect/__init__.py`: tests/cli/reflect/test_base_precedence.py:20 (relative import needs the package)
- `tests/cli/reflect/conftest.py`: tests/cli/reflect/test_base_precedence.py:20
- `tests/cli/reflect/test_base_precedence.py`: pyproject.toml:103
- `tests/cli/reflect/test_classify_fix.py`: pyproject.toml:103
- `tests/cli/reflect/test_claudeprocess_reflect_children_restricted.py`: pyproject.toml:103
- `tests/cli/reflect/test_cli_smoke.py`: pyproject.toml:103
- `tests/cli/reflect/test_contract_fallback_metadata.py`: pyproject.toml:103
- `tests/cli/reflect/test_contract_status_cli.py`: pyproject.toml:103
- `tests/cli/reflect/test_docs_cli_parity.py`: pyproject.toml:103

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0
