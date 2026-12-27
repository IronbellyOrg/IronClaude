---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part13Source-20261227-002139
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 13 of issue 1766: Understand-Anything is no longer installed by default

Source: ./source.md
Goal: A fresh install writes no entry for the plugin Understand-Anything and installs no such plugin; its pinned entry stays in IronClaude's catalog, so a user who switches the plugin on by hand still gets it at the pinned commit; an entry a user already has is left as it is; and the code, tests, guide and changelog no longer treat the plugin as a default.

## Constraints

- Scope is the deliverables of ./source.md as changed by its section "Coordinator amendment of 2026-12-26 23:09 UTC". Files that may change: `src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/cli/install_user_setup.py`, `tests/cli/test_install_user_setup.py`, `docs/getting-started/installation.md`, `CHANGELOG.md`. No other product file changes; the release test records under `docs/testing/` stay as they are.
- The third entry of `ironclaudeMarketplace.plugins` in the defaults file (lines 80 to 90: name, ref and sha of the plugin) stays byte for byte. The only change to that file is the deletion of line 41.
- `_write_catalog` (lines 417 to 424 of the installer) and the block that calls it (the `if any(p in pinned for p in wanted):` block, lines 509 to 535) are not changed. No mechanism is added that keeps, merges or copies catalog entries.
- The installer never deletes, uninstalls or switches off a copy of the plugin a user already has. An install over settings that hold `understand-anything@ironclaude` or `understand-anything@understand-anything` leaves each entry with the value the user has.
- The one change of behaviour in the installer, needed for point 3 of the amendment and named to the coordinator with this plan: `install_plugins` builds its work list `wanted` today only from the ids under `enabledPlugins` of the shipped defaults (line 460). With line 41 of the defaults gone, a user's `understand-anything@ironclaude: true` would no longer be installed or moved to its pin. Task 1 therefore builds `wanted` from the default ids followed by the ids of the shipped catalog, each only when the user's settings hold it as `true`. Effect beyond this plugin: none today, because the two other catalog ids are defaults already; from now on any plugin the shipped catalog lists is installed at its pin when a user switches it on.
- Nothing in this plan rests on the claim that a plugin missing from its catalog cannot load; that claim stays unverified.
- Kept from part 03 and not changed: the version pin of the browser download (`_PLAYWRIGHT_VERSION` in `src/superclaude/cli/install_user_setup.py`) and the handling of odd Orca output (`_find_orca`). Their tests `test_playwright_installer_is_version_pinned`, `test_playwright_browser_installs_chromium_when_none` and `test_odd_orca_output_is_not_a_crash` in `tests/cli/test_install_user_setup.py` stay unchanged and pass.
- Before a line, function or test is removed or renamed, the reference search for its name is run and saved: `git grep -n -F '<name>' -- . ':!.dev' ':!.claude-audit'`. Every hit is updated or named as staying, with the reason.
- Changed and new tests are written first and must fail before the product edit they belong to; the failing run is saved as evidence. A test that only states behaviour which holds before and after (named as such in its task) is exempt.
- Every test runs with the environment variable HOME set to a new temporary folder. `superclaude install`, `superclaude update` and `superclaude doctor` are never run by hand, and nothing is installed on this machine. Tests replace every outside program (`claude`, `orca`, `npx`) with a fake.
- No key, token or password value appears in any command, test or record.
- No full test run without the coordinator's word; the affected test file is `tests/cli/test_install_user_setup.py`. No commit and no push without the coordinator's word.
- `.claude/` is never staged. No GitHub issue is created.

## Phase 1: The defaults no longer switch the plugin on, and a copy a user switched on still gets its pin

## Task 1: Delete the default-on entry and keep the pin working for a user who has the plugin on

Files: `src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/cli/install_user_setup.py` (only the line that builds `wanted`) and `tests/cli/test_install_user_setup.py`. Delivers points 1 and 3 of the amendment in ./source.md and acceptance checks 1 and 2.

