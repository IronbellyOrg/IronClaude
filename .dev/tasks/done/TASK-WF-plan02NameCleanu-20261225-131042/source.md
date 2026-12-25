# Session name cleanup: safe with linked folders, skips the running session, reports what it really deleted

Sub-issue 2 of 5 of issue 1779 (audit follow-up: 18 findings in the crash-recovery skill and the session launcher skill). Closes findings C-0711 (medium), C-0785 (low) and C-0777 (low).

## In plain words

Background: the session launcher skill has a cleanup (`--prune` in `src/superclaude/skills/ccsession-tag/session_keep.py`) that deletes saved session names whose conversation is gone. It does not look inside project folders that are links to another place, so a name whose conversation lives there is wrongly called stale and deleted, and a deleted name cannot be restored. Two smaller faults sit beside it: after a deletion it prints the planned size instead of the deleted size, and the running session's id is written without `export`, so the cleanup cannot recognise the running session when started from a tool call.
What each answer does: No answer needed. This is a work item; its plan is approved separately.
Risks: while a linked folder is present in the projects folder, the cleanup removes nothing at all. That is the safe side, and the message says why.

## What it delivers

1. In `session_keep.py`, a linked, non-hidden entry in the projects folder marks the inventory as incomplete in `transcripts` (line 416) and `copies_of` (line 451), and makes `has_conversation` (line 471) answer yes. All three change together: the first protects the plan, the other two protect the second look right before each delete. Links are not followed.
2. The message at lines 1002-1006 names the cause and the linked folders: "Some saved conversations could not be read (an unreadable or linked project folder), so nothing was called old or gone", followed by the folder names. The words "could not be read" stay, because existing tests check them.
3. A new field `deleted_size` in the result (`Pruned`), raised beside the deleted count (line 853). After an apply, lines 997 and 1215 print "Deleted N agent sessions (size)" with that figure. The preview and the question before deletion keep the planned total. The word "freed" is not used: the figure is the saved size of what was removed, not measured disk space.
4. `src/superclaude/skills/ccsession-tag/hooks/session-start.sh` line 30 writes `export CLAUDE_SESSION_ID=<value>`, with the value quoted by `printf %q` so it stays plain text when a shell reads the file.
5. One sentence about linked folders in the `--prune` section of `src/superclaude/skills/ccsession-tag/README.md`.

## Acceptance checks

- With one saved name whose conversation is only in a linked folder, a preview lists no stale entry and says why.
- After an apply that skips one of two sessions, the printed size is that of the deleted one.
- A program started after reading the hook's output file sees the session id.
- For every folder tree in the tests, the set of files deleted after the change is the same as before or smaller.
- The new tests were seen failing on the unfixed code for the finding's own reason. `tests/unit/test_session_keep.py` passes, then `make lint`, then `make sync-dev && make verify-sync`.

## Failing-first tests

All in `tests/unit/test_session_keep.py`, with a temporary home folder and made-up data. The hook tests give the hook, and the shell that reads its output file, a fixed environment of `PATH`, the temporary home and the temporary `CLAUDE_ENV_FILE` only, never the inherited one: with the inherited one a test could rename a real terminal tab.

| Test | Asserts | On the unfixed code |
|---|---|---|
| `test_a_conversation_in_a_linked_project_folder_keeps_its_name` | Inventory incomplete, no stale name, the output names the link; after apply the name file and the linked conversation are unchanged | fails |
| `test_a_folder_linked_after_the_plan_stops_the_delete` | Plan first, then add the link, then apply: a planned agent session and a planned stale name are both still there | fails |
| `test_a_dangling_project_link_makes_the_inventory_incomplete` | A link whose target is missing (it may be a disk that is not mounted) makes the inventory incomplete | fails |
| `test_the_size_after_apply_counts_only_deleted_sessions` | Two candidates of different sizes, one held back: the printed size is the other one's. When every candidate is skipped, no size above zero is printed | fails |
| `test_the_hook_exports_the_session_id` | After the hook runs, a new shell that reads its output file starts a child program that sees the id | fails |
| `test_the_hook_quotes_the_session_id` | Session id `x$(touch MARK)`: reading the file creates no `MARK` anywhere in the temporary folder | fails |
| Hidden link (guard) | A hidden link changes nothing; the existing test at line 136 stays as it is | passes before and after |

## Needs first

Nothing in code. Sub-issue 1 is merged first by policy, because it holds the only high finding.

## May run in parallel with

All four other sub-issues. It shares no source file and no test file with any of them.

## Size

About 1.75 hours of the issue's own estimate, plus the tests above. Well under 8 hours.

## Out of scope

Following linked folders. Detecting a real folder that is empty because its disk is not mounted. The `classify` command of the same file, which also skips linked lists (noted for a follow-up).

## Revision 1

- Replaces package: TASK-WF-plan02NameCleanu-20261225-125956 (archived under .dev/tasks/archive/TASK-WF-plan02NameCleanu-20261225-125956/)
- Review report: .dev/reflect/pre-TASK-WF-plan02NameCleanu-20261225-125956-20261225130518/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
