## Run state

index_state: unknown (status could not measure changes since the last index); lookups used Grep and Read. Token: graph:stale.

## Resolved symbols

- ci.py: `_RUFF_LINE`, `_PYTEST_LINE`, `classify_checks`
- fsm.py: `parse_args`, `run_validation_gates`, `origin_ok`, `pr_target_ok`, `is_cross_cutting`
- recovery.py: `resume`, `detect_crash_window`
- run_log.py: `_redact`, `append`, `check_idempotent`, `materialize_snapshot`
- severity_router.py: `route`; conflicts.py: `_router_domain_ok`, `BRANCH_*`; merge_guard.py: `BRANCH_*`

## Dependents

- `run_validation_gates`: conflicts.py:1227
- `resume`: tests/pr_submit/test_monitor_arm.py:65
- `BRANCH_*`: merge_guard.py, tests/pr_submit/test_merge_guard.py:760-762
- round defaults: fsm.py, loop_guard.py, tests/pr_submit/test_loop_guard.py:149-152
