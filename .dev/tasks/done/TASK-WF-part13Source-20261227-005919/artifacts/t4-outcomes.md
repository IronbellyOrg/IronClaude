# Part 13 of issue 1766: outcome of each deliverable, acceptance check and amendment point

All evidence files named here are in this folder (`./artifacts/` of the package). Every test run used a temporary home folder; nothing was installed on this machine.

## Deliverables of ./source.md

- Deliverable 2 (installer code that exists only for this plugin is removed, each removal with its saved reference search): done. The `_RENAMED_PLUGINS` entry for the plugin is removed; the searches before and after are `t2-refs-before.md` and `t2-refs-after.md`, and `t2-kept.md` gives the reason for every place that still names the plugin.
- Deliverable 3 (the guide no longer describes the plugin as a default and keeps the removal commands): done. `t3-search.md` shows every remaining line of the guide that names the plugin; both removal commands are in code blocks.
- Deliverable 4 (the tests follow, and a changelog entry under Unreleased): done. `t4-tests.md` shows 216 tests of the three test files passing; the entry "Changed: Understand-Anything is no longer installed by default (issue 1766, part 13)" is at the top of `## [Unreleased]` in `CHANGELOG.md`.
- Deliverable 5 (no separate issue to close; the fresh-install check of part 03 lapses): done as text. The last bullet of the new changelog entry says both; no issue was created or closed.

## Acceptance checks of ./source.md

- Check 1 (an install into an empty temporary home writes no entry and installs no such plugin): met. `test_fresh_home_gets_no_understand_anything` passes in `t4-tests.md`; `t1-red.md` shows it failing before the change.
- Check 2 (an install over settings that hold the entry leaves it as the user has it): met. `test_understand_anything_entries_are_left_as_the_user_has_them` (eight starting values) passes in `t4-tests.md`.
- Check 4 (the pin of the browser download and the Orca output handling of part 03 are unchanged): met. `t4-part03.md` shows the 13 selected tests passing, and `t4-part03-diff.md` shows no changed line in `_find_orca`, `_PLAYWRIGHT_VERSION` or `configure_playwright_browser`.
- Check 5 (the installer tests pass with a temporary home folder): met. `t4-tests.md` (216 passed) and `t2-tests.md` (83 passed).

## The four points of the coordinator amendment

- Point 1 (delete only the default-on entry; the catalog entry stays byte for byte; exact-set test): done. `t1-defaults-diff.md` shows exactly one deleted line; `test_defaults_ship_exactly_these_plugins_and_catalog_entries` passes in `t4-tests.md`.
- Point 2 (`_write_catalog` and its caller are not changed; no new mechanism): held. `t4-part03-diff.md` is the whole difference of the installer against the main development branch and has no changed line in `_write_catalog` or in the `if any(p in pinned for p in wanted):` block.
- Point 3 (a user whose settings hold the pinned entry keeps being moved to the pin; true stays true, false stays false): shown. `test_plugins_move_understand_anything_to_its_pin`, `test_plugins_install_a_catalog_plugin_the_user_switched_on` and `test_understand_anything_entries_are_left_as_the_user_has_them` pass in `t4-tests.md`.
- Point 4 (guide and changelog say the plugin is no longer a default, that the pinned entry stays, and how to remove a copy; the closing search finds the name only in the allowed places): done. `t4-refs-after.md` holds the closing search with one line per group of hits; `t3-search.md` covers the guide.

## The change to the work list `wanted`

The installer built its work list `wanted` from the default plugins only. With the plugin no longer a default, a user who switched the pinned entry on by hand would never have got it installed. `install_plugins` in `src/superclaude/cli/install_user_setup.py` now builds the list from the default plugins plus the catalog plugins, and still keeps only the ids the user's settings hold as `true`. This was an open point of the plan. The coordinator's answer of 2026-12-27 (approval message of the plan, open point 1), in its own words: "The new build of the work list `wanted` is accepted. I read line 460 myself: default ids are already kept only when the user's value is true, so the default plugins behave as before, and a catalog plugin is installed only when the user switched it on. Name this change and this answer in t4-outcomes.md and in the pull request text." Evidence: `t1-installer-diff.md`, and `t1-red-2.md` (the test for a hand-switched plugin fails before the change) beside `t1-tests.md` (it passes after).

## Other closing checks

- `t4-lint.md`: `make lint` ended with exit code 0.
- `t4-sync.md`: `make sync-dev` followed by `make verify-sync` ended with exit code 0.

## Not tested

- No test shows that the real Claude Code program honours the pin for a plugin switched on by hand; the tests fake the `claude` program.
- The fresh-install check of part 03 for this plugin lapses.
- No full test run has been made yet; it waits for the coordinator's word.
