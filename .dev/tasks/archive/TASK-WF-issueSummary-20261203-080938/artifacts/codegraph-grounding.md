# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index; 4878 files)
- checked_at: 2026-12-03T08:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-782
- access mode: MCP `codegraph_status`
- token: graph:partial-resolution (status reported 106360 unresolved references from an interrupted run, so caller edges can be missing; all lookups below used Grep and Read)

## Resolved symbols

- `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: copy source (Files of this skill, Waves, Will Do, Will Not Do, Error handling), read in full.
- `src/superclaude/commands/closeout.md`: Activation section at line 85, read in full.
- `tests/skills/test_closeout_protocol.py`: `_table_paths`, `test_every_named_path_exists_and_every_file_is_named` (line 3416 to 3437), read.
- `tests/commands/test_closeout_command.py`: command test pattern, read in full.
- `tests/skills/test_worker_contract.py`: `NEVER_AS_WORKER` (line 895), `_check_never_as_worker` (1190), removal test (1922), read by Grep.
- `src/superclaude/core/WORKER-CONTRACT.md` line 24 (never-as-worker list), `src/superclaude/core/HOW-WE-WORK.md` lines 292 to 304 (other-commands table).

## Dependents

- Never-as-worker list: `tests/skills/test_worker_contract.py` (tuple, check function, removal test, the quoted list near line 86 to 89).
- Other-commands table: `tests/core/test_how_we_work_routing_table.py` (`_OTHER_COMMANDS`), `tests/recommend/test_routing_refresh.py` (`_POST_REFRESH_ADDITIONS`, line 37), the sc-recommend copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Dual-surface test: `tests/skills/test_primitive_dual_surface_lookup.py` (no closeout entry today; the new test is additive).
- Plugin mirror: `tests/commands/test_closeout_command.py` pins a byte-copy mirror for closeout only; `plugins/superclaude/commands/` has no sweep, issue or worktrees command, so no mirror is planned for coordinator.

## Pre-check

9 tasks checked. Every existing file the tasks edit or copy from exists (`plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical to the source copy today; `make sync-dev` and `make verify-sync` exist). Files the tasks create do not exist yet, as intended. Dependents of the touched lists are all named by Tasks 7 to 9; none unnamed found.
