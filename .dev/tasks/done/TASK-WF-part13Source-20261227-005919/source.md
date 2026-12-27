# Part 13 of issue 1766: Understand-Anything is no longer installed by default

## In plain words

Background: the installer's default user settings switch on the plugin Understand-Anything for every user (`understand-anything@ironclaude` in `src/superclaude/cli/user_settings_defaults.json`), and part 03 pinned that entry to a fixed commit. The owner decided on 2026-12-26 22:03 UTC, in chat, in answer to the open check of part 03: "C1 - close the issue to install understand everything by default that is not planned. We don't need this installed on every workspace. Revert any work that's been done towards having this installed by default".

What each answer does: No answer needed.

Risks: a machine that already has the plugin keeps it until its user removes it; the installer must not delete a plugin a user may want. The pin of the browser download from part 03 is a different thing and stays.

## What it delivers

1. Replaced by the section "Coordinator amendment of 2026-12-26 23:09 UTC" below: only the default-on entry `understand-anything@ironclaude` is removed from `src/superclaude/cli/user_settings_defaults.json`; the pinned catalog entry stays.
2. Code in `src/superclaude/cli/install_user_setup.py` that exists only for this plugin is removed, each removal with its saved reference search.
3. `docs/getting-started/installation.md` no longer describes the plugin as a default; it keeps the commands a user needs to remove a copy an earlier install added.
4. The tests in `tests/cli/test_install_user_setup.py` follow, and a changelog entry under Unreleased says the plugin is no longer installed by default.
5. No separate issue asked for this default (a title search found none), so there is no issue to close; acceptance check 4 of part 03 (fresh install of the plugin on a throwaway workspace) lapses with this part.

## Acceptance checks

- An install into an empty temporary home folder writes no Understand-Anything entry to the settings and installs no such plugin.
- An install over settings that already hold the entry leaves that entry as the user has it, and says nothing false about it.
- Replaced by point 4 of the section "Coordinator amendment of 2026-12-26 23:09 UTC" below (where the closing search may find the plugin name).
- The pin of the browser download and the Orca output handling of part 03 are unchanged, shown by their tests.
- The installer tests pass with a temporary home folder; nothing is installed on a real home folder.

## Coordinator amendment of 2026-12-26 23:09 UTC

This section replaces deliverable 1 and acceptance check 3. It is a coordinator decision, not an owner ruling. The coordinator's words of 2026-12-26 23:09 UTC, as it quoted them on 2026-12-27: "A. ... Remove the default-on entry ... Keep the pinned catalog entry (name, ref and sha) unchanged." and "C would change that writer to keep entries the shipped catalog no longer lists. That loosens the 'exactly our pins' property for a one-time move, and a later removal from the catalog would never reach users. A control that holds less is the owner's alone to accept, so C is out without his word."

The four points, in the coordinator's words of 2026-12-27 (dispatch of task_14dfc45eac37):

- Point 1: "Task 1: delete only line 41 of src/superclaude/cli/user_settings_defaults.json (the default-on entry). The third catalog entry (lines 80 to 90, name, ref and sha) stays byte for byte. The exact-set test then says: eight ids under enabledPlugins; three catalog entries (ponytail, typesafe and the pinned one); every enabledPlugins id of the ironclaude marketplace has a catalog entry (one direction only). The fresh-home test stays as you wrote it (no settings entry, no install command for that plugin)."
- Point 2: "Task 3 is dropped whole. `_write_catalog` and its caller are not changed. No new mechanism." (Task 3 of the earlier plan made the installer keep catalog entries that the shipped catalog no longer lists.)
- Point 3: "Task 2: read again what an existing pinned copy needs. With the pinned entry still shipped, a user whose settings hold `understand-anything@ironclaude` keeps being moved to the pin as today; show with an existing or new test that this still holds (true stays true and is installed at the pin; false stays false and nothing is installed). Remove only code that exists to switch the plugin on by default or that has no effect once the default is gone, each with its saved reference search, and say for every line you keep why it stays."
- Point 4: "Tasks 4 and 5: the guide says the plugin is no longer installed by default, that its pinned entry stays in IronClaude's catalog so a user can switch it on by hand, and how to remove a copy. The changelog says the same. The closing search may find the plugin name in: the pinned catalog entry of the defaults file, the lines kept on purpose (each named with its reason), released changelog lines, the new changelog entry, release test records, and the guide paragraph."

Also from the coordinator: "The claim that a plugin missing from its catalog cannot load stays unverified and nothing rests on it now."

Fact found by the worker in the code, which the plan must handle for point 3: `install_plugins` in `src/superclaude/cli/install_user_setup.py` builds its work list `wanted` (line 460) only from the ids under `enabledPlugins` of the shipped defaults. Once line 41 of the defaults is deleted, a user's `understand-anything@ironclaude: true` is no longer in that list, so the plugin would be neither installed nor moved to its pin, and the catalog would not be written for it. To keep "true stays true and is installed at the pin", the work list must also hold every id of the shipped catalog that the user's settings switch on. This is a change to how `wanted` is built, not to `_write_catalog` or its caller.

## What it needs first

Part 10 merged (same files in `src/superclaude/cli/`).

## May it run in parallel with another part?

No.


## Revision 1

- Replaces package: TASK-WF-part13Source-20261227-002139 (archived under .dev/tasks/archive/TASK-WF-part13Source-20261227-002139/)
- Review report: .dev/tasks/archive/TASK-WF-part13Source-20261227-002139/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
