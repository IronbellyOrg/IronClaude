## In plain words

Background: `docs/testing/` holds the test records of every release. This is part 3 of 5 of the work on those records.
What each answer does: No answer needed.
Risks: the release test still borrows 5 guides from the 5.0.0 record until parts 4 and 5 land.

Refs IronbellyOrg/IronClaude#1790

## What this part does

- Adds maintained copies of two 5.0.0 guides, D03 (code graph) and D16 (init-lite, recommend and ic), under `docs/testing/release/guides/`, byte for byte.
- Points the six `reuse:` lines of G12 and G01 at the copies, and repoints the two paths on line 5 of G12.

The old guides stay where they are. No file is removed, moved or merged.

## Split

Part 4: D05, D06 and E01. Part 5: D08 and E02, line 5 of G17, and the guide location statements in `docs/designs/sc-release-testing.md`. The count of old-folder `reuse:` lines goes from 25 to 19 here and reaches 0 after part 5.

Audit finding C-1509 (the release test depends on the oldest folder) is partly done: 6 of the 11 borrowed guides are now maintained copies.

## Size

About 1,120 changed lines of delivery files, under the 1,500 limit; 1,107 of them are the two copies. The records under `.dev/tasks/` are not counted. The coordinator accepted leaving them out; this is not the owner's ruling.

## Checks

No local run of the full test suite: the hosted checks are the full gate. The release tests and lint pass.

## Known note

In the authoring worktree the sync check reports `sc-coordinator-protocol` as different: the ignored local copy `.claude/skills/sc-coordinator-protocol/` holds a leftover `templates/entry.md` that the sources no longer have. This branch changes nothing under `src/`. The same check passes on a fresh copy of the sources, which the coordinator accepted as meeting the requirement. The file was not deleted.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
