review: final, outside the 4-review cap

## Evidence block

### BEFORE (baseline)

File: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/archive/TASK-WF-part10Source-20261226-214121/TASK-WF-part10Source-20261226-214121.md`

- Line 6: `slug: TASK-WF-part10Source-20261226-214121`
- Line 86 (the Task 3 instruction): `... to be listed here. The fact that session-init.sh comes from src/superclaude/scripts/ stays in the comment. ...`

### AFTER (candidate)

File: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part10Source-20261226-214448/TASK-WF-part10Source-20261226-214448.md`

- Line 6: `slug: TASK-WF-part10Source-20261226-214448`
- Line 86, the added sentence: "The new comment does not spell the name `_FRESHNESS_SCRIPTS` (it says "this list"), so the search of the acceptance criteria lists the same files and the same number of lines as before."

## Findings

The changed text has no defect.

- The three comment lines being replaced (lines 34-36 of `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_hooks.py`) do not spell the list's name, and neither does the paragraph that stays (lines 38-44). A new comment that also leaves the name out therefore keeps the search result for that file at two hits (lines 45 and 276) when Task 3 captures it.
- The new sentence does not conflict with the three things the comment must say, or with the requirements file.

Two minor points sit in text this pass did not change. Neither blocks.

- **F1, origin=unchanged.** Note: the changelog wording in Task 4 (line 100) spells the list's name `_FRESHNESS_SCRIPTS`, so a search run after Task 4 will also list `CHANGELOG.md`, which has no such hit today. Task 3's check still passes, because its "after" search is saved before Task 4 runs. The requirements file does not ask the changelog to spell the name.
- **F2, origin=unchanged.** Note: the two evidence-saving commands (lines 35 and 58) still pass `--owner TASK-WF-part10Source-20261226-212827`, the name of the first, archived plan. That option only names the folder where the raw command output is kept (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/evidence/cli.py`, line 301). The summary files still go to the paths the checks name.

## Follow-up candidates

- F1: leave the list's name out of the changelog entry, or say in Task 3's outcome file that the later changelog line is expected.
- F2: put the current plan's name in the two `--owner` values.

## What I covered

- **The two changed lines.** I confirmed both in the old and the new plan.
- **The code the added sentence rests on.** I read the comment and the script list in `install_hooks.py`, and searched the repository (leaving out `.dev/`) for the list's name.
- **The "every script must be listed" wording.** The folder `src/superclaude/hooks/scripts/` holds only `.sh` and `.js` files, and the `Makefile` check (line 360) covers both.
- **Tests that edit the list by text matching.** The pattern in `tests/cli/test_verify_sync_hooks.py` (line 119) starts at the list assignment itself, so a comment without the name cannot disturb it.
- **The requirements file.** I compared Tasks 3 and 4 with it.
- **Not checked.** I ran no commands, so no search, test or `make` target was run. The full difference between the two plans is the one you supplied; I confirmed its lines but did not recompute it or the file checksums.

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the comment above the hook script list `_FRESHNESS_SCRIPTS` now says that the list holds every shipped hook script", "refs": [], "claim": "Note: the Task 4 changelog wording spells the list name, so a search run after Task 4 also lists CHANGELOG.md, although Task 3's saved comparison still passes because it is taken earlier."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-part10Source-20261226-212827 -- <command>", "refs": [], "claim": "Note: the evidence-saving commands still name the first archived plan as owner, which only changes the folder where raw command output is kept."}
```
