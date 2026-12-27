# Task 2: places that still name the plugin, and why each is kept

Source of the list: `git grep -n -i -F understand-anything -- src tests` after the Task 2 edits,
saved in full as `./t2-hits-after.md` (29 lines). Every one of those lines is covered below.

## src/superclaude/cli/user_settings_defaults.json

- Lines 80, 81, 84, 85 (the catalog entry: name, description, url, path): kept byte for byte. Point 1 of the amendment keeps the pinned entry in the catalog so that a user can switch the plugin on by hand and get the pinned commit.

## src/superclaude/cli/install_user_setup.py

- Line 489 (comment above the advice block), line 492 (`pinned_ua`), line 493 (`old_ua`, now a literal), and the `both_on` block that uses them (lines 494 to 507) with its three uses in return values (lines 558, 594, 596): kept. A user can still have both copies switched on. The advice is printed only when the pinned copy is installed at its pin, it only prints and changes nothing, and it is covered by `test_both_copies_on_prints_how_to_remove_the_unpinned_one`.

## tests/cli/test_install_user_setup.py

- Line 159 (comment in `test_defaults_ship_typesafe_pinned`): kept. It explains why the TypeSafe entry is checked by `repo`: the Understand-Anything catalog entry has `url` and `path` instead.
- Lines 182 to 186, 192, 193 (`test_defaults_ship_understand_anything_pinned`): kept. It checks that the catalog entry is still shipped at its pin, and now also that the plugin is not a default and has no entry in `_RENAMED_PLUGINS`. `UNDERSTAND_ANYTHING_SHA` is used by it (the constant itself holds only the commit, so it is not a hit).
- Line 219 (`test_defaults_ship_exactly_these_plugins_and_catalog_entries`): kept, Task 1 test. It pins the three catalog names.
- Line 236 (`test_fresh_home_gets_no_understand_anything`): kept, Task 1 test for a fresh home.
- Lines 399, 400 (`test_understand_anything_entries_are_left_as_the_user_has_them`): kept, Task 1 test that the installer leaves a user's entries as they are.
- Line 434 (`test_plugins_install_a_catalog_plugin_the_user_switched_on`): kept, Task 1 test for the plugin switched on by hand.
- Line 844 (`test_plugins_install_missing_enabled_defaults`): kept, the assertion that the default install list does not hold the plugin.
- Line 930 (`test_plugins_move_understand_anything_to_its_pin`): kept. A switched-on copy at another commit is still moved to the pin.
- Lines 965, 966, 968, 970, 980, 1000, 1009 (`test_both_copies_on_prints_how_to_remove_the_unpinned_one`): kept and unchanged by this task. It covers the advice block named above.

## Removed by this task

- The `_RENAMED_PLUGINS` entry `understand-anything@ironclaude` to `understand-anything@understand-anything`. `./t2-refs-after.md` shows `_RENAMED_PLUGINS` is read at one place (line 274, in `apply_settings_defaults`, by key lookup) and by two test assertions (lines 168 and 183); nothing reads the removed entry.
