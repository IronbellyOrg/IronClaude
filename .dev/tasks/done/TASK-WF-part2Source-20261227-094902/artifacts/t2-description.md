## In plain words

Background: `docs/testing/` holds the test records of every release. This is part 2 of 5 of the work on those records.
What each answer does: No answer needed.
Risks: the release test still borrows 7 guides from the 5.0.0 record until parts 3 to 5 land.

Refs IronbellyOrg/IronClaude#1790

## What this part does

- Adds maintained copies of two 5.0.0 guides, D09 (freshness hooks) and D14 (swarm), under `docs/testing/release/guides/`, byte for byte.
- Points the `reuse:` lines of G15 and G09 and the example in the release README at the copies, and rewords line 5 of G15 and G09.

The old guides stay where they are. No file is removed, moved or merged.

## Split

Part 3: guides D03 and D16, and line 5 of G12. Part 4: D05, D06 and E01. Part 5: D08 and E02, line 5 of G17, and the guide location statements in `docs/designs/sc-release-testing.md`. The count of old-folder `reuse:` lines goes from 37 to 25 here and reaches 0 after part 5.

Audit finding C-1509 (the release test depends on the oldest folder) is partly done: 4 of the 11 borrowed guides are now maintained copies.

## Size

About 1,160 changed lines of delivery files, under the 1,500 limit; 1,129 of them are the two copies. The records under `.dev/tasks/` (a few hundred lines) are not counted. The coordinator accepted leaving them out for part 1; this is not the owner's ruling.

## Checks

No local run of the full test suite: the hosted checks are the full gate. The release tests (2039 passed) and lint pass.

## Known note

In the authoring worktree the sync check reports `sc-coordinator-protocol` as different: the ignored local copy `.claude/skills/sc-coordinator-protocol/` holds a leftover `templates/entry.md` that the sources no longer have. This branch changes nothing under `src/`. The same check passes on a fresh copy of the sources, which the coordinator accepted as meeting the requirement. The file was not deleted.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
