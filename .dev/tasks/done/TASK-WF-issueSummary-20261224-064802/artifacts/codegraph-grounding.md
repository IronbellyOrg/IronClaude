# Codegraph grounding: TASK-WF-issueSummary-20261224-064802

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-24T06:48Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1739
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1739
- access: none (status reports unknown changes since the index and 65899 unresolved references from an interrupted run; Grep, Glob and Read used)

## Resolved symbols

- `src/superclaude/cli/user_settings_defaults.json:34-43` `enabledPlugins`: eight names, no skill-creator; `extraKnownMarketplaces.claude-plugins-official` at :45-50.
- `src/superclaude/cli/install_user_setup.py:423-425` `wanted`: defaults whose settings value is `true`.
- `tests/cli/test_install_user_setup.py:663-712` `_plugin_home`, `test_plugins_install_missing_enabled_defaults`; :179-212 `test_settings_defaults_add_ponytail_for_existing_users`.
- `docs/getting-started/installation.md:614` count sentence; :632-639 plugin rows.

## Dependents

- Readers of `enabledPlugins` in the defaults file: `install_user_setup.py` (merge and plugin install), `tests/cli/test_install_user_setup.py` (walks every default plugin).
- Documents that list or count the defaults: `docs/getting-started/installation.md`. `git grep` for the plugin ids found no other list; `CHANGELOG.md` mentions earlier additions.

## Pre-check

- Task 1: files exist, named tests and functions resolve, no unnamed dependent found.
- Task 2: files and section exist; no unnamed dependent found.
