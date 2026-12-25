# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-24T06:11:30Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1685
- access mode: MCP

## Resolved symbols

- `_rule`, `route`, `ROUTE_TOKENS`, `reply_text`, `_decide_lines`, `_pick`: `src/superclaude/cli/asks/decision_decide.py`
- `route_command`, `reply_text_command`, `_decide_parts`, `delivered_command`, `_is_delivered`, `_load`: `src/superclaude/cli/asks/decide_commands.py`
- `read_workers`, `owned_runner`: `src/superclaude/cli/coord_standing/owned.py`
- `bind_run`, `Budget`, `_list_row_path`: `src/superclaude/cli/sweep/probes.py`
- `_project_key` (relay): `src/superclaude/cli/asks/relay.py` (used by `src/superclaude/cli/asks/module.py:147`)
- `_is_human_reply`, `MACHINE_PREFIXES`: `src/superclaude/cli/sweep/asks.py`
- `refuse_machine_record`, `NOTICE_HEADER`, `MACHINE_PREFIXES`: `src/superclaude/cli/asks/decision_match.py`
- `validate_row`, `MAX_RATIONALE_WORDS`: `src/superclaude/cli/review/decide/contract.py`

## Dependents

- `decision_decide.route`: 8 of 8 callers shown: `decide_commands.route_command` and 7 test functions in `tests/asks/test_decision_decide_route.py`.
- `decision_decide` module: used by `decide_commands.py`, `tests/asks/conftest.py`, `test_decision_decide_{build,commands,docs,reply,route}.py`, `tests/review/decide/test_contract_amendments.py` and 3 more files (codegraph file view, 8 of 11 shown).
- Written rules pinned by tests: `tests/skills/test_coordinator_decide_step.py:30-35,96`, `tests/skills/test_coordinator_decide_depth.py:41`, `tests/skills/test_worker_contract_decide.py:35,70`.
- Rationale limit: `tests/review/decide/test_finalize.py:171-183` pins "fails the row and is not truncated"; `pipeline/run.py:218,230` already cuts.

## Facts the plan rests on

- A person's text typed while an agent is busy is recorded as `type: attachment`, `attachment.type: queued_command`, origin kind `human`, not as a `user` record (seen in this worker's own transcript, 2026-12-24). `sweep/asks._is_human_reply` reads only `user` records.
- A dispatched worker's transcript holds its preamble (with `Your task ID is:` and `--dispatch-id ctx_...`) as a `user` record whose origin is `human` (same transcript).
