# Batch 28 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete

## Need Decision
- [ ] `tests/audit-trail/__init__.py` — Empty package marker, no references found; removing it could change how pytest names modules in this hyphenated folder.
- [ ] `tests/audit/fixtures/__init__.py` — Package marker; only dependent found is the relative import in `consumer.py`, itself unused.
- [ ] `tests/audit/fixtures/broken_registry.py` — [wiring] Sample handler lookup tables; no code reading it found, since wiring tests write their own temporary files.
- [ ] `tests/audit/fixtures/consumer.py` — Sample caller of `unwired_callable.py`; no test or loader reading it found.
- [ ] `tests/audit/fixtures/execution_context/__init__.py` — Empty marker in a folder of Markdown samples read by file path; no import found.
- [ ] `tests/audit/fixtures/project_with_providers/handlers/__init__.py` — [wiring] In `handlers/`; part of the sample project analysed at `tests/audit/test_wiring_gate.py:341`.
- [ ] `tests/audit/fixtures/project_with_providers/handlers/orphan_handler.py` — [wiring] In `handlers/`; deliberately unimported sample, needed by `tests/audit/test_wiring_gate.py:348`.
- [ ] `tests/audit/fixtures/project_with_providers/handlers/used_handler.py` — [wiring] In `handlers/`; imported by `core/app.py:3` and checked at `tests/audit/test_wiring_gate.py:359`.
- [ ] `tests/audit/fixtures/syntax_error.py` — Deliberately broken sample; only lint exclusion `pyproject.toml:176` names it, and no test reading it found.
- [ ] `tests/audit/fixtures/unwired_callable.py` — [wiring] Optional callback defaulting to None; only `consumer.py:3` imports it, no test reading it found.
- [ ] `tests/audit/fixtures/valid_registry.py` — [wiring] Sample handler lookup table; no code reading it found.

## Keep (verified legitimate)
- `tests/asks/test_module_relay.py` — pytest-discovered: pyproject.toml:103
- `tests/asks/test_reopen_relay.py` — pytest-discovered: pyproject.toml:103
- `tests/asks/test_run_discovery.py` — pytest-discovered: pyproject.toml:103; tests/lifecycle/conftest.py:29
- `tests/asks/test_sentinel_pins.py` — pytest-discovered: pyproject.toml:103; tests/engine/test_callsite_inventory.py:33
- `tests/asks/test_spec_examples.py` — pytest-discovered: pyproject.toml:103; docs/reference/decision-ledger.md:3
- `tests/audit-trail/audit_writer.py` — tests/audit-trail/conftest.py:14
- `tests/audit-trail/conftest.py` — supplies `audit_trail` fixture used at tests/audit-trail/test_audit_writer.py:197
- `tests/audit-trail/test_audit_writer.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/__init__.py` — tests/audit/test_dnsp_dedup_collapse.py:60 imports through the `tests.audit` package
- `tests/audit/_halt_emitter.py` — tests/audit/test_monotonicity_halt_F_5_5_5.py:50
- `tests/audit/fixtures/project_with_providers/core/__init__.py` — sample project analysed: tests/audit/test_wiring_gate.py:341
- `tests/audit/fixtures/project_with_providers/core/app.py` — sample project analysed: tests/audit/test_wiring_gate.py:341
- `tests/audit/test_ac_validation.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_agent_regression.py` — pytest-discovered: pyproject.toml:103; docs/developer-guide/agent-dispositions.md:19
- `tests/audit/test_already_tracked.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_anti_lazy.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_artifact_emitter.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_auto_config.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_axis_column_populated.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_batch_decomposer.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_batch_retry.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_benchmark.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_budget.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_budget_caveat.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_checkpoint.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_classification.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_concurrent_isolation.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_consolidation.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_coverage.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_credential_scanner.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_dead_code.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_dependency_graph.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_dir_assessment.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_dnsp_all_agents_fail_bypass.py` — pytest-discovered: pyproject.toml:103; tests/audit/test_dnsp_does_not_serialize_cohort.py:42
- `tests/audit/test_dnsp_dedup_collapse.py` — pytest-discovered: pyproject.toml:103; tests/audit/test_dnsp_twice_exhaust.py:47
- `tests/audit/test_dnsp_does_not_serialize_cohort.py` — pytest-discovered: pyproject.toml:103; tests/audit/test_invariant_preservation_NFR_6_through_10.py:75
- `tests/audit/test_dnsp_twice_exhaust.py` — pytest-discovered: pyproject.toml:103; tests/audit/test_dnsp_dedup_collapse.py:60
- `tests/audit/test_docs_audit.py` — pytest-discovered: pyproject.toml:103
- `tests/audit/test_drift_axis_inactive_when_no_goal_baseline.py` — pytest-discovered: pyproject.toml:103

## Add to .gitignore
- none

## Remaining / Not Audited
- none. Some test files had only their opening lines read, fewer than 20; no tests were run.

## Summary
- DELETE: 0 | REVIEW: 11 | KEEP: 39 | .gitignore: 0
