# Codegraph grounding: part 13 of issue 1766

## Run state

- index_state: fresh (7082 files, 0 added, 0 modified, 0 removed)
- access: mcp
- checked_at: 2026-12-26T23:06:30Z
- worktree_root: the checkout of branch ironbelly/issue-1766-p13 at 2d641bf40d
- projectPath: the same checkout
- tokens: none

## Resolved symbols

All read with the Read tool after they were located.

- `src/superclaude/cli/user_settings_defaults.json:41`: the default-on entry `understand-anything@ironclaude`.
- `src/superclaude/cli/user_settings_defaults.json:80-90`: the catalog entry (the pin) of the plugin, the third entry of `ironclaudeMarketplace.plugins`.
- `src/superclaude/cli/install_user_setup.py:51-54`: `_RENAMED_PLUGINS`, two entries; the second is for this plugin.
- `src/superclaude/cli/install_user_setup.py:248`: `apply_settings_defaults`; the rename map is read at line 274 only for a name that is in the shipped defaults.
- `src/superclaude/cli/install_user_setup.py:417`: `_write_catalog`, rewrites the catalog file in the home folder when its content differs.
- `src/superclaude/cli/install_user_setup.py:441`: `install_plugins`; lines 486 to 504 (the comment, `pinned_ua`, `old_ua`, `both_on`) exist only for this plugin; `both_on` is appended at lines 555, 591 and 593; the catalog is written at line 513 and the marketplace updated at lines 529 to 531.
- `tests/cli/test_install_user_setup.py`: 28 lines name the plugin (lines 159, 173 to 197, 341, 357 to 384, 778, 793 to 802, 870 to 902, 905 to 965).
- `docs/getting-started/installation.md`: 15 lines name the plugin (lines 451 to 490, 690, 695); line 666 counts "28 entries" and "9 plugins"; lines 509 to 523 describe the catalog rewrite.
- `CHANGELOG.md:42-46`: the part 03 entry under Unreleased; its title and three bullets name the plugin. No released changelog line names it.

## Dependents

- `_write_catalog`: 1 caller, `install_plugins` (same file, line 513). Shown 1 of 1.
- `install_plugins`: called by `install_user_setup` (same file, line 714) and replaced by a fixture in `tests/cli/test_update_command.py:47`; its tests are in `tests/cli/test_install_user_setup.py`.
- `_RENAMED_PLUGINS`: read at lines 274 and 490 of the installer file and at `tests/cli/test_install_user_setup.py:168`.
- `both_on`, `pinned_ua`, `old_ua`: only inside `install_plugins`.
- No test reads `docs/getting-started/installation.md` (Grep over `tests/`, 0 files).
- Tests of part 03 that must keep passing, same test file: `test_odd_orca_output_is_not_a_crash` (line 516), `test_playwright_browser_installs_chromium_when_none` (line 1386, reads `_PLAYWRIGHT_VERSION`).

## Outside fact used by the plan

The Claude Code documentation (pages plugins/host-marketplace and plugin-evals on code.claude.com, read through context7 on 2026-12-26) says a plugin that its marketplace lists no more is reported as "Plugin not found in marketplace" and that no session can load it from a marketplace added from a folder. Not checked on a machine: nothing may be installed here.

## Pre-check

Advisory, made before the plan review, with the lookups above (no new readiness check).

- Files named by the five tasks: 5 of 5 exist (`src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/cli/install_user_setup.py`, `tests/cli/test_install_user_setup.py`, `docs/getting-started/installation.md`, `CHANGELOG.md`); `tests/cli/test_update_command.py` and `tests/unit/test_cli_install.py`, named only as tests to run, are checked by the review.
- Symbols named by the tasks: `_RENAMED_PLUGINS`, `install_plugins`, `_write_catalog`, `apply_settings_defaults` and the named tests were read at the lines given under Resolved symbols.
- Dependents of the touched symbols that no task names: none. `install_user_setup` (the caller of `install_plugins`) passes only a deadline; `tests/cli/test_update_command.py:47` replaces `install_plugins` with a fixture and is run in Task 5.

