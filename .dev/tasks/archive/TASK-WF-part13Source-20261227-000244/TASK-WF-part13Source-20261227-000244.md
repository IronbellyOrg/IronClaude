---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part13Source-20261227-000244
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Part 13 of issue 1766: Understand-Anything is no longer installed by default

Source: ./source.md
Goal: A fresh install writes no entry for the plugin Understand-Anything and installs no such plugin, a copy a user already has is left as it is and keeps loading, and the code, tests, guide and changelog no longer treat the plugin as a default.

## Constraints

- Scope is the five deliverables of ./source.md. Files that may change: `src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/cli/install_user_setup.py`, `tests/cli/test_install_user_setup.py`, `docs/getting-started/installation.md`, `CHANGELOG.md`. No other product file changes; the release test records under `docs/testing/` stay as they are.
- The installer never deletes, uninstalls or switches off a copy of the plugin a user already has. An install over settings that hold `understand-anything@ironclaude` or `understand-anything@understand-anything` leaves each entry with the value the user has.
- Open point, decided by the worker and shown to the coordinator for approval with this plan: the source says the marketplace pin is removed from the shipped defaults. The installer rewrites the catalog file `~/.claude/ironclaude-marketplace/.claude-plugin/marketplace.json` from the shipped catalog on every run, and the Claude Code documentation says a plugin that its marketplace lists no more can not be loaded (recorded in ./artifacts/codegraph-grounding.md, not checked on a machine). So Task 3 makes the installer keep a catalog entry that is already in that file while the user's settings still name the plugin. Without Task 3, Task 1 would in effect switch off the pinned copy on a workspace that has it.
- Kept from part 03 and not changed: the version pin of the browser download (`_PLAYWRIGHT_VERSION` in `src/superclaude/cli/install_user_setup.py`) and the handling of odd Orca output (`_find_orca`). Their tests `test_playwright_browser_installs_chromium_when_none` and `test_odd_orca_output_is_not_a_crash` in `tests/cli/test_install_user_setup.py` stay unchanged and pass.
- Before a line, function or test is removed, the reference search for its name is run and saved: `git grep -n -F '<name>' -- . ':!.dev' ':!.claude-audit'`. Every hit is updated or named as staying, with the reason.
- Changed tests are written first and must fail before the product edit of the same task; the failing run is saved as evidence.
- Every test runs with the environment variable HOME set to a new temporary folder. `superclaude install`, `superclaude update` and `superclaude doctor` are never run by hand, and nothing is installed on this machine. Tests replace every outside program (`claude`, `orca`, `npx`) with a fake.
- New and changed tests do not write the plugin's name: the closing search of Task 5 must find the name only in the changelog, in the release test records under `docs/testing/` and in the removal advice of the guide. Tests that need a plugin a former version shipped use the made-up id `legacy-tool@ironclaude`.
- No key, token or password value appears in any command, test or record.
- No full test run without the coordinator's word; the affected test file is `tests/cli/test_install_user_setup.py`. No commit and no push without the coordinator's word.
- `.claude/` is never staged. No GitHub issue is created.

## Phase 1: The shipped defaults no longer hold the plugin

## Task 1: Remove the default-on entry and the pin from the settings defaults

Files: `src/superclaude/cli/user_settings_defaults.json` and `tests/cli/test_install_user_setup.py`. Delivers deliverable 1 of ./source.md and the test part of deliverable 4 that belongs to the defaults.

First save the reference search `git grep -n -i -F 'understand-anything' -- . ':!.dev' ':!.claude-audit'` to ./artifacts/t1-refs-before.md. Save in the same file, before any edit, `git grep -n -F 'test_both_copies_on_prints_how_to_remove_the_unpinned_one' -- . ':!.dev' ':!.claude-audit'`.

Then change the tests, before the defaults file:

