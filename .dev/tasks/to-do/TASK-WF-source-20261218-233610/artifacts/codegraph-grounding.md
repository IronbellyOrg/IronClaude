# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-18T23:37:00Z
- worktree_root: this worktree (iteration-clickup-build-c2)
- projectPath: the worktree root
- access mode: MCP tool `codegraph_status` (0 changes since index)
- tokens: none

## Resolved symbols

The source names a whole skill folder that is read by Read and listed by `ls`, not single symbols. Resolved by reading: `scripts/iterclick.py` (driver, 3837 lines), `scripts/lib/clickup_api.py` (`Client`, `ClickUpError`), `scripts/lib/gh_read.py` (`issue`), `scripts/lib/config.py` (`load`, `validate`), `scripts/lib/inputs.py` (`plan_projection`, `previous_projection`), `scripts/lib/rollover.py` (`outcome`, `item_action`, `review`, `handmade`), `scripts/lib/texts.py` (`render`, `clean_title`), `scripts/lib/preview.py` (`create_body`, `story_line`, `build`).

## Dependents

Read with Grep: outside the skill folder only `tests/skills/iteration_clickup/**`, `tests/skills/test_iteration_clickup_protocol.py`, `tests/skills/test_iteration_clickup_return_contract.py`, `tests/commands/test_iteration_clickup_command.py` name the skill's modules; `tests/skills/test_worker_contract.py` (never-as-worker tuple, and a scan that reads `gh_read.py` for write verbs), `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py` name the command; `tests/skills/test_iteration_plan_return_contract.py` names a config value only. `src/superclaude/core/HOW-WE-WORK.md` (and its plugin copy), `src/superclaude/core/WORKER-CONTRACT.md`, `CHANGELOG.md` and `docs/designs/sc-iteration-clickup.md` name the command.

## Pre-check

Pending.
