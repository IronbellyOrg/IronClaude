# Codegraph grounding

## Run state

index_state: fresh
access: mcp
checked_at: 2026-12-25T19:02:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
head: 12af8d09e (the source's line numbers are from commit 62c0bbaaf; every line below was read again at this head)
tokens: none (the readiness check ran once; the symbols below were located and confirmed with Grep and Read, the permanent floor)

## Resolved symbols

| Symbol or place | File and lines at head 12af8d09e | Read |
|---|---|---|
| old default plugin key | `src/superclaude/cli/user_settings_defaults.json:41` | yes |
| old marketplace entry | `src/superclaude/cli/user_settings_defaults.json:52-57` | yes |
| pinned catalogue (`ironclaudeMarketplace`) | `src/superclaude/cli/user_settings_defaults.json:59-87` (entries `:66-75` Ponytail, `:76-85` TypeSafe) | yes |
| `skipDangerousModePermissionPrompt` (not to be touched) | `src/superclaude/cli/user_settings_defaults.json:9` | yes |
| `_RENAMED_PLUGINS` | `src/superclaude/cli/install_user_setup.py:51` | yes |
| use of the rename map | `src/superclaude/cli/install_user_setup.py:266-272` in `apply_settings_defaults` (`:243-307`) | yes |
| Playwright constants | `src/superclaude/cli/install_user_setup.py:62-74` | yes |
| `_HTTPS_GITHUB` | `src/superclaude/cli/install_user_setup.py:57-61` | yes |
| `_find_orca` | `src/superclaude/cli/install_user_setup.py:310-333` (`try` `:320-330`, walk over `topics` outside it `:331`) | yes |
| `install_orca_skills` | `src/superclaude/cli/install_user_setup.py:342-390` (calls `_find_orca` at `:352`, "not found" message `:354`) | yes |
| `install_plugins` | `src/superclaude/cli/install_user_setup.py:425-558` (no program found `:434-436`; enabled and wanted `:441-444`; pinned commits read `:457-461`; stale `:462-469`; "already installed" return `:519-520`; failure return `:553-557`; success return `:558`) | yes |
| `_install_chromium` | `src/superclaude/cli/install_user_setup.py:583-608` (command `:594`) | yes |
| by-hand hint that names an unpinned command | `src/superclaude/cli/install_user_setup.py:648-649` | yes |
| `install_user_setup` | `src/superclaude/cli/install_user_setup.py:663-674` | yes |
| install step that runs the user setup | `src/superclaude/cli/main.py:249` | yes |
| pinned-entry tests | `tests/cli/test_install_user_setup.py:119-176` (comment on field order `:157`) | yes |
| Ponytail opt-out test | `tests/cli/test_install_user_setup.py:282-303` | yes |
| Orca tests | `tests/cli/test_install_user_setup.py:437-452` | yes |
| `_plugin_home` | `tests/cli/test_install_user_setup.py:663-667` | yes |
| default plugin install test | `tests/cli/test_install_user_setup.py:670-712` (old marketplace `:693`, old id `:697`) | yes |
| TypeSafe pin-move test | `tests/cli/test_install_user_setup.py:746-768` | yes |
| Chromium install test | `tests/cli/test_install_user_setup.py:1197-1219` (command `:1215`) | yes |
| browser command in the guide | `docs/getting-started/installation.md:447` | yes |
| TypeSafe and Ponytail paragraphs | `docs/getting-started/installation.md:451-457`, `:459-494` | yes |
| "Moving from the unpinned" note | `docs/getting-started/installation.md:496-515` | yes |
| entry count | `docs/getting-started/installation.md:625` ("29 entries ... 9 plugins and 2 marketplaces") | yes |
| table rows | `docs/getting-started/installation.md:649` (old plugin id), `:653` (old marketplace) | yes |
| paragraph on the catalogue | `docs/getting-started/installation.md:655` | yes |
| changelog head | `CHANGELOG.md:5` (`## [Unreleased]`), newest entry `:7-19` | yes |

## Dependents

| Changed symbol | Dependents (each confirmed by Grep and Read) |
|---|---|
| `_find_orca` | `install_orca_skills` (`install_user_setup.py:352`); `src/superclaude/cli/observe/adapter.py:21` and `:352` (imported, default discover function); `tests/issue_watch/test_find_orca_parity.py` (compares it with `launch.find_orca`; `:173-188` requires that it raises on ten malformed replies listed at `:71-84`); `src/superclaude/cli/issue_watch/launch.py:314-322` (docstring that describes the raise); `tests/cli/test_install_user_setup.py:527`, `:570`, `:608` (replaced by a stand-in); `tests/observe/test_adapter.py:85-101` |
| `_RENAMED_PLUGINS` | `apply_settings_defaults` (`install_user_setup.py:269`); `tests/cli/test_install_user_setup.py:166` |
| `install_plugins` | `install_user_setup` (`install_user_setup.py:671`); tests in `tests/cli/test_install_user_setup.py` from `:670` |
| `_install_chromium` | `configure_playwright_browser` (`install_user_setup.py:643`) only |
| defaults file | `apply_settings_defaults` (`:245`), `install_plugins` (`:438-440`); `tests/cli/test_install_user_setup.py:113-116` (`_defaults`), `:141-146` (every default plugin's marketplace is installable), `:179-211` (old marketplaces of an existing user); `docs/getting-started/installation.md:625-655` |

Other places that name the old plugin id or `Lum1104` outside `.dev/` and `docs/testing/` (recorded transcripts, not edited): only the lines above (`user_settings_defaults.json:41`, `:52`, `:55`; `tests/cli/test_install_user_setup.py:693`, `:697`; `docs/getting-started/installation.md:649`, `:653`).

Upstream facts read on 2026-12-25 (read-only):

| Fact | Value |
|---|---|
| Newest tag of `https://github.com/Lum1104/Understand-Anything` | `v2.10.6`, commit `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370` (`git ls-remote --tags`; one line, so the tag names the commit itself) |
| Plugin location at that commit | `.claude-plugin/marketplace.json` lists the plugin with the source `./understand-anything-plugin` (a subfolder) |
| Plugin manifest at that commit | `understand-anything-plugin/.claude-plugin/plugin.json`: version `2.10.6`, licence `MIT`, repository `https://github.com/KnowifyLab/Understand-Anything` |
| Source form for a plugin in a subfolder | `git-subdir` with `url`, `path`, `ref`, `sha` (Claude Code marketplace reference, https://code.claude.com/docs/en/plugins/marketplace-reference) |
| Newest Playwright on the npm registry | `1.66.1` (`https://registry.npmjs.org/playwright/latest`) |

Files shared with other open work (from the coordinator, 2026-12-25): issue 1779 (pull request 1900) changes `src/superclaude/skills/ccsession-tag/retention.py`, `install.sh` and `tests/unit/test_install_ccsession.py`; issue 1775 (pull request 1899) and issue 1853 touch the installer and `src/superclaude/hooks/scripts`. This plan edits none of those files.

## Pre-check

Run on 2026-12-25 after the Wave 3 gate (Grep, Glob and Read; no new readiness check).

- Files named by the tasks: 7 delivery files, all present (`src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/cli/install_user_setup.py`, `src/superclaude/cli/issue_watch/launch.py`, `docs/getting-started/installation.md`, `tests/cli/test_install_user_setup.py`, `tests/issue_watch/test_find_orca_parity.py`, `CHANGELOG.md`); the regression-gate files `tests/cli/test_install_skill_safety.py` and `tests/cli/test_settings_write_safety.py` are present.
- Symbols named by the tasks: all resolve at the lines in "Resolved symbols".
- Dependents no task names: `tests/observe/test_adapter.py:85-101` is run in Task 6's acceptance; `tests/cli/test_install_user_setup.py:527`, `:570`, `:608` replace `_find_orca` by a stand-in and do not depend on its body. None needs a change.
- Count: 8 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents that need a change.
