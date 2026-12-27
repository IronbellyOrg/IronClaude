# Codegraph grounding: TASK-WF-part13Source-20261227-002139

## Run state

- index_state: fresh (`codegraph_status`: 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-27T00:15:50Z)
- checked_at: 2026-12-27T00:21Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- access mode: MCP tools. The lookups below were made with Grep and Read (the permanent floor), because the symbols were already known from the earlier plan of this part and every cited range was read in this run.

## Resolved symbols

All in `src/superclaude/cli/install_user_setup.py` unless another file is named. Every range was read on 2026-12-27.

- Module description, lines 17 to 20: says third-party plugins IronClaude enables by default come from its own marketplace.
- `_RENAMED_PLUGINS`, lines 51 to 54: two entries (`ponytail@ironclaude`, `understand-anything@ironclaude`). Read at line 274 (`apply_settings_defaults`, only for an id the defaults are about to add) and at line 490 (`install_plugins`, as a lookup of the unpinned id).
- `apply_settings_defaults`, line 248: adds each `enabledPlugins` id of the shipped defaults that the user's settings do not hold (lines 271 to 277). It never changes or removes an id the user's settings hold.
- `_write_catalog`, lines 417 to 424: writes the shipped catalog when the file differs. One caller, line 513.
- `install_plugins`, line 441. Line 460 builds `wanted` from the ids under `enabledPlugins` of the shipped defaults that the user's settings hold as `true`. Lines 473 to 477 build `pinned` (id to commit) from the shipped catalog. Lines 478 to 485: `stale` (wanted, pinned, installed at another commit). Lines 486 to 504: the advice `both_on` for a user who has both copies on. Line 509: the catalog is written only when some wanted id is pinned. Lines 545 to 553: install and update commands only for ids in `wanted`. Lines 555, 591, 593: the three return values, each with `+ both_on`.
- `src/superclaude/cli/user_settings_defaults.json`: line 41 is `"understand-anything@ironclaude": true,`; nine ids under `enabledPlugins` (lines 35 to 43); the catalog `ironclaudeMarketplace` starts at line 53 and holds three entries, the third (lines 80 to 90) for `understand-anything` with `ref` v2.10.6 and `sha` 526d0b2a29bb4d63855e4f11e1bb2d9f6d219370.
- `tests/cli/test_install_user_setup.py`: `test_defaults_ship_typesafe_pinned` 152; constant `UNDERSTAND_ANYTHING_SHA` 173; `test_defaults_ship_understand_anything_pinned` 178 (line 181 asserts the default is `true`); `test_settings_defaults_carry_old_ponytail_opt_out` (line 341 switches the plugin off); `test_understand_anything_opt_out_survives_the_move` 357 to 384; `test_plugins_install_missing_enabled_defaults` (lines 778 and 793 to 802 expect an install of the plugin); `test_plugins_move_typesafe_to_its_pin` 837; `test_plugins_move_understand_anything_to_its_pin` 870; `test_both_copies_on_prints_how_to_remove_the_unpinned_one` 905; helper `_pinned_home` 968; `test_odd_orca_output_is_not_a_crash` 516; `test_playwright_browser_installs_chromium_when_none` 1386; `test_playwright_installer_is_version_pinned` 1418.
- `docs/getting-started/installation.md`: paragraphs on the plugin at lines 451 to 465 and 467 to 490; the counts sentence at line 666 (28 entries, 9 plugins); the table row at line 690; the sentence on the `ironclaude` marketplace at line 695.
- `CHANGELOG.md`: the part 03 entry under Unreleased at lines 42 to 48; its bullets at lines 44 to 46 describe the plugin as a default.

## Dependents

- `install_plugins` is called at line 714 of the same file (the install step list) and by the tests in `tests/cli/test_install_user_setup.py` (Grep: about 30 call sites, all in that file).
- The shipped defaults file is read by `apply_settings_defaults` (line 250), by `install_plugins` (line 455) and by the tests' helper `_defaults` (test file line 115). `tests/unit/test_cli_install.py` line 92 only names the file in a list of shipped files.
- `_RENAMED_PLUGINS` is read by `test_defaults_ship_typesafe_pinned` (test file line 168) besides the two code places.
- Outside these files the plugin's name appears, under `src`, `tests` and `docs`, only in `CHANGELOG.md`, the installation guide and the release test records under `docs/testing/` (Grep count per file, 2026-12-27). Other hits of the word "understand" are ordinary English.

Finding that shapes the plan: with line 41 of the defaults deleted and line 460 unchanged, an id the user switched on (`understand-anything@ironclaude: true`) is not in `wanted`, so `install_plugins` would not install it, not move it to the pin and not write the catalog for it. `test_plugins_move_understand_anything_to_its_pin` and `test_both_copies_on_prints_how_to_remove_the_unpinned_one` would then fail. Task 1 therefore also changes how `wanted` is built.

The command `claude plugin uninstall <plugin>` (default scope `user`) is documented at https://code.claude.com/docs/en/plugins/cli-reference (looked up through context7 on 2026-12-27).

## Pre-check

Checked 2026-12-27 with Grep and a file listing (no new readiness check). Advisory only; the plan was not edited.

- Files named by the four tasks: 5 of 5 exist (`src/superclaude/cli/install_user_setup.py`, `src/superclaude/cli/user_settings_defaults.json`, `tests/cli/test_install_user_setup.py`, `docs/getting-started/installation.md`, `CHANGELOG.md`).
- Symbols named: `install_plugins` (line 441), `_write_catalog` (417), `_RENAMED_PLUGINS` (51) resolve. `_RENAMED_PLUGINS` has two readers, lines 274 and 490; Task 2 replaces the read at 490 and keeps 274.
- Dependents: `install_plugins` has one caller in the package, line 714, which Task 1 names as unchanged.
- Dependents that no task names: none in code. The plugin name also occurs in two release test records (`docs/testing/master-51f0c9a1/user/D01-install-upgrade-doctor.md`, `docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md`); the source allows these in the closing search and no task changes them.
- Count: 5 files, 3 symbols, 1 caller checked; 0 unnamed code dependents.
