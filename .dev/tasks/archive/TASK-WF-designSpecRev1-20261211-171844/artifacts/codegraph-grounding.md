# Codegraph grounding for TASK-WF-designSpecRev1-20261211-171844

This package replaces TASK-WF-designSpec-20261211-162040 (regenerate route of the review of 2026-12-11). The readiness check is not repeated: it is the one check of this run, taken when the first package was made, and the index state below was read again with `codegraph_status` during the first review (nothing under `src/` or `tests/` has been edited since; only files under `.dev/` were added).

## Run state

- index_state: fresh (`codegraph_status`: 5491 files, 75247 nodes, changes since index: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-11T16:22:40Z (first check of this run); status re-read 2026-12-11T16:32Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1209
- access: mcp (lookup tools listed)
- switch SUPERCLAUDE_CODEGRAPH_PRIMITIVES: unset; no init or index running
- degraded tokens: none for the Python tests. The closeout code is shell (`settle.sh`) and the index has no shell language, so every `settle.sh` fact comes from Read and Grep (the floor); the design (source.md) records the same limit.

## Resolved symbols

| Symbol | File:line | Resolved by |
|---|---|---|
| `test_settle_script_source_scan` | tests/skills/test_closeout_protocol.py:1433 | codegraph_search and Read |
| `NEVER_IN_A_SCRIPT` | tests/skills/test_closeout_protocol.py:4137 | codegraph_search and Read |
| `test_result_template_holds_every_field_and_parses` | tests/skills/test_closeout_protocol.py:3919 | Read (review of the first plan) |
| `STANDING_ORDERS` | tests/skills/test_worker_contract.py:4502 | codegraph_search |
| `_check_standing_orders` | tests/skills/test_worker_contract.py:4610 | codegraph_search |
| `WRITE_VERB_RE`, `_check_all_classified`, `WRITE_VERB_CLASSIFICATION` | tests/skills/test_worker_contract.py:2823, 2880, 4296-4310 | Read (review of the first plan) |
| `_settlement_vocabulary_is_closed` | tests/skills/test_worker_contract.py:6012 | codegraph_search |
| `test_settlement_vocabulary_is_closed` | tests/skills/test_worker_contract.py:6030 | codegraph_search |
| `OPTION_ROWS` | tests/commands/test_closeout_command.py:14 | codegraph_search |
| `build-plugin` target, `build_superclaude_plugin.py` | Makefile:68-71; scripts/build_superclaude_plugin.py:16-17 | Read: reads `plugins/superclaude`, writes `dist/plugins/superclaude` |
| `cmd_task`, `task_out`, `cmd_check`, `cmd_issue`, `cmd_audit`, `issue_out` | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | Read (shell is not indexed): `cmd_check` 131, `issue_out` 255, `cmd_issue` 816, `cmd_audit` 893, `task_out` 1136, `cmd_task` 1150 |

## Dependents

- `_check_standing_orders` has 3 callers, all in tests/skills/test_worker_contract.py: `test_the_standing_orders_list_pins_each_order_with_its_date_and_key_phrase` (4626), `test_deleting_one_key_phrase_fails_only_its_order` (4631), `test_deleting_one_limit_fails_only_its_order` (4642). The O9 row is `(oid, date, phrase, limits)` with one phrase string, so a new pin is added as a limit.
- `_check_all_classified` is called by `test_every_write_verb_hit_is_classified` (4312); every `gh pr` or `gh api` line in the skills, commands and agents must be listed by exact text, and `test_classification_table_has_no_stale_entries` rejects an entry for a line that no longer exists.
- The closed vocabulary check `_settlement_vocabulary_is_closed` is called by `test_settlement_vocabulary_is_closed` and reads the Terminal settlement and Terminal accounting lines of WORKER-CONTRACT.md.
- `settle.sh` is called by the skill (SKILL.md wave 2 and wave 3), by `refs/result.md` and by tests/skills/test_closeout_protocol.py (fake Orca at 331-382). The tracked plugin tree `plugins/superclaude/skills/sc-closeout-protocol/` (13 files) and `plugins/superclaude/commands/closeout.md` are compared byte for byte with the sources by tests/commands/test_closeout_command.py (151-167); no make target writes them.
- Caller rows for shell functions are not available (graph:unresolved for shell); the dependents above were confirmed by Grep and Read.

## Pre-check

Read-only check of this plan against the checkout, 2026-12-11 (Grep, Glob and Read; no new readiness check):

- Files named by the 14 tasks: all exist, as for the first plan (the shell script, SKILL.md, the two refs, the result template, PROVENANCE.md, the command, WORKER-CONTRACT.md, the three test files, the design document, the plugin copies, `scripts/worktree_cleanup.py`, `docs/user-guide/commands.md`). Make targets `sync-dev`, `verify-sync` and `lint` exist; `build-plugin` exists but is no longer named by any task (the plugin copies are made with `cp -p`).
- Corrections of the first review carried: the three tests that Tasks 2 and 3 break are edited at the start of Task 8; the never-a-worker pin covers the command and the contract only; the O9 pin keeps its backticks and is a limit; Task 12 classifies the new `gh pr` lines; gate 6 treats a missing `dispatch=` as not completed; Task 13 runs `make lint`, `ruff format --check` and `shellcheck`; Task 14 carries OI-8, OI-10, the no-send requirement and the #869 and #881 re-check.
- Dependents of the touched symbols that no task names: none new.
- Result: 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
