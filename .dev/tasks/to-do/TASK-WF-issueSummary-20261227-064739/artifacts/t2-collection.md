# Collected test ids, old command against the two steps of `make test`

Same tree, after the dev extra was installed.

- old `uv run --extra dev pytest --collect-only -q`: 55942 ids
- parallel step (`-n auto --dist worksteal --ignore=tests/cli/test_verify_sync_hooks.py`): 55934 ids
- serial step (`tests/cli/test_verify_sync_hooks.py`): 8 ids
- old list equals the two lists joined: yes; ids in both steps: 0

## Repeated for the final three serial files

At `d2ccd868d395a9000b8c6b435be27f250f04e63f` (the branch with `integration` brought in). Collection only, no test run. Serial files: `tests/cli/test_verify_sync_hooks.py`, `tests/engine/test_worker.py`, `tests/hooks/test_launch_level_guard_speed.py`.

| Collection | ids |
|---|---|
| full: `uv run --extra dev pytest --collect-only -q` | 55999 |
| parallel step: `-n auto --dist worksteal` and one `--ignore` per serial file | 55885 |
| serial step: the three files | 114 |

The sorted parallel and serial ids joined are identical to the sorted full list (compared id by id). Ids in both steps: 0.
