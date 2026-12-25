# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index; latest file indexed 2026-12-25T02:53:32Z)
- checked_at: 2026-12-25T02:56:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1368
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1368
- access mode: MCP tools (`codegraph_status`, `codegraph_node`); Grep and Read for documents and tests
- graph tokens: none

## Resolved symbols

| Name in the source | Resolved to | Read |
|---|---|---|
| `src/superclaude/cli/coord_standing/` | `commands.py`, `decide.py`, `evidence.py`, `owned.py`, `store.py`, `waiting.py`, `__init__.py` | `commands.py` lines 1-325 |
| the command group | `coordinator_standing_group` at `src/superclaude/cli/coord_standing/commands.py:66`; subcommands `decide`, `begin-create`, `record`, `clear`, `owned` | yes |
| exit codes | `EXIT_USAGE` 2, `EXIT_INTERNAL` 3, `EXIT_SPENT` 4, `EXIT_BUSY` 5 at `commands.py:30-33`; `_fail` at `commands.py:53` | yes |
| registration | `src/superclaude/cli/main.py:608` and `:610` | Grep |
| `tests/cli/test_coordinator_standing_*.py` | 10 files; `test_coordinator_standing_interface_doc.py` pins the command set at line 35 and requires every command name and option in the interface page | lines 1-161 |
| interface page | `docs/developer-guide/coordinator-standing-interface.md` (179 lines) | yes |
| user guide | `docs/user-guide/cli-groups.md` lines 29 and 117-129 | yes |
| `src/superclaude/cli/asks/decision_store.py` | `COORDINATOR_BRANCH = "Coordinator"` at line 57 | Grep |

## Dependents

- `commands.py` is used by `src/superclaude/cli/coord_standing/__init__.py`, `src/superclaude/cli/main.py` and the tests `test_coordinator_standing_commands.py`, `test_coordinator_standing_contract.py`, `test_coordinator_standing_interface_doc.py`, `test_coordinator_standing_owned.py` (codegraph file note, 6 files).
- `tests/cli/test_coordinator_standing_interface_doc.py:35` asserts the exact set of subcommands: a new subcommand must be added there and quoted in the interface page with each of its options.
- `tests/cli/test_coordinator_standing_contract.py:336` asserts a subset only (`decide`, `begin-create`); a new subcommand does not break it.
- `tests/cli/test_cli_registration.py:38` names the group only; unchanged by a new subcommand.
- `docs/testing/release/G08-coordination.md:111` states a dated leaf count ("5 leaves on 15 Dec"); its check loops over whatever leaves exist, so it keeps passing. Left unchanged because the sentence is dated.

## Pre-check

- Tasks checked: 6. Files named that exist today: `docs/developer-guide/coordinator-standing-interface.md`, `docs/user-guide/cli-groups.md`, `src/superclaude/cli/coord_standing/commands.py`, `tests/cli/test_coordinator_standing_interface_doc.py`, `tests/cli/test_coordinator_standing_contract.py`, `tests/cli/test_coordinator_standing_commands.py`, `tests/cli/test_cli_registration.py`, `.github/branch-roles.conf`: 8 of 8.
- Files the plan creates: `src/superclaude/cli/coord_standing/branch.py`, `tests/cli/test_coordinator_standing_branch.py` (neither exists today).
- Symbols resolved: `coordinator_standing_group` (`commands.py:66`), `_fail` (`commands.py:53`), `EXIT_INTERNAL` (`commands.py:31`).
- Dependents of the touched symbols that no task names: `src/superclaude/cli/main.py:608-610` and `src/superclaude/cli/coord_standing/__init__.py` (they import the group; a new subcommand needs no change there), `tests/cli/test_coordinator_standing_owned.py` (uses the group; unchanged).
- Unnamed dependents that need a change: 0.