First save to ./artifacts/t1-refs-before.md, each as its own section and before any edit: `git grep -n -i -F 'understand-anything' -- . ':!.dev' ':!.claude-audit'`, and `git grep -n -F '<name>' -- . ':!.dev' ':!.claude-audit'` for `test_understand_anything_opt_out_survives_the_move`, `test_defaults_ship_understand_anything_pinned` and `wanted`.

Step A, tests first (file `tests/cli/test_install_user_setup.py`):

- In `test_defaults_ship_understand_anything_pinned` (line 178) replace the assertion of line 181 (the default is `true`) with: the id `understand-anything@ironclaude` is not a key of `enabledPlugins`. The rest of the test (the catalog entry with its name, ref and commit `UNDERSTAND_ANYTHING_SHA`, and the check that `Lum1104` appears nowhere outside the catalog) stays as it is.
- Add a test of the exact set of the shipped defaults: the keys of `enabledPlugins` are exactly the eight ids `frontend-design@claude-plugins-official`, `playwright@claude-plugins-official`, `notion@claude-plugins-official`, `dropbox@claude-plugins-official`, `google-cloud-storage@claude-plugins-official`, `skill-creator@claude-plugins-official`, `ponytail@ironclaude`, `typesafe@ironclaude`; the names of the catalog entries are exactly `ponytail`, `typesafe` and `understand-anything`; and every `enabledPlugins` id that ends with `@ironclaude` has a catalog entry (this direction only).
- Add a test of a fresh home: `apply_settings_defaults` on an empty temporary home writes exactly those eight ids under `enabledPlugins`; `install_plugins` with a fake `claude` then writes a catalog file equal to the shipped catalog, and no command it runs names `understand-anything`.
- Replace `test_understand_anything_opt_out_survives_the_move` (lines 357 to 384) with `test_understand_anything_entries_are_left_as_the_user_has_them`: for each of the starting values `{}`, `{old: False}`, `{old: True}`, `{new: True}`, `{new: False}`, `{old: True, new: False}` and `{old: False, new: True}` (old is `understand-anything@understand-anything`, new is `understand-anything@ironclaude`), `apply_settings_defaults` leaves both ids exactly as they were (an id that was absent stays absent) and a second run reports nothing to add; for the starting values where new is `False` or absent, `install_plugins` with a fake `claude` runs no command that names the new id.
- Add `test_plugins_install_a_catalog_plugin_the_user_switched_on`: a home whose settings hold `{new: True}` and no install record: `install_plugins` with a fake `claude` runs `plugin marketplace add <home>/.claude/ironclaude-marketplace` before `plugin install understand-anything@ironclaude --scope user -y`, and the settings value is still `true` afterwards. A second case with `{new: False}`: no command names the id, and the value is still `false`.
- In `test_plugins_install_missing_enabled_defaults` remove line 778 and the block of lines 793 to 802, and add the assertion that no install command names `understand-anything@ironclaude`. The assertion of line 784 (the written catalog equals the shipped catalog) stays.
- In `test_settings_defaults_carry_old_ponytail_opt_out` remove line 341 (it switched off an id the defaults no longer add).

Save the run of the test file at this point as ./artifacts/t1-red.md.

Step B: in `src/superclaude/cli/user_settings_defaults.json` delete line 41 (`"understand-anything@ironclaude": true,`). Nothing else in the file changes. Save the run of the test file at this point as ./artifacts/t1-red-2.md.

Step C: in `install_plugins` remove the line that builds `wanted` (line 460) and build it right after `pinned` (lines 474 to 477, which do not move): the ids under `enabledPlugins` of the defaults, followed by the ids of `pinned` not already listed, each kept only when `enabled.get(p) is True`. `wanted` is not read between line 460 and line 478, so no other line moves. Update the first line of the function's description to say that it downloads the default plugins the user has not disabled and the catalog plugins the user switched on.

