# Part 13 of issue 1766: Understand-Anything is no longer installed by default

## In plain words

Background: the installer's default user settings switch on the plugin Understand-Anything for every user (`understand-anything@ironclaude` in `src/superclaude/cli/user_settings_defaults.json`), and part 03 pinned that entry to a fixed commit. The owner decided on 2026-12-26 22:03 UTC, in chat, in answer to the open check of part 03: "C1 - close the issue to install understand everything by default that is not planned. We don't need this installed on every workspace. Revert any work that's been done towards having this installed by default".

What each answer does: No answer needed.

Risks: a machine that already has the plugin keeps it until its user removes it; the installer must not delete a plugin a user may want. The pin of the browser download from part 03 is a different thing and stays.

## What it delivers

1. The default-on entry `understand-anything@ironclaude` and its marketplace pin are removed from `src/superclaude/cli/user_settings_defaults.json`.
2. Code in `src/superclaude/cli/install_user_setup.py` that exists only for this plugin is removed, each removal with its saved reference search.
3. `docs/getting-started/installation.md` no longer describes the plugin as a default; it keeps the commands a user needs to remove a copy an earlier install added.
4. The tests in `tests/cli/test_install_user_setup.py` follow, and a changelog entry under Unreleased says the plugin is no longer installed by default.
5. No separate issue asked for this default (a title search found none), so there is no issue to close; acceptance check 4 of part 03 (fresh install of the plugin on a throwaway workspace) lapses with this part.

## Acceptance checks

- An install into an empty temporary home folder writes no Understand-Anything entry to the settings and installs no such plugin.
- An install over settings that already hold the entry leaves that entry as the user has it, and says nothing false about it.
- A search for the plugin name finds only released changelog lines, release test transcripts and the removal advice in the installation guide.
- The pin of the browser download and the Orca output handling of part 03 are unchanged, shown by their tests.
- The installer tests pass with a temporary home folder; nothing is installed on a real home folder.

## What it needs first

Part 10 merged (same files in `src/superclaude/cli/`).

## May it run in parallel with another part?

No.


## Revision 1

- Replaces package: TASK-WF-part13Source-20261226-230724 (archived under .dev/tasks/archive/TASK-WF-part13Source-20261226-230724/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/archive/TASK-WF-part13Source-20261226-230724/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part13Source-20261227-000244 (archived under .dev/tasks/archive/TASK-WF-part13Source-20261227-000244/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/archive/TASK-WF-part13Source-20261227-000244/artifacts/reflect-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
