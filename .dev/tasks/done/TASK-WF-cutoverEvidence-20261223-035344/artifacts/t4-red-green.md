# Task 4: new wording test, before and after the edit

Test command: `uv run pytest tests/skills/test_worker_contract.py -q -p no:cacheprovider`

- Before the wording edit (test written, the three files untouched), `./t4-red.log`: 1 failed (`test_no_installed_text_still_says_the_engine_tick_is_not_scheduled`), 1672 passed. The assertion stops at the first of the three files; `./t4-before-phrases.log` shows each of the three held "not yet scheduled" in the start snapshot.
- After the edit, `./t4-green.log`: 1839 passed. That run held four files: this one, `tests/engine/test_runbook.py`, `tests/commands/test_sweep_command.py` and `tests/commands/test_routing_plugin_parity.py`.
- `./t4-lint.log`: `make lint` passes (exit 0).

## `make verify-sync`

- In this checkout it fails (`./t4-sync.log`, exit 2) on the same leftover local copy as in `./t3-red-green.md`: `documents/skill_template.md`, retired from the source by commit `5e4912bb1`.
- On a clean export of the working tree, `./t4-clean-sync.log`: `sync-dev` and `verify-sync` both exit 0.
