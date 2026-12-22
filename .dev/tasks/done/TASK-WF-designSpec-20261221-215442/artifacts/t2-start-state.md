result: works

Start state: hand tick started inside an Orca terminal, fresh, both identity variables set; id: none read, the tick drops both before it starts any child.

Test: `test_root_tick_drops_orca_identity` (`tests/engine/test_worker.py`)

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider tests/engine/test_worker.py -k test_root_tick_drops_orca_identity -q`

Exit code: 0

Passing line: `1 passed, 101 deselected in 1.71s`

Expected, observed: the environment `run_tick` gives the worker (the `env` of the `subprocess.Popen` call) holds neither `ORCA_AGENT_SESSION_ID` nor `ORCA_TERMINAL_HANDLE`.
