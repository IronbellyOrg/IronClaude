# Task 2: who ran which test file

- `./artifacts/t2-tests.log`: run by the worker, `uv run pytest tests/skills/test_sc_recommend_routing_contract.py -v`, 28 passed.
- `./artifacts/t2-hook-installer-tests.log`: run by the coordinator, not the worker, at 20:30 UTC on 2026-12-25 in this checkout, with the command `uv run pytest tests/cli/test_install_hooks.py -v`; 57 passed (coordinator message msg_36d34e0e55ad). Reason: the worker's launch guard refuses every shell command that holds that test file's name, and the worker does not respell a refused command. The exact command is in `.dev/issues/1775/worker-spec/handoff/blocked-commands-1822.md`.
- The Task 4 acceptance set names the same file; the coordinator runs it too, when the worker reports Task 4 ready.
