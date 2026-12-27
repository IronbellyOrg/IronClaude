## In plain words

Background: `docs/testing/` holds the test records of every release. This is part 1 of 5 of the work on those records.
What each answer does: No answer needed.
Risks: the release test still borrows 9 guides from the 5.0.0 record until parts 2 to 5 land.

Refs IronbellyOrg/IronClaude#1790

## What this part does

- Release `audit.log` files are no longer ignored.
- `docs/testing/README.md` says every record is kept. That rule was chosen on 2026-12-27 by an automated decision run, under the owner's order for open questions. It is not the owner's own ruling on the question.
- The release test reads maintained copies of the D07 and D12 guides.

## Split

Part 1 of 5, one pull request per part. Part 2: guides D09 and D14, and line 5 of G15 and G09. Part 3: D03 and D16, and line 5 of G12. Part 4: D05, D06 and E01. Part 5: D08 and E02, line 5 of G17, and the guide location statements in `docs/designs/sc-release-testing.md`. The count of old-folder `reuse:` lines goes from 41 to 37 here and reaches 0 after part 5.

## Size

Each part stays under 1,500 changed lines of delivery files. The records under `.dev/tasks/` (about 2,700 lines) are not counted. That is this plan's own reading of the limit, which names only deleted files as uncounted.

## Files outside the listed set

- `docs/testing/release/G18-installer-doctor.md`: its line 5 also said the old guides are never edited. Recorded as an exception to the listed files.

## Checks

No local run of the full test suite: the hosted checks are the full gate. The targeted tests, lint and sync results are recorded in the task records.

No file is removed, moved or merged.

## Outcome of each audit finding

- C-0328: fixed (`.gitignore`, COMMIT)
- C-0329: fixed (`.gitignore`, COMMIT)
- C-0330: fixed (`.gitignore`, COMMIT)
- C-1510: fixed (`.gitignore`, COMMIT)
- C-1508: fixed (`docs/testing/README.md`, COMMIT). The two guide sets with no reader are kept.
- C-1511: fixed (`docs/testing/README.md`, `docs/testing/release/README.md` and the statements in G15, G17, G18 and the design, COMMIT)
- C-0133: not a defect. It observes that a historical guide tests removed commands; `docs/testing/v5.0.0/README.md:38` lists it as part of that record.
- C-0134: not a defect. Same; `docs/testing/v5.0.0/README.md:44`.
- C-0135: not a defect. Same; `docs/testing/v5.0.0/README.md:45`.
- C-0136: not a defect. A later record cites it as the guide it supersedes: `docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md:7`.
- C-0137: not a defect. `docs/testing/v6.4.0/README.md:3` says the folder is that release's record, and `docs/testing/README.md:5` keeps every record.
- C-0138: not a defect. `docs/testing/v6.4.1/post-release-report.md:1` is part of a release record, which `docs/testing/README.md:5` keeps.
- C-0139: not a defect. `docs/testing/v6.5.0/post-release-report.md:1` is part of a release record, which `docs/testing/README.md:5` keeps.
- C-1509: known note. Part 1 of 5 moves 2 of the 11 borrowed guides.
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
