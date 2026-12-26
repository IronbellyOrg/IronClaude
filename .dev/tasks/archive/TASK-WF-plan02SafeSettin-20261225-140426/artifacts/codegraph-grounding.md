# Codegraph grounding

## Run state

index_state: fresh
access: mcp
checked_at: 2026-12-25T14:03:06Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
head: 445f042ad (the source's line numbers are from commit 62c0bbaaf; every line below was read again at this head)
tokens: none

## Resolved symbols

| Symbol | File and lines at head 445f042ad | Read |
|---|---|---|
| `install_hooks` | `src/superclaude/cli/install_hooks.py:162-252` | yes |
| `_copy_scripts` | `src/superclaude/cli/install_hooks.py:260-299` (existence test `:288`, copy `:292-297`) | yes |
| `_merge_settings` | `src/superclaude/cli/install_hooks.py:307-500` (folder `:332`, backup `:342-352`, read `:354-364`, write `:485-492`) | yes |
| `_atomic_write_json` | `src/superclaude/cli/install_hooks.py:516-532` | yes |
| `_backup_path` | `src/superclaude/cli/install_hooks.py:535-538` | yes |
| `_LEGACY_SCRIPTS` | `src/superclaude/cli/install_hooks.py:104` | yes |
| `_get_legacy_scripts_source` | `src/superclaude/cli/install_hooks.py:599` | definition line only |
| `_backup_target` | `src/superclaude/cli/install_keep.py:32-39` | yes |
| `backup_if_differs` | `src/superclaude/cli/install_keep.py:42-52` | yes |
| module comment on hook scripts | `src/superclaude/cli/install_keep.py:8-9` | yes |
| `_load_settings` | `src/superclaude/cli/install_user_setup.py:148-157` | yes |
| `_write_settings` | `src/superclaude/cli/install_user_setup.py:160-169` | yes |
| `install_rules` | `src/superclaude/cli/install_user_setup.py:172-202` (settings write `:196`) | yes |
| `apply_settings_defaults` | `src/superclaude/cli/install_user_setup.py:230-` (settings write `:276`) | yes |
| `_write_catalog` | `src/superclaude/cli/install_user_setup.py:382-389` | yes |
| `configure_playwright_browser` | `src/superclaude/cli/install_user_setup.py:592-636` (settings write `:634`) | yes |
| `install_user_setup` | `src/superclaude/cli/install_user_setup.py:639-650` | yes |
| `write_settings` (retention script) | `src/superclaude/skills/ccsession-tag/retention.py:160-177` | yes |
| `ensure`, `main` (retention script) | `src/superclaude/skills/ccsession-tag/retention.py:180-238`, `:241-` (an `OSError` is reported at `:252-258`) | yes |
| `_run_step` | `src/superclaude/cli/main.py:18-24` | yes |
| install steps | `src/superclaude/cli/main.py:222` (ccsession step), `:230` (hook step), `:249` (user setup) | grep lines |
| update steps | `src/superclaude/cli/main.py:423` (hook step, forced), `:433` (user setup, forced, not through `_run_step`) | grep lines |
| retention script start | `src/superclaude/cli/install_ccsession.py:105-121` | yes |
| `test_case_8_atomic_write_no_partial` | `tests/cli/test_install_hooks.py:507-525` (leftover search `:524`) | yes |
| `test_backup_path_format` | `tests/cli/test_install_hooks.py:533-539`, import `:34` | yes |
| `fake_source_hooks`, `target_settings` fixtures | `tests/cli/test_install_hooks.py:45`, `:144` | first lines |
| settings backup row | `docs/getting-started/upgrading.md:69`; hook-script rows `:68`, `:458` | yes |
| changelog head | `CHANGELOG.md:5` (`## [Unreleased]`), newest entry `:7-14` | yes |

## Dependents

Codegraph callers (definition rows; each call site below was confirmed by Grep and Read):

| Changed symbol | Dependents |
|---|---|
| `_atomic_write_json` | `_merge_settings` (`install_hooks.py:486`), `_write_settings` (`install_user_setup.py:168`), `_write_catalog` (`install_user_setup.py:388`, writes the marketplace file), import at `install_user_setup.py:37`, `tests/cli/test_install_hooks.py:33` and `:519` |
| `_backup_path` (removed) | `install_hooks.py:344`, `install_user_setup.py:37` (import) and `:165`, `tests/cli/test_install_hooks.py:34` and `:536` |
| `_backup_target` | `backup_if_differs` (`install_keep.py:50`); new callers are the two settings writers |
| `backup_if_differs` | `install_agents.py:61`, `install_commands.py:68`, `install_core.py:82`, `install_templates.py:81`, `install_user_setup.py:114`, `tests/cli/test_install_keep.py:95-104`; new caller is `_copy_scripts` |
| `_write_settings` | `install_rules` (`:196`), `apply_settings_defaults` (`:276`), `configure_playwright_browser` (`:634`) |
| `_load_settings` | `install_rules` (`:183`), `apply_settings_defaults` (`:239`), `configure_playwright_browser` (`:609`) |
| `write_settings` (retention script) | `ensure` (`retention.py:233`); the script is started by `install_ccsession.py:108-121`; tests reach it as a subprocess in `tests/unit/test_ccsession_tag.py:5381-5419` |
| `_copy_scripts` | `install_hooks` (`install_hooks.py:200`) only |
| `install_hooks` | `main.py:230`, `main.py:423`, `src/superclaude/cli/eval/hook_adapter.py:230`, `tests/cli/test_install_hooks.py` |
| `install_rules`, `apply_settings_defaults` | `install_user_setup` (`:643`, `:645`), `tests/cli/test_install_user_setup.py` |

Tests that read settings backups today and must keep passing: `tests/cli/test_install_hooks.py:454`, `:497`; `tests/cli/test_install_user_setup.py:108`, `:236`, `:349`; `tests/cli/test_update_command.py:338`; `tests/unit/test_ccsession_tag.py:5391`, `:5419`.

Files shared with other open work (read-only check of the issue texts, 2026-12-25):

| Other work | Shared file | Its lines | This plan's lines |
|---|---|---|---|
| Issue 1775 (hook scripts and the hook settings file; moves `session-init.sh`) | `src/superclaude/cli/install_hooks.py` | `:104` (`_LEGACY_SCRIPTS`), `:599-600` (`_get_legacy_scripts_source`) | `:27` and the imports, `:281-297`, `:340-364`, `:516-538` |
| Issue 1775 | `tests/cli/test_install_hooks.py` | tests of the script list | `:34`, `:533-539` |
| Issue 1773 (merge of the file-writing helpers, later) | `src/superclaude/cli/install_hooks.py` | `:516` listed as one copy it will merge | body of `_atomic_write_json` changed here, not moved |
| Issues 1853, 1816, 1818, 1819, 1820, 1824 | none | files under `src/superclaude/hooks/scripts/` only | none |

No shared file is edited in the same lines.

Checked by experiment in a throwaway folder (the source's last "Not checked" line): `Path.touch(mode=0o600, exist_ok=False)` on a dangling link raises `FileExistsError` and creates nothing at the link's target (Python of this checkout, Linux).

## Pre-check

Checked 2026-12-25 against the plan (8 tasks), with the same index and Grep and Read, no new readiness check.

- Files named by tasks that exist: all 11 existing files (`src/superclaude/cli/install_hooks.py`, `install_user_setup.py`, `install_keep.py`, `install_ccsession.py`, `main.py`, `src/superclaude/skills/ccsession-tag/retention.py`, `docs/getting-started/upgrading.md`, `CHANGELOG.md`, `tests/cli/test_install_hooks.py`, `tests/cli/test_install_user_setup.py`, `tests/cli/test_install_keep.py`), plus the test files named only in commands (`tests/cli/test_update_command.py`, `tests/cli/test_install_skill_safety.py`, `tests/unit/test_ccsession_tag.py`, `tests/unit/test_install_ccsession.py`, `tests/unit/test_session_keep.py`). New file: `tests/cli/test_settings_write_safety.py` (does not exist yet, as intended).
- Symbols named by tasks that resolve: 14 of 14 (table above).
- Dependents no task names: 1. `src/superclaude/cli/eval/hook_adapter.py:230` calls `install_hooks(target_path=..., force=False)`; it takes the same result pair and needs no change.
- Tokens: none.

Result: 0 missing files, 0 unresolved symbols, 1 unnamed dependent (no change needed).