Acceptance criteria:
- ./artifacts/t1-refs-before.md holds the four search outputs made before any edit. The hits of `wanted` outside `install_plugins` and the tests' own local variables are listed as untouched.
- ./artifacts/t1-red.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py` after Step A and before Step B; it shows `test_defaults_ship_understand_anything_pinned`, the exact-set test, the fresh-home test, `test_understand_anything_entries_are_left_as_the_user_has_them`, `test_plugins_install_missing_enabled_defaults` and `test_settings_defaults_carry_old_ponytail_opt_out` (its last assertion, that no catalog folder is written) failing. `test_plugins_install_a_catalog_plugin_the_user_switched_on` passes at this point because the id is still a default; its failing run is the next one.
- ./artifacts/t1-red-2.md is the evidence summary of the same command after Step B and before Step C; it shows `test_plugins_install_a_catalog_plugin_the_user_switched_on` (its `true` case), `test_plugins_move_understand_anything_to_its_pin` and `test_both_copies_on_prints_how_to_remove_the_unpinned_one` failing, which is the gap Step C closes.
- `git diff -- src/superclaude/cli/user_settings_defaults.json` shows exactly one deleted line and no added line, saved in ./artifacts/t1-defaults-diff.md. The file parses as JSON, holds eight `enabledPlugins` ids and three catalog entries.
- ./artifacts/t1-tests.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py` with HOME set to a temporary folder after Step C; every test passes. Among them, unchanged by this task: `test_plugins_move_understand_anything_to_its_pin` (a copy switched on and installed at another commit is updated to the pin, and one at the pin gives "already installed"), `test_both_copies_on_prints_how_to_remove_the_unpinned_one`, `test_plugins_move_typesafe_to_its_pin`, `test_plugins_move_ponytail_to_a_new_pin`, `test_plugins_keep_ponytail_at_its_pin`, `test_plugins_refuse_a_foreign_ironclaude_marketplace`, `test_skill_creator_installs_unless_switched_off`, and the part 03 tests named in the Constraints.
- `git diff -- src/superclaude/cli/install_user_setup.py` shows changed lines only in the description of `install_plugins` and in the building of `wanted`; no changed line in `_write_catalog` or in the `if any(p in pinned for p in wanted):` block. Saved in ./artifacts/t1-installer-diff.md.
- The one caller of `install_plugins` outside the tests (line 714) passes the same arguments as before and is not edited.
- ./artifacts/t1-lint.md is the evidence summary of `uv run ruff check` and `uv run ruff format --check` on the installer and the test file, with no finding.
- Start state: none, reads no runtime id at start: src/superclaude/cli/install_user_setup.py:441

## Phase 2: The installer holds no code that only served the default

## Task 2: Remove the rename entry that has no effect now, and record why the rest stays

Depends on: Task 1

Files: `src/superclaude/cli/install_user_setup.py` and `tests/cli/test_install_user_setup.py`. Delivers deliverable 2 of ./source.md as narrowed by point 3 of the amendment ("Remove only code that exists to switch the plugin on by default or that has no effect once the default is gone ... and say for every line you keep why it stays").

Save first, each as its own section of ./artifacts/t2-refs-before.md: `git grep -n -F '<name>' -- . ':!.dev' ':!.claude-audit'` for `_RENAMED_PLUGINS`, `pinned_ua`, `old_ua` and `both_on`.

Test first: add to `test_defaults_ship_understand_anything_pinned` the assertion that `understand-anything@ironclaude` is not a key of `setup._RENAMED_PLUGINS` (the same form as line 168 for TypeSafe). Save its failing run as ./artifacts/t2-red.md.

Then remove or change:

- Remove the entry `"understand-anything@ironclaude": "understand-anything@understand-anything",` of `_RENAMED_PLUGINS` (line 53). Reason: `apply_settings_defaults` reads the map only for an id the defaults are about to add (line 274), and the defaults no longer add this id, so the entry can never be applied. The map keeps its `ponytail` entry and its comment.
- Line 490 read the unpinned id out of that entry; it becomes the plain text `old_ua = "understand-anything@understand-anything"`.
- The module description (lines 17 to 20) says third-party plugins "IronClaude enables by default" come from its own marketplace; reword it so that it also covers a catalog plugin that is not switched on by default (the catalog pins Ponytail and TypeSafe, which are defaults, and Understand-Anything, which a user may switch on).

