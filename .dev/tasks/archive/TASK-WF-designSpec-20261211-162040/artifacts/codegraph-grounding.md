# Codegraph grounding for TASK-WF-designSpec-20261211-162040

## Run state

- index_state: fresh (`codegraph_status`: 5490 files, 75247 nodes, changes since index: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-11T16:22:40Z (taken right after the status call)
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1209
- access: mcp (lookup tools listed)
- switch SUPERCLAUDE_CODEGRAPH_PRIMITIVES: unset; no init or index running
- degraded tokens: none for the Python tests. The closeout code is shell (`settle.sh`) and the index has no shell language, so every `settle.sh` fact comes from Read and Grep (the floor); the design (source.md) records the same limit.

## Resolved symbols

| Symbol | File:line | Resolved by |
|---|---|---|
| `test_settle_script_source_scan` | tests/skills/test_closeout_protocol.py:1433 | codegraph_search (earlier in this session, design stage) and Read |
| `NEVER_IN_A_SCRIPT` | tests/skills/test_closeout_protocol.py:4137 | codegraph_search and Read |
| `STANDING_ORDERS` | tests/skills/test_worker_contract.py:4502 | codegraph_search |
| `_check_standing_orders` | tests/skills/test_worker_contract.py:4610 | codegraph_search |
| `_settlement_vocabulary_is_closed` | tests/skills/test_worker_contract.py:6012 | codegraph_search |
| `test_settlement_vocabulary_is_closed` | tests/skills/test_worker_contract.py:6030 | codegraph_search |
| `OPTION_ROWS` | tests/commands/test_closeout_command.py:14 | codegraph_search |
| `cmd_task`, `task_out`, `cmd_check`, `cmd_issue`, `cmd_audit`, `issue_out` | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | Read (shell is not indexed): `cmd_check` 131, `issue_out` 255, `cmd_issue` 816, `cmd_audit` 893, `task_out` 1136, `cmd_task` 1150 |

## Dependents

- `_check_standing_orders` has 3 callers, all in tests/skills/test_worker_contract.py: `test_the_standing_orders_list_pins_each_order_with_its_date_and_key_phrase` (4626), `test_deleting_one_key_phrase_fails_only_its_order` (4631), `test_deleting_one_limit_fails_only_its_order` (4642). Editing the O9 bullet or its tuple (4585-4596) is read by all three (graph:truncated not reported, 3 of 3 rows).
- The closed vocabulary check `_settlement_vocabulary_is_closed` is called by `test_settlement_vocabulary_is_closed` and reads the Terminal settlement and Terminal accounting lines of WORKER-CONTRACT.md; any edit to those lines is read by it.
- `settle.sh` is called by the skill (SKILL.md wave 2 and wave 3), by `refs/result.md` (direct-script route) and by tests/skills/test_closeout_protocol.py (fake Orca at 331-382). `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-closeout-protocol/SKILL.md` are byte copies read by tests/commands/test_closeout_command.py (66-71, 151).
- Caller rows for shell functions are not available (graph:unresolved for shell); the dependents above were confirmed by Grep and Read.

## Pre-check

Read-only check of the plan against the checkout, 2026-12-11 (Grep, Glob and Read; no new readiness check):

- Files named by the 14 tasks: 15 of 15 exist (the shell script, SKILL.md, the two refs, the result template, PROVENANCE.md, the command, WORKER-CONTRACT.md, the three test files, the design document, the two plugin copies, `scripts/worktree_cleanup.py`). Make targets `sync-dev`, `build-plugin`, `verify-sync` and `lint` exist.
- Symbols named: `cmd_task`, `task_out`, `cmd_check`, `parse_pr`, `once`, `need_value`, `set_match`, `make_work` and `resolve_repo` are defined in `settle.sh`; the test symbols resolve as in the table above; the lines the tasks cite (SKILL.md 66, 118, 124; closeout.md 75, 81; WORKER-CONTRACT.md 326, 451, 458, 461; test_worker_contract.py 4585, 5477, 5496, 5691, 5995, 6030) were re-read and match.
- Dependents of the touched symbols that no task named, found by Grep: `docs/user-guide/commands.md` (quotes the `/sc:closeout` syntax and says `--dispatch` is used only to find the task). Added to Task 13. Not added, because they state nothing the change makes false: `docs/user-guide/orchestrator-mode.md` (example only), `src/superclaude/core/HOW-WE-WORK.md` line 297 and its byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (describes closeout in general terms; editing it would also require the byte copy and the routing table tests), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`.
- Tests that read `settle.sh`: exactly the three named files (`tests/skills/test_closeout_protocol.py`, `tests/commands/test_closeout_command.py`, `tests/skills/test_worker_contract.py`); `tests/worktree_cleanup/` mentions closeout only in fixtures.
- Result: 0 missing files, 0 unresolved symbols, 1 unnamed dependent found and added.
