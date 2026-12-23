# Batch 48 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/swarm/test_recipe_custom_py.py` — pytest-discovered (pyproject.toml:103-104): custom recipe loader tests
- `tests/swarm/test_recipe_findings_table.py` — pytest-discovered (pyproject.toml:103-104): findings table recipe tests
- `tests/swarm/test_recipe_hypothesis_table.py` — pytest-discovered (pyproject.toml:103-104): hypothesis table recipe tests
- `tests/swarm/test_recipe_no_judging.py` — pytest-discovered (pyproject.toml:103-104): recipes must not score, dedupe or reorder
- `tests/swarm/test_recipe_passthrough.py` — pytest-discovered (pyproject.toml:103-104): passthrough recipe tests
- `tests/swarm/test_recipe_protocol.py` — pytest-discovered (pyproject.toml:103-104): recipe interface and registry conformance
- `tests/swarm/test_recipe_registry.py` — pytest-discovered (pyproject.toml:103-104): recipe registry listing checks
- `tests/swarm/test_recipe_verdict_only.py` — pytest-discovered (pyproject.toml:103-104): verdict-only recipe tests
- `tests/swarm/test_reduce.py` — pytest-discovered (pyproject.toml:103-104): final result-combining step tests
- `tests/swarm/test_resolvedlens.py` — pytest-discovered (pyproject.toml:103-104): stored lens (prompt preset) snapshot tests
- `tests/swarm/test_result_contract.py` — pytest-discovered (pyproject.toml:103-104): result record field tests
- `tests/swarm/test_resume_context.py` — pytest-discovered (pyproject.toml:103-104): stored context survives job resume
- `tests/swarm/test_resume_crash_recovery.py` — pytest-discovered (pyproject.toml:103-104): resume after crash, end to end
- `tests/swarm/test_resume_regenerates_merge.py` — pytest-discovered (pyproject.toml:103-104): resume rewrites the merged output
- `tests/swarm/test_resume_uses_manifest_lens.py` — pytest-discovered (pyproject.toml:103-104): resume reads the saved lens
- `tests/swarm/test_retry_policy.py` — pytest-discovered (pyproject.toml:103-104): retry and timeout rules
- `tests/swarm/test_run_tui_integration.py` — pytest-discovered (pyproject.toml:103-104): terminal dashboard wiring tests
- `tests/swarm/test_runtimespec.py` — pytest-discovered (pyproject.toml:103-104): runtime settings record tests
- `tests/swarm/test_scaffold_cmd.py` — pytest-discovered (pyproject.toml:103-104): `swarm scaffold` command tests
- `tests/swarm/test_schema.py` — pytest-discovered (pyproject.toml:103-104): job file validation tests
- `tests/swarm/test_schema_forward_compat.py` — pytest-discovered (pyproject.toml:103-104): older job file versions still load
- `tests/swarm/test_schema_injection_substring.py` — pytest-discovered (pyproject.toml:103-104): prompt-injection guard rules
- `tests/swarm/test_sentinel_artifacts_caller.py` — pytest-discovered (pyproject.toml:103-104): done marker and caller records
- `tests/swarm/test_state.py` — pytest-discovered (pyproject.toml:103-104): all-or-nothing state file writes
- `tests/swarm/test_status_cmd.py` — pytest-discovered (pyproject.toml:103-104): `swarm status` command tests
- `tests/swarm/test_statuspolicy.py` — pytest-discovered (pyproject.toml:103-104): success and failure threshold settings
- `tests/swarm/test_stub_transport.py` — pytest-discovered (pyproject.toml:103-104): fake model connection tests
- `tests/swarm/test_swarm_run_inputs.py` — pytest-discovered (pyproject.toml:103-104): three ways to feed `swarm run`
- `tests/swarm/test_t2_env_contract.py` — pytest-discovered (pyproject.toml:103-104): model proxy environment variables
- `tests/swarm/test_tail_events.py` — pytest-discovered (pyproject.toml:103-104): reading the growing event log
- `tests/swarm/test_targetspec.py` — pytest-discovered (pyproject.toml:103-104): target settings record tests
- `tests/swarm/test_three_layer_artifacts.py` — pytest-discovered (pyproject.toml:103-104): monitoring files left after each job
- `tests/swarm/test_tmux_detached.py` — pytest-discovered (pyproject.toml:103-104): background runs in tmux
- `tests/swarm/test_tmux_fallback.py` — pytest-discovered (pyproject.toml:103-104): behaviour when tmux is missing
- `tests/swarm/test_transport_protocol.py` — pytest-discovered (pyproject.toml:103-104): model connection interface tests
- `tests/swarm/test_transportspec.py` — pytest-discovered (pyproject.toml:103-104): connection settings record tests
- `tests/swarm/test_tui.py` — pytest-discovered (pyproject.toml:103-104): terminal dashboard on and off
- `tests/swarm/test_uv_enforcement.py` — pytest-discovered (pyproject.toml:103-104): swarm code must use UV
- `tests/swarm/test_validate_all_lenses.py` — pytest-discovered (pyproject.toml:103-104): validator for all lenses
- `tests/swarm/test_validate_cmd.py` — pytest-discovered (pyproject.toml:103-104): `swarm validate` command tests
- `tests/swarm/test_validate_lenses_ci.py` — pytest-discovered (pyproject.toml:103-104): lens validation run as a separate process
- `tests/swarm/test_validate_lenses_cmd.py` — pytest-discovered (pyproject.toml:103-104): `swarm validate-lenses` command tests
- `tests/swarm/test_worker_state_event.py` — pytest-discovered (pyproject.toml:103-104): worker, state and event records
- `tests/swarm/test_workerspec.py` — pytest-discovered (pyproject.toml:103-104): worker settings record tests
- `tests/sweep/__init__.py` — empty package marker; supports the `tests.sweep` import at tests/sweep/test_ledger_input.py:18
- `tests/sweep/conftest.py` — shared test setup pytest loads automatically; referenced at tests/sweep/test_classify.py:8
- `tests/sweep/test_asks.py` — pytest-discovered (pyproject.toml:103-104): open questions read from transcripts
- `tests/sweep/test_classify.py` — pytest-discovered (pyproject.toml:103-104): `sweep` classification logic tests
- `tests/sweep/test_cli_contract.py` — pytest-discovered (pyproject.toml:103-104); also imported at tests/sweep/test_ledger_input.py:18
- `tests/sweep/test_cli_registration.py` — pytest-discovered (pyproject.toml:103-104): `sweep` command registration

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
- Only file openings were read and no tests were run, so KEEP does not mean these tests pass.
