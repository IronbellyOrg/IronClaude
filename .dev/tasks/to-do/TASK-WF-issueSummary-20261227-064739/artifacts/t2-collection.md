# Collected test ids, old command against the two steps of `make test`

Same tree, after the dev extra was installed.

- old `uv run --extra dev pytest --collect-only -q`: 55942 ids
- parallel step (`-n auto --dist worksteal --ignore=tests/cli/test_verify_sync_hooks.py`): 55934 ids
- serial step (`tests/cli/test_verify_sync_hooks.py`): 8 ids
- old list equals the two lists joined: yes; ids in both steps: 0