Write ./artifacts/t2-kept.md: one line per kept place that names the plugin, with its reason. It must hold at least these:

- defaults file, the catalog entry (lines 80 to 90 before Task 1): kept by point 1 of the amendment; it is what installs a hand-switched copy at the pinned commit.
- installer, `pinned_ua`, `old_ua`, the block that builds `both_on` and its three uses in the return values: kept because a user can still have both copies switched on, the advice text stays true (it is printed only when the pinned copy is installed at its pin), and it only prints; `test_both_copies_on_prints_how_to_remove_the_unpinned_one` covers it unchanged.
- tests, `UNDERSTAND_ANYTHING_SHA`, `test_defaults_ship_understand_anything_pinned`, `test_plugins_move_understand_anything_to_its_pin`, `test_both_copies_on_prints_how_to_remove_the_unpinned_one`, the tests added or renamed in Task 1, and the comment in `test_defaults_ship_typesafe_pinned` (lines 157 to 159, true as long as the catalog entry stays): they prove point 3 of the amendment.

Acceptance criteria:
- ./artifacts/t2-refs-before.md holds the four search outputs made before the edit; ./artifacts/t2-refs-after.md holds the same four after it and shows `_RENAMED_PLUGINS` read at one place in `apply_settings_defaults` and by the two tests, and no reader of the removed entry left.
- ./artifacts/t2-red.md shows the new assertion failing before the installer edit.
- `test_settings_defaults_carry_old_ponytail_opt_out` passes, which shows the rename map still works for its remaining entry.
- ./artifacts/t2-tests.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py` with HOME set to a temporary folder; every test passes, `test_both_copies_on_prints_how_to_remove_the_unpinned_one` among them and unchanged.
- ./artifacts/t2-kept.md exists and every hit of `git grep -n -i -F 'understand-anything' -- src tests` after this task is covered by one of its lines.
- ./artifacts/t2-lint.md is the evidence summary of `uv run ruff check` and `uv run ruff format --check` on the two files, with no finding.
- The diff of this task touches only the two files named above.
- Start state: none, reads no runtime id at start: src/superclaude/cli/install_user_setup.py:441

## Phase 3: The guide says what is installed, how to switch the plugin on by hand and how to remove a copy

## Task 3: Update the installation guide

Depends on: Task 2

File: `docs/getting-started/installation.md`. Delivers deliverable 3 of ./source.md and the guide part of point 4 of the amendment.

- Replace the paragraph "Understand-Anything." (lines 451 to 465) with one headed "Understand-Anything is no longer installed by default.". It says: IronClaude no longer switches the plugin on or installs it. Its pinned entry (version v2.10.6 at a fixed commit) stays in IronClaude's catalog, so you can switch it on by hand: set `"understand-anything@ironclaude": true` under `enabledPlugins` in `~/.claude/settings.json` and run `superclaude install`; the plugin is then installed at the pinned commit, and a copy installed at another commit is updated to it. An entry your settings already hold, `true` or `false`, is left as it is. What the paragraph says today about what the plugin does when it is on stays.
- Rewrite the paragraph "Moving from the unpinned ..." (lines 467 to 490) as the removal paragraph: versions before this one installed the unpinned copy `understand-anything@understand-anything`; the installer leaves it as it is and no longer adds the pinned copy beside it. Keep the command `claude plugin marketplace remove understand-anything` in its code block, with the existing sentences on what it removes and what it does not touch. Keep the sentence that the installer prints one line of advice when both copies are on and the pinned one is at its pin. Add how to remove the pinned copy: `claude plugin uninstall understand-anything@ironclaude`, and set its key under `enabledPlugins` to `false` or delete the key, so that the next install does not put it back.
- In the table of defaults remove the row `enabledPlugins.understand-anything@ironclaude` (line 690).
- In the sentence above the table (line 666) correct the counts to what the defaults file holds after Task 1: 27 entries, of them 8 plugins.
- In the sentence under the table (line 695) the `ironclaude` marketplace holds the pins for Ponytail and TypeSafe and the pin for Understand-Anything, which is not switched on by default.

Acceptance criteria:
- The guide describes the plugin nowhere as a default or as installed by default; every remaining line that names it is in the two paragraphs above or in the sentence under the table. ./artifacts/t3-search.md holds `git grep -n -i -F 'understand-anything' -- docs/getting-started/installation.md` after the edit and shows this.
- The two removal commands and the settings line for switching the plugin on are present, each in a code block or code span.
- The counts in the sentence above the table equal the defaults file: ./artifacts/t3-counts.md holds the output of a short read-only count of the defaults file (top-level keys without the catalog, `env` names, `modelSettings` models, plugins, marketplaces) beside the sentence.
- The Playwright paragraph with `npx -y playwright@1.66.1` (line 447) and the Ponytail and TypeSafe paragraphs are unchanged.
- The diff of this task touches only `docs/getting-started/installation.md`.
- Start state: none, launch path unchanged: src/superclaude/cli/install_user_setup.py:714

## Phase 4: Changelog and the closing evidence

## Task 4: Write the changelog entry and save the closing checks

Depends on: Task 3

File: `CHANGELOG.md`. Delivers the changelog part of deliverable 4, deliverable 5 and the closing search of point 4 of the amendment.

- The part 03 entry under `## [Unreleased]` (lines 42 to 48) was never released. Change its title to "Changed: the browser download is pinned, and odd Orca output is no longer a crash (issue 1766, part 03)" and remove its three bullets on the plugin (lines 44 to 46). Its two other bullets (lines 47 and 48) stay word for word.
- Add at the top of `## [Unreleased]` the entry "Changed: Understand-Anything is no longer installed by default (issue 1766, part 13)" with these points: the settings defaults no longer switch the plugin on, so a fresh install neither writes its entry nor installs it; its pinned entry stays in IronClaude's catalog, so a user can switch it on by hand and it is installed at the pinned commit; an entry already in your settings is left as it is, and a copy you have switched on keeps being moved to the pin; the installer no longer adds the pinned copy beside an unpinned one; the guide `docs/getting-started/installation.md` names the commands that remove a copy. One more bullet says that no separate issue asked for the default, so none is closed, and that the fresh-install check of part 03 for this plugin lapses.

