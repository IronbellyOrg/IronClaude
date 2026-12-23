# Batch 30 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/cli/eval/fixtures/__init__.py` - Docstring-only package marker; no import of this package found. Harmless, but need unproven.
- [ ] `tests/cli/eval/test_eval_lifecycle.py` - [wiring] Test helper has `Callable | None = None` parameters (lines 236-237). Live pytest file; likely keep.

## Keep (verified legitimate)
- `tests/ci_support/test_record.py` - pyproject.toml:103 (testpaths, pytest-discovered)
- `tests/ci_support/test_record_xdist.py` - pyproject.toml:103; skips when the parallel test plugin (xdist) is missing
- `tests/ci_support/test_selection_check.py` - pyproject.toml:103
- `tests/ci_support/test_selection_inventory.py` - pyproject.toml:103
- `tests/ci_support/test_selection_lane.py` - pyproject.toml:103
- `tests/ci_support/test_selection_ledger.py` - pyproject.toml:103
- `tests/ci_support/test_selection_partition.py` - pyproject.toml:103
- `tests/ci_support/test_selection_report.py` - pyproject.toml:103
- `tests/ci_support/test_selection_trials.py` - pyproject.toml:103
- `tests/ci_support/test_serial_guard.py` - pyproject.toml:103
- `tests/ci_support/test_trial_manifests.py` - pyproject.toml:103
- `tests/cli/eval/__init__.py` - tests/cli/eval/conftest.py:1 (package `tests.cli.eval`); empty marker
- `tests/cli/eval/conftest.py` - pyproject.toml:103; shared fixtures loaded by pytest
- `tests/cli/eval/test_artifact_layout.py` - pyproject.toml:103
- `tests/cli/eval/test_artifact_reproducibility.py` - pyproject.toml:103
- `tests/cli/eval/test_atomic_setup.py` - pyproject.toml:103
- `tests/cli/eval/test_ban_import_rule.py` - pyproject.toml:103
- `tests/cli/eval/test_capability_classifications.py` - pyproject.toml:103
- `tests/cli/eval/test_capability_dataclass.py` - pyproject.toml:103
- `tests/cli/eval/test_capability_gates.py` - pyproject.toml:103
- `tests/cli/eval/test_capability_report.py` - pyproject.toml:103
- `tests/cli/eval/test_claude_process_adapter.py` - pyproject.toml:103
- `tests/cli/eval/test_config.py` - pyproject.toml:103
- `tests/cli/eval/test_containment.py` - pyproject.toml:103
- `tests/cli/eval/test_coverage_gate.py` - pyproject.toml:103
- `tests/cli/eval/test_coverage_gate_integration.py` - pyproject.toml:103
- `tests/cli/eval/test_defense_in_depth.py` - pyproject.toml:103
- `tests/cli/eval/test_describe.py` - pyproject.toml:103
- `tests/cli/eval/test_disk_budget.py` - pyproject.toml:103
- `tests/cli/eval/test_doctor.py` - pyproject.toml:103
- `tests/cli/eval/test_doctor_version.py` - pyproject.toml:103
- `tests/cli/eval/test_eval_context.py` - pyproject.toml:103
- `tests/cli/eval/test_eval_group.py` - pyproject.toml:103
- `tests/cli/eval/test_eval_id_regex.py` - pyproject.toml:103
- `tests/cli/eval/test_eval_outcome.py` - pyproject.toml:103
- `tests/cli/eval/test_eval_result.py` - pyproject.toml:103
- `tests/cli/eval/test_eval_run.py` - pyproject.toml:103
- `tests/cli/eval/test_exit_codes.py` - pyproject.toml:103
- `tests/cli/eval/test_expect_duration.py` - pyproject.toml:103
- `tests/cli/eval/test_expect_exit_code.py` - pyproject.toml:103
- `tests/cli/eval/test_expect_failure.py` - pyproject.toml:103
- `tests/cli/eval/test_expect_file.py` - pyproject.toml:103
- `tests/cli/eval/test_expect_jsonl.py` - pyproject.toml:103
- `tests/cli/eval/test_expect_primitives.py` - pyproject.toml:103
- `tests/cli/eval/test_expect_result.py` - pyproject.toml:103
- `tests/cli/eval/test_expect_settings_json.py` - pyproject.toml:103
- `tests/cli/eval/test_expect_stdio.py` - pyproject.toml:103
- `tests/cli/eval/test_hard_guard_real_home.py` - pyproject.toml:103

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 2 | KEEP: 48 | .gitignore: 0
- Not checked: tests were not run; test files were judged from their opening lines and pattern searches.