- Replace `test_defaults_ship_understand_anything_pinned` (line 178) and the constant above it (line 173) with a test that states the exact set of the shipped defaults: the keys of `enabledPlugins` are exactly the eight ids `frontend-design@claude-plugins-official`, `playwright@claude-plugins-official`, `notion@claude-plugins-official`, `dropbox@claude-plugins-official`, `google-cloud-storage@claude-plugins-official`, `skill-creator@claude-plugins-official`, `ponytail@ironclaude`, `typesafe@ironclaude`; the names of the catalog entries are exactly `ponytail` and `typesafe`; and every `enabledPlugins` id of the `ironclaude` marketplace has a catalog entry and the other way round.
- Add a test of a fresh home: `apply_settings_defaults` on an empty temporary home writes exactly those eight ids under `enabledPlugins`, and `install_plugins` with a fake `claude` writes a catalog file equal to the shipped catalog and runs an install command for no id outside those eight.
- Replace `test_understand_anything_opt_out_survives_the_move` (line 357) with a test of settings that already hold an id the defaults no longer ship: for the id `legacy-tool@ironclaude` with the value `true` and with the value `false`, `apply_settings_defaults` leaves the value as it is, adds no other id for that plugin, and `install_plugins` with a fake `claude` runs no command that names it.
- In `test_plugins_install_missing_enabled_defaults` remove the two blocks that expect an install of the plugin (lines 778 and 793 to 802). In `test_settings_defaults_carry_old_ponytail_opt_out` remove line 341. Remove `test_plugins_move_understand_anything_to_its_pin` (line 870). In `test_defaults_ship_typesafe_pinned` shorten the comment at lines 157 to 159 so that it no longer names the plugin.
- Remove `test_both_copies_on_prints_how_to_remove_the_unpinned_one` (line 905) in this task: once the plugin is out of the defaults its assertion that no advice is printed fails, and it reads the constant removed above. The installer code it tested is removed in Task 2.

Then edit `src/superclaude/cli/user_settings_defaults.json`: delete line 41 (`"understand-anything@ironclaude": true,`) and the third entry of `ironclaudeMarketplace.plugins` (lines 80 to 90), and remove the comma that then ends the `typesafe` entry. Nothing else in the file changes.

Acceptance criteria:
- ./artifacts/t1-refs-before.md holds the search output made before any edit.
- ./artifacts/t1-red.md is the evidence summary of a run of the new and changed tests before the defaults file was edited, and it shows the new exact-set test and the fresh-home test failing.
- The defaults file parses as JSON, holds eight `enabledPlugins` ids and two catalog entries, and a search for `understand` and for `Lum1104` in it finds nothing.
- ./artifacts/t1-tests.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py` with HOME set to a temporary folder after the edit; every test passes, the tests `test_playwright_browser_installs_chromium_when_none` and `test_odd_orca_output_is_not_a_crash` among them.
- The diff of this task touches only the two files named above.
- Start state: none, reads no runtime id at start: src/superclaude/cli/install_user_setup.py:441

## Phase 2: The installer holds no code for this one plugin and never drops a copy a user has

## Task 2: Remove the installer code that exists only for this plugin

Depends on: Task 1

Files: `src/superclaude/cli/install_user_setup.py` and `tests/cli/test_install_user_setup.py`. Delivers deliverable 2 of ./source.md.

Save these reference searches first, each as its own section of ./artifacts/t2-refs-before.md: `git grep -n -F 'both_on' -- . ':!.dev' ':!.claude-audit'`, the same for `pinned_ua`, `old_ua` and `_RENAMED_PLUGINS`.

Remove:

- the entry `"understand-anything@ironclaude": "understand-anything@understand-anything",` of `_RENAMED_PLUGINS` (line 53). The map keeps its `ponytail` entry, and line 274, the one place in `apply_settings_defaults` that reads the map, stays.
- in `install_plugins`, the comment and the block that builds `both_on` (lines 486 to 504) and the three places that append it (lines 555, 591 and 593), so that the three return values end where they ended before `+ both_on`.

The advice that block printed is not lost: Task 4 keeps the removal commands in the guide. The installer still never acts on a marketplace or a plugin id it does not ship.

Acceptance criteria:
- ./artifacts/t2-refs-before.md holds the four search outputs made before the edit, and ./artifacts/t2-refs-after.md shows that `both_on`, `pinned_ua` and `old_ua` have no hit left, and that `_RENAMED_PLUGINS` is still read at its one place in `apply_settings_defaults` (line 274 before the edit) and by `test_defaults_ship_typesafe_pinned`.
- `test_settings_defaults_carry_old_ponytail_opt_out` is unchanged by this task and passes, which shows the rename map still works for its remaining entry.
- The three return values of `install_plugins` read `"✅ Plugins: already installed"`, the warning text ending `"rerun \`superclaude install\` to retry"` and `"✅ Plugins: installed <ids>"`, each with nothing appended.
- ./artifacts/t2-tests.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py` with HOME set to a temporary folder; every test passes.
- ./artifacts/t2-lint.md is the evidence summary of `uv run ruff check src/superclaude/cli/install_user_setup.py tests/cli/test_install_user_setup.py`, with no finding.
- Start state: none, reads no runtime id at start: src/superclaude/cli/install_user_setup.py:441

