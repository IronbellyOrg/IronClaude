# Batch 37 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/issue_watch/conftest.py`: [wiring] Shared test fakes, in use; constructor takes optional callables defaulting to None (lines 274-280). No deletion case.

## Keep (verified legitimate)
- `tests/issue_pipeline/test_claim_status.py`: pyproject.toml:103 (pytest discovers it)
- `tests/issue_pipeline/test_complete.py`: pyproject.toml:103; imported by tests/issue_pipeline/test_complete_cli.py:13
- `tests/issue_pipeline/test_complete_cli.py`: pyproject.toml:103
- `tests/issue_pipeline/test_discover.py`: pyproject.toml:103; imported by tests/issue_pipeline/test_pending_list_cli.py:20
- `tests/issue_pipeline/test_handoff.py`: pyproject.toml:103
- `tests/issue_pipeline/test_handoff_cli.py`: pyproject.toml:103
- `tests/issue_pipeline/test_handoff_concurrency.py`: pyproject.toml:103
- `tests/issue_pipeline/test_handoff_crash.py`: pyproject.toml:103
- `tests/issue_pipeline/test_membership_parity.py`: pyproject.toml:103
- `tests/issue_pipeline/test_pending_list_cli.py`: pyproject.toml:103
- `tests/issue_pipeline/test_plan_hash.py`: pyproject.toml:103
- `tests/issue_pipeline/test_publish_ok.py`: pyproject.toml:103
- `tests/issue_pipeline/test_reads.py`: pyproject.toml:103
- `tests/issue_pipeline/test_release.py`: pyproject.toml:103
- `tests/issue_pipeline/test_release_docs.py`: pyproject.toml:103
- `tests/issue_pipeline/test_route_floor.py`: pyproject.toml:103; imported by tests/issue_pipeline/test_handoff_cli.py:16
- `tests/issue_pipeline/test_route_floor_start_rule.py`: pyproject.toml:103
- `tests/issue_pipeline/test_stage_predicates.py`: pyproject.toml:103
- `tests/issue_pipeline/test_stage_status.py`: pyproject.toml:103
- `tests/issue_pipeline/test_stage_steps.py`: pyproject.toml:103
- `tests/issue_pipeline/test_start_fault.py`: pyproject.toml:103
- `tests/issue_pipeline/test_steps_check_cli.py`: pyproject.toml:103
- `tests/issue_watch/__init__.py`: empty package marker; needed for the import at tests/issue_pipeline/test_claim_status.py:19
- `tests/issue_watch/test_approvers_repo_files.py`: pyproject.toml:103
- `tests/issue_watch/test_audit.py`: pyproject.toml:103
- `tests/issue_watch/test_audit_reader.py`: pyproject.toml:103
- `tests/issue_watch/test_auto_retry_gate.py`: pyproject.toml:103; docstring calls the live-test document missing, but the index shows it exists
- `tests/issue_watch/test_cli.py`: pyproject.toml:103
- `tests/issue_watch/test_cli_e2e.py`: pyproject.toml:103
- `tests/issue_watch/test_concurrency.py`: pyproject.toml:103
- `tests/issue_watch/test_crash_injection.py`: pyproject.toml:103
- `tests/issue_watch/test_cycle.py`: pyproject.toml:103
- `tests/issue_watch/test_defaults.py`: pyproject.toml:103
- `tests/issue_watch/test_dispatch.py`: pyproject.toml:103
- `tests/issue_watch/test_find_orca_parity.py`: pyproject.toml:103
- `tests/issue_watch/test_first_run.py`: pyproject.toml:103
- `tests/issue_watch/test_generate.py`: pyproject.toml:103
- `tests/issue_watch/test_github.py`: pyproject.toml:103
- `tests/issue_watch/test_launch.py`: pyproject.toml:103
- `tests/issue_watch/test_marker_contract.py`: pyproject.toml:103
- `tests/issue_watch/test_membership_single_path.py`: pyproject.toml:103
- `tests/issue_watch/test_module_boundaries.py`: pyproject.toml:103
- `tests/issue_watch/test_no_shell.py`: pyproject.toml:103
- `tests/issue_watch/test_no_text.py`: pyproject.toml:103
- `tests/issue_watch/test_origin_parity.py`: pyproject.toml:103
- `tests/issue_watch/test_predicates.py`: pyproject.toml:103
- `tests/issue_watch/test_record.py`: pyproject.toml:103
- `tests/issue_watch/test_repo_init.py`: pyproject.toml:103
- `tests/issue_watch/test_repos.py`: pyproject.toml:103

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
