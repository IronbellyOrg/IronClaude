# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed since the index; no pending changes)
- checked_at: 2026-12-17T14:29Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1252 (projectPath passed on every call; the status output does not print the indexed root, so UNVERIFIED that it equals this worktree)
- access: mcp (lookup tools listed)
- tokens: none

## Resolved symbols

- `env.PONYTAIL_DEFAULT_MODE`: a JSON value, not a symbol. Found by Grep at `src/superclaude/cli/user_settings_defaults.json:15`; other literal hits in code are `tests/cli/test_install_user_setup.py:138,205,253,260`. `docs/getting-started/installation.md:452,544,609` and `CHANGELOG.md` (history, left alone).
- `apply_settings_defaults`: `src/superclaude/cli/install_user_setup.py` (merge of absent keys, user values kept).
- `codegraph_search "user_settings_defaults"` found nothing (JSON data file is not indexed): Grep was used (graph:unresolved).

## Dependents

- `apply_settings_defaults` callers (codegraph_callers, 11 of 11 shown): `install_user_setup` (`src/superclaude/cli/install_user_setup.py:639`) and ten tests in `tests/cli/test_install_user_setup.py` (lines 85, 218, 247, 179, 264, 308, 339, 364, 374, 396). Only the tests at 179 and 247 and the default test at 122 read the Ponytail mode.
- No file under `src/` other than the defaults file names `PONYTAIL_DEFAULT_MODE` (Grep over `src/superclaude`).

## Pre-check

- Files named by tasks all exist: `src/superclaude/cli/user_settings_defaults.json`, `tests/cli/test_install_user_setup.py`, `tests/unit/test_cli_install.py`, `docs/getting-started/installation.md`, `CHANGELOG.md`, `src/superclaude/cli/install_user_setup.py`.
- Test names and anchors resolve: `test_defaults_ship_ponytail_pinned` (line 122, assertion line 138), `test_settings_defaults_add_ponytail_for_existing_users` (line 179, assertion line 205), `test_settings_defaults_keep_user_ponytail_choices` (line 247).
- Dependents of the touched value that no task names: none found. Docs transcripts under `docs/testing/` record old install output as history and are excluded by the plan's constraints.
- Not checked: the pinned v5.4.0 hook source (Task 4 produces that evidence).