## Task 3: Keep a catalog entry that is already on disk while the user's settings still name the plugin

Depends on: Task 2

Files: `src/superclaude/cli/install_user_setup.py` and `tests/cli/test_install_user_setup.py`. Delivers the risk line and the second acceptance check of ./source.md (a copy a user already has is left as it is).

Today `install_plugins` calls `_write_catalog(home, catalog)` (line 513) with the shipped catalog, so an entry the shipped catalog no longer holds leaves the file `~/.claude/ironclaude-marketplace/.claude-plugin/marketplace.json` on the next run, and the marketplace is then updated (lines 529 to 531). Change this so that the catalog written is the shipped catalog followed by each entry of the catalog file already on disk that meets all three conditions: it is an object with a text `name`; no shipped entry has that name; and the id `<name>@<catalog name>` is a key of `enabledPlugins` in the user's `settings.json`, whatever its value. Kept entries keep the order they have on disk. The shipped defaults object read from the package is not changed in memory. A kept entry is never in the `pinned` map and never in `wanted`, so the installer runs no install and no update command for it. A catalog file that is missing, unreadable, not an object, or whose `plugins` value is not a list gives no kept entry and no error.

Write the tests first; all use a temporary home, a fake `claude` and the made-up id `legacy-tool@ironclaude`:

- an on-disk catalog that holds the shipped entries plus a `legacy-tool` entry, with `legacy-tool@ironclaude` set to `true` in the settings: after `install_plugins` the file still holds that entry unchanged after the shipped ones, no command names `legacy-tool`, and a second run runs no command and leaves the file's bytes unchanged.
- the same with the value `false`: the entry is kept.
- the same with no `legacy-tool@ironclaude` key in the settings: the file equals the shipped catalog.
- an on-disk entry named `ponytail` with another commit: the shipped `ponytail` entry is written, once.
- on-disk `plugins` values that are not a list, and entries that are not objects or have no text name: no crash, the file equals the shipped catalog.

