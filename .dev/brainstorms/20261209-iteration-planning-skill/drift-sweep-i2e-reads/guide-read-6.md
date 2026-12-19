sha256 of the file the reader was given: e33da856f4e93996388a12ecee43895376c380b3369bd82c879ddb7230b62ca9
reader prompt: ./artifacts/reader-prompts/guide-read-6.md

| Status | Result |
|---|---|
| DONE | I read the iteration-plan section of `commands.md` (lines 463-509) against the driver and library code and sent the full report to team-lead. It has 0 wrong statements, 2 omissions, 5 wording notes, a list of what held, and what I did not read. |
| NEXT | None from me. |

**What I found:**
- **Omission 1 (line 469):** the list of rows that are "not written" reads as the whole rule. `apply.py` has more cases:
  - a row whose required earlier row did not end well;
  - a watcher piece on an issue that is already approved;
  - a row an earlier run settled whose value has since changed;
  - a row whose label, board item or option does not exist.
  
  Several of these end as `failed` or `drift` (exit 1).
- **Omission 2 (line 469):** a `task-merge` ruling is accepted only for the host the brief proposed, and only when `tasks.min_stories` is set and the task is below it. The text reads as if any small task can go into any task of the same person.
- **Notes (wording only):**
  - The refresh records no "wave R" line.
  - Not every built verb prints `dir=`: `status --stop <wait code>` and a `status` that stops on a bad config print none.
  - `already-correct` is written only when the journal already held the row as `verified`.
  - The `--resume` row says `--amend-config` moves the baseline without the "only when a key changed" condition.
  - The guard script that confines the worker agent was not in my file list, so I could not confirm "only read and fill one stub file".

I did not read `gh.py`, `tables.py`, `keys.py`, `render.py`, `journal.py`, `links.py`, `themes.py`, `selection.py`, `assignment.py`, `cards.py`, the guard script or `refs/`. I only grepped `SKILL.md` and the closeout-note part of `snapshot.py`.
