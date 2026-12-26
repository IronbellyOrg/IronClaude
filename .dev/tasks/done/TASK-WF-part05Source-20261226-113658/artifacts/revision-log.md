# Revision 2 log

- old package: TASK-WF-part05Source-20261226-112955
- new package: TASK-WF-part05Source-20261226-113658
- old plan sha256: 62b783e0d125cb65c37f368023073b0951d6dfcdddf76a005e8716db07da5109
- review report: .dev/tasks/archive/TASK-WF-part05Source-20261226-112955/artifacts/reflect-2/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 10, "note": 0}
- changed sections: Constraints, Task 1, Task 2, Task 3, Task 4, Task 5, Task 6
- route: medium

## Fix map

model_observed: claude-sonnet-5-6
| Status | Result |
|---|---|
| DONE | All 10 medium findings are applied to the plan copy. No blocking finding was open. |
| NEXT | The team lead runs the one final review of the copy. |

The plan copy is `/tmp/sc-workflow-revise.8rvb2aps/TASK-WF-part05Source-20261226-113658/TASK-WF-part05Source-20261226-113658.md`. It went from 35260 to 39254 bytes (4346 added, 352 deleted), and I edited no other file.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| R1:F1 | 162 | 0 |
| R1:F2 | 19 | 36 |
| R2:M1 | 1845 | 206 |
| R2:M2 | 154 | 0 |
| R2:M3 | 381 | 0 |
| R2:M4 | 344 | 110 |
| R2:M5 | 953 | 0 |
| R2:M6 | 138 | 0 |
| R2:M7 | 65 | 0 |
| R2:M8 | 285 | 0 |

I tried to send this to `team-lead`, and the session's launch guard hook blocked the message. I did not try another route, so this reply is the only copy.

Nothing was run, and I do not claim a pass. One thing I saw and did not change, because no listed finding asks for it: Task 2 (the gateway report) now reads the record of Task 1 (the proof that Claude Code fills in a `${NAME}` reference), but has no "Depends on: Task 1" line. Only the task order puts Task 1 first.

## Fix map

```fixmap-v1
R1:F1 applied The three references to the table of code places now give the archived package's full repository path, and that file exists.
R1:F2 applied The evidence command now says `--owner <this package's id>` instead of naming the replaced package.
R2:M1 applied The replaced-key message now depends on what the old entry held, read before removal, and a three-case test was added.
R2:M2 applied The pull request text must now say the reference was proven only for the user's settings, not for local or project scope.
R2:M3 applied A new criterion records the folder-wide test run in t6-acceptance.md, and the pull request text names it.
R2:M4 applied The dry-run test now looks for the "is not set" text, and the failing-first criterion counts nine tests and names which may pass.
R2:M5 applied The proof step now records a real gateway-style entry and a second add's outputs, and Task 2 uses what was recorded.
R2:M6 applied The Tavily test file now gets its own automatic fixture with a temporary home folder.
R2:M7 applied The test that keeps the existing server now also runs with the variable set to an empty string.
R2:M8 applied The list of work left out now names the printing of a hand-typed key in an older entry as a follow-up.
```