Acceptance criteria:
- ./artifacts/t3-red.md is the evidence summary of the new tests run before the product edit, and it shows the two keep tests failing.
- ./artifacts/t3-tests.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py` with HOME set to a temporary folder after the edit; every test passes, and the existing tests `test_plugins_move_ponytail_to_a_new_pin`, `test_plugins_keep_ponytail_at_its_pin` and `test_plugins_refuse_a_foreign_ironclaude_marketplace` pass unchanged.
- The new code names no plugin; a search for `understand` in `src/superclaude/cli/install_user_setup.py` and in `tests/cli/test_install_user_setup.py` finds nothing, saved in ./artifacts/t3-search.md.
- `_write_catalog` still has one caller, `install_plugins`.
- ./artifacts/t3-lint.md is the evidence summary of `uv run ruff check` and `uv run ruff format --check` on the two files, with no finding.
- Start state: none, reads no runtime id at start: src/superclaude/cli/install_user_setup.py:441

## Phase 3: The guide says what is installed and how to remove an earlier copy

## Task 4: Update the installation guide

Depends on: Task 3

File: `docs/getting-started/installation.md`. Delivers deliverable 3 of ./source.md.

- Replace the two paragraphs "Understand-Anything." and "Moving from the unpinned ..." (lines 451 to 490) with one short paragraph headed "Understand-Anything is no longer installed by default.". It says: IronClaude no longer switches the plugin on or installs it; an earlier version may have added the unpinned copy `understand-anything@understand-anything` (from the `Lum1104/Understand-Anything` marketplace), and a development version may have added the pinned copy `understand-anything@ironclaude`; the installer leaves both as they are; the catalog entry of the pinned copy stays in `~/.claude/ironclaude-marketplace/` while your settings name it. It keeps the removal commands: `claude plugin marketplace remove understand-anything` for the unpinned copy, with the existing sentences on what that command removes and what it does not touch (the file `~/.understand-anything/update-check.json` and any `.understand-anything` folder in a project), and `claude plugin uninstall understand-anything@ironclaude` for the pinned copy. It also says that deleting the `understand-anything@ironclaude` key from `enabledPlugins` makes the next install drop the kept catalog entry.
- In the table of defaults remove the row `enabledPlugins.understand-anything@ironclaude` (line 690).
- In the sentence above the table (line 666) correct the counts to what the defaults file holds after Task 1: 27 entries, of them 8 plugins.
- In the paragraph under the table (line 695) the `ironclaude` marketplace holds "the pins for Ponytail and TypeSafe".
- In the Ponytail paragraph (lines 509 to 523) the sentence "Do not edit the catalog: the next run rewrites it." gets one added sentence: an entry of a plugin that an earlier version shipped is kept while your settings still name that plugin.

Acceptance criteria:
- The guide describes the plugin nowhere as a default, a pinned default or an installed plugin; every remaining line that names it is in the one removal paragraph. ./artifacts/t4-search.md holds `git grep -n -i -F 'understand-anything' -- docs/getting-started/installation.md` after the edit and shows this.
- The two removal commands are present, each in a code block or code span, and the sentence on what the marketplace removal deletes is kept.
- The counts in the sentence above the table equal the defaults file: ./artifacts/t4-counts.md holds the output of a short read-only count of the defaults file (top-level keys without the catalog, `env` names, `modelSettings` models, plugins, marketplaces) beside the sentence.
- The diff of this task touches only `docs/getting-started/installation.md`.
- Start state: none, launch path unchanged: src/superclaude/cli/install_user_setup.py:714

## Phase 4: Changelog and the closing evidence

## Task 5: Write the changelog entry and save the closing checks

Depends on: Task 4

File: `CHANGELOG.md`. Delivers the changelog part of deliverable 4 and records deliverable 5 of ./source.md.

- The part 03 entry under `## [Unreleased]` (lines 42 to 48) was never released. Change its title to "Changed: the browser download is pinned, and odd Orca output is no longer a crash (issue 1766, part 03)" and remove its three bullets on the plugin (lines 44 to 46). Its two other bullets stay word for word.
- Add at the top of `## [Unreleased]` the entry "Changed: Understand-Anything is no longer installed by default (issue 1766, part 13)" with these points: the settings defaults no longer switch the plugin on and the installer no longer installs it; the installer leaves a copy you already have as it is, under either id, and keeps the catalog entry of a pinned copy while your settings name it; the line the installer printed about two copies is gone; the guide `docs/getting-started/installation.md` names the commands that remove a copy. One more bullet says that no separate issue asked for the default, so none is closed, and that the fresh-install check of part 03 for this plugin lapses.

Acceptance criteria:
- ./artifacts/t5-refs-after.md holds `git grep -n -i -F 'understand-anything' -- . ':!.dev' ':!.claude-audit'` after all edits. Every hit is in `CHANGELOG.md` (the new part 13 entry), in a release test record under `docs/testing/`, or in the removal paragraph of `docs/getting-started/installation.md`. No hit is under `src/` or `tests/`.
- ./artifacts/t5-tests.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py tests/cli/test_update_command.py tests/unit/test_cli_install.py` with HOME set to a temporary folder; every test passes.
- ./artifacts/t5-part03.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py -k "odd_orca_output or playwright_browser"` with HOME set to a temporary folder; every selected test passes, and `git diff origin/integration -- src/superclaude/cli/install_user_setup.py` shows no changed line in `_find_orca`, `_PLAYWRIGHT_VERSION` or `configure_playwright_browser`.
- ./artifacts/t5-lint.md is the evidence summary of `make lint`, and ./artifacts/t5-sync.md of `make sync-dev` followed by `make verify-sync`; all three end with exit code 0.
- ./artifacts/t5-outcomes.md lists the five deliverables and the five acceptance checks of ./source.md, each with one sentence on its outcome and the evidence file that shows it, and names the open point of the Constraints with the coordinator's answer.
- Start state: none, launch path unchanged: src/superclaude/cli/install_user_setup.py:714
