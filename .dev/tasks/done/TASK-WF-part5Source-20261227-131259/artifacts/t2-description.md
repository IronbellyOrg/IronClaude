## In plain words

Background: `docs/testing/` holds the test records of every release. This is part 5 of 5 of the work on those records.
What each answer does: No answer needed.
Risks: the maintained copies keep the 5.0.0 step text, so a newer guide can drift from them.

Refs IronbellyOrg/IronClaude#1790

## What this part does

- Adds maintained copies of the last two borrowed 5.0.0 guides, D08 (`ccsession`) and E02 (`ccsession` model data publishing), under `docs/testing/release/guides/`, byte for byte. All 11 borrowed guides are now maintained copies.
- Points the five remaining `reuse:` lines and line 5 of G17 at the copies; no `reuse:` line names `docs/testing/v5.0.0/` any more.
- Updates the two statements of where the step text lives in `docs/designs/sc-release-testing.md`.
- Tightens `test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy`: it now fails on any `reuse:` line that names a 5.0.0 file. It failed before these edits and passes after them.

The old guides stay where they are. No file is removed, moved or merged.

## Size

About 1,020 changed lines of delivery files, under the 1,500 limit; 1,004 of them are the two copies. The records under `.dev/tasks/` are not counted. The coordinator accepted leaving them out; this is not the owner's ruling.

## Outcome of each audit finding

- C-0328: fixed (`.gitignore`, 2b71eb40f6)
- C-0329: fixed (`.gitignore`, 2b71eb40f6)
- C-0330: fixed (`.gitignore`, 2b71eb40f6)
- C-1510: fixed (`.gitignore`, 2b71eb40f6)
- C-1508: fixed (`docs/testing/README.md`, 2b71eb40f6). The two guide sets with no reader are kept.
- C-1511: fixed (`docs/testing/README.md`, `docs/testing/release/README.md` and the statements in G15, G17, G18 and the design, 2b71eb40f6)
- C-0133: not a defect. It observes that a historical guide tests removed commands; `docs/testing/v5.0.0/README.md:38` lists it as part of that record.
- C-0134: not a defect. Same; `docs/testing/v5.0.0/README.md:44`.
- C-0135: not a defect. Same; `docs/testing/v5.0.0/README.md:45`.
- C-0136: not a defect. A later record cites it as the guide it supersedes: `docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md:7`.
- C-0137: not a defect. `docs/testing/v6.4.0/README.md:3` says the folder is that release's record, and `docs/testing/README.md:5` keeps every record.
- C-0138: not a defect. `docs/testing/v6.4.1/post-release-report.md:1` is part of a release record, which `docs/testing/README.md:5` keeps.
- C-0139: not a defect. `docs/testing/v6.5.0/post-release-report.md:1` is part of a release record, which `docs/testing/README.md:5` keeps.
- C-1509: fixed by parts 1 to 5 (pull requests 1988, 2000, 2003 and 2013, merged as d4036b590, 7f0a94f54, 6860b9799 and c716bb53e, and this pull request).
- C-1514: known note. `docs/testing/v6.4.1/audit.log` is not in the repository and is not reconstructed.
- C-1515: known note. `docs/testing/v6.5.0/audit.log` is not in the repository and is not reconstructed.
- C-1501: known note. It asks for a new banner in an old record; the issue limits edits there to the line a test forces.
- C-1504: known note. Same reason.
- C-1505: known note. Same reason; nothing is removed.
- C-1506: known note. Same reason; nothing is removed.
- C-1502: known note. The task brief is not moved or deleted.
- C-0131: known note. Same file, same reason.
- C-1503: known note. The task brief is not moved or deleted.
- C-0132: known note. Same file, same reason.
- C-1507: known note. The long log stays.

The issue's first criterion is **not met as written**: it allows only fixed, not a defect, or a named follow-up issue, and 11 findings are kept as known notes. They were not moved to follow-up issues because the owner ordered: "No follow up issues are to be filed anymore".

## Checks

No local run of the full test suite: the hosted checks are the full gate. The release tests and lint pass.

## Known notes

- `docs/testing/v6.4.0/sysop/E02-ccsession-model-data-publishing.md` is a much newer version of the E02 guide than the 5.0.0 one copied here. The copy is kept because the `reuse:` line cites the 5.0.0 step numbers.
- In the authoring worktree the sync check reports `sc-coordinator-protocol` as different: the ignored local copy `.claude/skills/sc-coordinator-protocol/` holds a leftover `templates/entry.md` that the sources no longer have. The same check passes on a fresh copy of the sources, which the coordinator accepted as meeting the requirement. The file was not deleted.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