Acceptance criteria:
- ./artifacts/t4-refs-after.md holds `git grep -n -i -F 'understand-anything' -- . ':!.dev' ':!.claude-audit'` after all edits, and under it one line per group of hits with its reason. Every hit is in one of these: the pinned catalog entry of the defaults file; a line of ./artifacts/t2-kept.md; a released changelog line; the new part 13 entry; a release test record under `docs/testing/`; the two guide paragraphs and the sentence under the table. The defaults file has no hit under `enabledPlugins`.
- ./artifacts/t4-tests.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py tests/cli/test_update_command.py tests/unit/test_cli_install.py` with HOME set to a temporary folder; every test passes.
- ./artifacts/t4-part03.md is the evidence summary of `uv run pytest tests/cli/test_install_user_setup.py -k "odd_orca_output or playwright_browser or version_pinned"` with HOME set to a temporary folder; every selected test passes, and `git diff origin/integration -- src/superclaude/cli/install_user_setup.py` shows no changed line in `_find_orca`, `_PLAYWRIGHT_VERSION` or `configure_playwright_browser`.
- ./artifacts/t4-lint.md is the evidence summary of `make lint`, and ./artifacts/t4-sync.md of `make sync-dev` followed by `make verify-sync`; all three end with exit code 0.
- ./artifacts/t4-outcomes.md lists deliverables 2 to 5 and acceptance checks 1, 2, 4 and 5 of ./source.md and the four points of its amendment, each with one sentence on its outcome and the evidence file that shows it, and names the change to `wanted` with the coordinator's answer to it.
- Start state: none, launch path unchanged: src/superclaude/cli/install_user_setup.py:714
