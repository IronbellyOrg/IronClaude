# Task 1: what the reference searches of t1-refs-before.md showed

The four searches were run before any edit and saved in `./artifacts/t1-refs-before.md` (the evidence summary keeps part of the 430 output lines; the whole output is the copy its `raw:` line names). Sections of the whole output: lines 1 to 106 `understand-anything` in any case, lines 107 and 108 `test_understand_anything_opt_out_survives_the_move`, lines 109 and 110 `test_defaults_ship_understand_anything_pinned`, lines 111 to 430 `wanted`.

## `wanted`

Touched by this task:

- `src/superclaude/cli/install_user_setup.py`, in `install_plugins`: the line that built the list (line 460 before the edit) is removed and the list is built after `pinned`. Its readers at the former lines 480, 509, 534, 536, 547 and 593 are not edited.
- `tests/cli/test_install_user_setup.py` lines 755 to 757 before the edit: a local variable of `test_plugins_install_missing_enabled_defaults` (the settings it writes). Not renamed; the test changes only in its assertions.

Untouched, with the reason:

- `src/superclaude/cli/install_user_setup.py` lines 201 and 202: a local variable of the rules step (exclude patterns), not the plugin list.
- `tests/cli/test_install_user_setup.py` lines 810, 818, 832 and 834 before the edit: a parameter of `test_skill_creator_installs_unless_switched_off`, not the installer's list.
- Every other hit (other modules under `src/superclaude/`, `scripts/`, `plugins/`, `docs/`, `tests/` and one line of `CHANGELOG.md`): the same word used as a local name or in prose elsewhere; none reads `install_plugins` or its list.

## The two test names

- `test_understand_anything_opt_out_survives_the_move`: one hit, its definition in `tests/cli/test_install_user_setup.py` (line 357 before the edit). Replaced by `test_understand_anything_entries_are_left_as_the_user_has_them`.
- `test_defaults_ship_understand_anything_pinned`: one hit, its definition (line 178 before the edit). Kept; one assertion changed.

## `understand-anything` in any case (106 hits before the edit)

`CHANGELOG.md` 4, `docs/getting-started/installation.md` 15, release test records under `docs/testing/` 57, `src/superclaude/cli/install_user_setup.py` 3, `src/superclaude/cli/user_settings_defaults.json` 5, `tests/cli/test_install_user_setup.py` 21. This task changes the hit on line 41 of the defaults file and hits in the test file; the installer hits belong to Task 2, the guide to Task 3 and the changelog to Task 4.
