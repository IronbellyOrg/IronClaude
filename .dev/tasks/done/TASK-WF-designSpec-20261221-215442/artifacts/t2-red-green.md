# Task 2 red and green: test_root_tick_drops_orca_identity

Test: `tests/engine/test_worker.py::test_root_tick_drops_orca_identity`. It sets `ORCA_AGENT_SESSION_ID` and
`ORCA_TERMINAL_HANDLE` in the environment given to `run_tick`, spies on the `subprocess.Popen` call that starts
the worker, and asserts the `env` it received holds neither name (and that the caller's mapping is unchanged).

## Red: before the change in `src/superclaude/cli/engine/worker.py`

Only the test was in place; `_worker_env` did not yet pop the two names.

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider tests/engine/test_worker.py -k test_root_tick_drops_orca_identity -q`

Exit code: 1

Key output:

```
tests/engine/test_worker.py:1369: in test_root_tick_drops_orca_identity
    assert "ORCA_AGENT_SESSION_ID" not in started[0]
E   AssertionError: assert 'ORCA_AGENT_SESSION_ID' not in {...}
FAILED tests/engine/test_worker.py::test_root_tick_drops_orca_identity
====================== 1 failed, 101 deselected in 4.87s =======================
```

## Green: after the change

Change: `ORCA_IDENTITY` defined in `worker.py` and both names popped inside `_worker_env`; `workspace.py` imports the
tuple from `worker.py` (its own definition removed) and keeps the drop in `_launch_env`.

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider tests/engine/test_worker.py -k test_root_tick_drops_orca_identity -q`

Exit code: 0

Key output: `1 passed, 101 deselected in 1.71s`

## Dependents, after the change

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider tests/engine/test_worker.py tests/engine/test_workspace.py -q`

Exit code: 0. Key output: `131 passed in 41.18s` (includes `test_worker_env_does_not_change_the_mapping_it_is_given` and
`test_a_workers_python_path_and_orca_identity_do_not_leak_from_other_checkouts`, which also passed alone: `2 passed, 129 deselected`, exit 0).

Lint on the three touched files: `uv run ruff check` exit 0 (`All checks passed!`); `uv run ruff format --check` exit 0 (`3 files already formatted`).
