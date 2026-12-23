# Task 3: new contract pin, before and after the edit

Command both times: `uv run pytest tests/skills/test_worker_contract.py -q -p no:cacheprovider`

- Before the contract edit (pin added, contract untouched), `./t3-red.log`: 1 failed (`test_contract_states_rule[change-watcher]`), 1671 passed.
- After the edit, `./t3-green.log` (this file and `tests/engine/test_runbook.py` together): 1704 passed.
- `./t3-rg.log`: the old clause is found nowhere in `src`, `docs` or `tests`.
- `./t3-lint.log`: `make lint` passes (exit 0).

## `make verify-sync`

- In this checkout it fails (`./t3-sync.log`, exit 2) on one line: `documents/skill_template.md` is in the local, git-ignored dev copy of the templates and no longer in `src/superclaude/templates/`. Commit `5e4912bb1` (2026-12-22, "retire the obsolete skill starter template") removed it from the source; it arrived with the move to `28d5ec0c9`. No task of this plan touches it, and the file was not deleted.
- On a clean export of the working tree (`git archive` of a snapshot, then `make sync-dev` and `make verify-sync`), `./t3-clean-sync.log`: both exit 0, "All components in sync."
