# Observation addendum (read-only file reads by the orchestrator, 2026-12-15T15:43Z; `date -u` 2026-12-15T15:43:32Z)

These are reads of existing files with the Read, Grep and Glob tools (no Orca CLI call, which the launch guard blocks). They run the file-only rows of diagnosability-tasklist.md. Run/arm: arm 1 (this host), artifact-file access.

## O14. TAB-REC (tasklist row TAB-REC)

- Grep of `/home/coder/.local/state/ccsession/orca-tabs` for `2471fb62` found exactly one record: `/home/coder/.local/state/ccsession/orca-tabs/7b22267d-b54f-4f4f-8172-cd48cda2424d+ba84e4bd-d44f-4b8c-9e15-971352928292`, line 1.
- Read of that record, all lines: line 1 `2471fb62-497b-40bb-8f15-efa296348b43`; line 2 `/home/coder/workspaces/worktrees/IronClaude/Coordinator`; line 3 `term_ff7e6e87-bac1-4135-beef-7c809a418aa2`.
- Outcome for the observable `rec-ok` (line 1 = 2471fb62, line 2 = the Coordinator worktree path, line 3 = the live handle): lines 1 and 2 are true; line 3 could not be compared with the live terminal handle (the Orca terminal list is blocked in this session), so `rec-ok` is unobserved as a whole. Mapping: consistent with hypothesis A of the devops-architect discriminator (a record exists for the standing session before any terminal connects); not a confirmation, because the handle comparison is missing.
- The same Grep for records whose line 2 is the Coordinator worktree path matched 207 output lines (the advocate for variant 1 reported 206 records; the parent's count agrees within one line); the directory holds 1196 records for all projects (`ls | wc -l`).
- Consequence for the fix: a record of the standing session exists and carries the Coordinator folder, so the design can find it; 207 records name the same folder, so "a record exists for the folder" cannot tell the standing session from the other 206 (it confirms variant 3's point that tab records are history and variant 1's `ambiguous`).

## O15. M1-TRIGGER (tasklist row M1-TRIGGER), partial

- Grep (count mode) of `/home/coder/.config/orca/logs/main.trace.ndjson` for the four restore time prefixes `2026-12-14T16:39`, `2026-12-14T01:53`, `2026-12-14T00:32`, `2026-12-13T22:41` found 0 lines. The trace file's time field format was not checked, so this is inconclusive: no trigger evidence found, and the row stays pending.

## Rows still not run
CMD-LEN (the daemon log keeps only `commandLength`, not the command text, per wave1_6-branch-B.md), TL-all and AL-ARGS (need the Orca CLI), SC-PATH (needs a shell run under a clean PATH; skipped under artifact-only access), P1-exact, P1-ref, P3-exact and P3-ref (need Orca or a disposable workspace).
