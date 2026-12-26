# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index; latest file indexed 2026-12-25T02:53:32Z)
- checked_at: 2026-12-25T02:56:00Z (the one readiness check of this workflow run, made for the first package; not repeated for this regenerated package)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1368
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1368
- access mode: MCP tools (`codegraph_status`, `codegraph_node`) for the first package; Grep and Read for everything added below
- graph tokens: none

## Resolved symbols

| Name in the source | Resolved to | Read |
|---|---|---|
| `src/superclaude/cli/coord_standing/` | `commands.py`, `decide.py`, `evidence.py`, `owned.py`, `store.py`, `waiting.py`, `__init__.py` | `commands.py` in full |
| the command group | `coordinator_standing_group` at `src/superclaude/cli/coord_standing/commands.py:66`; subcommands `decide`, `begin-create`, `record`, `clear`, `owned` | yes |
| exit codes | `EXIT_USAGE` 2, `EXIT_INTERNAL` 3, `EXIT_SPENT` 4, `EXIT_BUSY` 5 at `commands.py:30-33`; `_fail` at `commands.py:53` | yes |
| engine tick lock | `tick_lock(key, state_home)` and `TickBusy` at `src/superclaude/cli/engine/schedule.py:25-50`: exclusive flock on `engine/<root-key>/tick.lock`, never waits | lines 1-80 |
| engine lock key | `root_key(root)` at `src/superclaude/cli/engine/state.py:127` (sha256 of the resolved checkout root); `state_base` at `:132`; the tick takes the lock at `src/superclaude/cli/engine/worker.py:562` | yes |
| run-ledger lock | `locked(path, timeout, lock_name)` at `src/superclaude/cli/sweep/ledger.py:604`, `LOCK_NAME = "run-ledger.lock"` at `:562`, `ledger_path()` at `:569`; `LockTimeout` in `src/superclaude/cli/engine/state.py:28` | yes |
| how long the ledger job holds its lock | only around the final merge and write, `src/superclaude/cli/sweep/ledger.py:811-813` | lines 795-816 |
| house pattern for git calls | `_git` at `src/superclaude/cli/sweep/probes.py:440-470`: `git --no-optional-locks -C <cwd> -c core.fsmonitor=false`, `GIT_OPTIONAL_LOCKS=0`, and a closed list checked by `check_git_args` at `:366` | yes |
| `tests/cli/test_coordinator_standing_*.py` | `test_coordinator_standing_interface_doc.py` pins the command set at line 35, requires every command name and option in the interface page, and pins the exit-code rows at lines 55-62 | lines 25-75 |
| interface page | `docs/developer-guide/coordinator-standing-interface.md`; exit-code table at lines 95-103; section `## Deploy order, resume and risks` at line 143 | yes |
| user guide | `docs/user-guide/cli-groups.md` lines 29 and 117-129 | yes |
| `src/superclaude/cli/asks/decision_store.py` | `COORDINATOR_BRANCH = "Coordinator"` at line 57 | Grep |

## Dependents

- `commands.py` is used by `src/superclaude/cli/coord_standing/__init__.py`, `src/superclaude/cli/main.py` and the tests `test_coordinator_standing_commands.py`, `test_coordinator_standing_contract.py`, `test_coordinator_standing_interface_doc.py`, `test_coordinator_standing_owned.py`.
- `tests/cli/test_coordinator_standing_interface_doc.py:35` asserts the exact set of subcommands: each new subcommand must be added there and quoted in the interface page with each of its options.
- `tests/cli/test_coordinator_standing_interface_doc.py:55-62` asserts a table row per exit code: a new exit code needs a row and an entry in that test.
- `tests/cli/test_coordinator_standing_contract.py:336` asserts a subset only (`decide`, `begin-create`); a new subcommand does not break it.
- `tests/cli/test_cli_registration.py:38` names the group only; unchanged by a new subcommand.
- No test under `tests/` names `cli-groups.md` (Grep, 2026-12-25): the user guide edit needs its own check.
- `tick_lock`, `root_key`, `locked` and `ledger_path` are imported and called, not changed: no dependent of theirs changes.

## Pre-check

Done 2026-12-25 with Grep and Read (no new readiness check). Result: 6 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.

- Files the tasks name that exist: `docs/developer-guide/coordinator-standing-interface.md`, `docs/user-guide/cli-groups.md`, `src/superclaude/cli/coord_standing/commands.py`, `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/engine/schedule.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/sweep/ledger.py`, `src/superclaude/cli/asks/decision_store.py`, `tests/cli/test_coordinator_standing_interface_doc.py`, `tests/cli/test_coordinator_standing_contract.py`, `tests/cli/test_coordinator_standing_commands.py`, `tests/cli/test_cli_registration.py`.
- Files the tasks create: `src/superclaude/cli/coord_standing/branch.py`, `tests/cli/test_coordinator_standing_branch.py` (neither exists yet).
- Symbols confirmed by Grep: `coordinator_standing_group` (decorator at `commands.py:66`, `def` at `:67`), `tick_lock` and `TickBusy` (`engine/schedule.py:30`, `:25`), `root_key` (`engine/state.py:127`), `LockTimeout` (`engine/state.py:28`), `locked` and `ledger_path` (`sweep/ledger.py:604`, `:569`), `COORDINATOR_BRANCH` (`asks/decision_store.py:57`), the test `test_every_exit_code_is_in_the_table` (`tests/cli/test_coordinator_standing_interface_doc.py:54`).
- Dependents of the touched symbols that no task names: none. The two tests that assert a subset or the group name only (`test_coordinator_standing_contract.py`, `test_cli_registration.py`) are run by Tasks 3 and 5.
