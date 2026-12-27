## In plain words

Background: `docs/testing/` holds the test records of every release. This is part 4 of 5 of the work on those records.
What each answer does: No answer needed.
Risks: the release test still borrows 2 guides from the 5.0.0 record until part 5 lands.

Refs IronbellyOrg/IronClaude#1790

## What this part does

- Adds maintained copies of three 5.0.0 guides, D05 (routing and core files), D06 (plan, implement and review cap) and E01 (`ccsession` tier policy), under `docs/testing/release/guides/`, byte for byte.
- Points the 13 `reuse:` lines of G01, G02, G04 and G17 at the copies.

The old guides stay where they are. No file is removed, moved or merged.

## Split

Part 5: guides D08 and E02, line 5 of G17, and the guide location statements in `docs/designs/sc-release-testing.md`. The count of old-folder `reuse:` lines goes from 19 to 6 here and reaches 0 after part 5.

Audit finding C-1509 (the release test depends on the oldest folder) is partly done: 9 of the 11 borrowed guides are now maintained copies.

## Size

About 1,055 changed lines of delivery files, under the 1,500 limit; 1,042 of them are the three copies. The records under `.dev/tasks/` are not counted. The coordinator accepted leaving them out; this is not the owner's ruling.

## Checks

No local run of the full test suite: the hosted checks are the full gate. The release tests and lint pass.

## Known note

In the authoring worktree the sync check reports `sc-coordinator-protocol` as different: the ignored local copy `.claude/skills/sc-coordinator-protocol/` holds a leftover `templates/entry.md` that the sources no longer have. This branch changes nothing under `src/`. The same check passes on a fresh copy of the sources, which the coordinator accepted as meeting the requirement. The file was not deleted.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
