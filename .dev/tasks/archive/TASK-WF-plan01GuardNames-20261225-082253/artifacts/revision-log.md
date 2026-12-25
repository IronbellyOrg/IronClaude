# Revision 1 log

- old package: TASK-WF-plan01GuardNames-20261225-071659
- new package: TASK-WF-plan01GuardNames-20261225-082253
- old plan sha256: 646ada7ed0745fa243d9bd3ff02fe48d0456a2985f3c23038449c3ada7406a6a
- review report: .dev/reflect/pre-plan01GuardNames-20261225072146/REPORT.md
- finding_counts: {"blocking": 5, "label_high": 0, "medium": 2, "note": 4}

## Fix map

# Reviser output: blocking pass, fix cycle 2

Copied word for word from the reviser's reply (read from its saved transcript, because the launch guard refused the reviser's message).

**Size:** 19431 bytes before, 22082 after (2919 added, 268 deleted).

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| M1 | 194 | 38 |
| M2 | 964 | 34 |
| M3 | 450 | 2 |
| M4 | 121 | 194 |
| M5 | 1190 | 0 |

Nothing was run, and two choices of mine need a re-review. A branch update goes after the commit and before closing step 5 of the launch text. The new test expects the newly allowed command to pass, which is right only if the owner says yes.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "In Task 1, shared pieces, the sentence telling all three other test files to import both names now names only the two files that run lists a second time, each importing only what it uses."}
{"id": "M2", "action": "applied", "reason": "In Constraints, the order to merge is deleted from the full-run bullet, and three bullets after it give the two update routes with stop-and-ask, the checks after an update, and the repeated sync and full run."}
{"id": "M3", "action": "applied", "reason": "The Task 2 and Task 5 acceptance checks now run the baseline test file with -k \"not plugin\", the note above the Task 2 criteria keeps the saved baseline unchanged, and Task 6 gained a closing check and a criterion for the whole file."}
{"id": "M4", "action": "applied", "reason": "In Task 6, the sync closing check and the lint and sync criterion no longer accept a written reason and instead leave the task open."}
{"id": "M5", "action": "applied", "reason": "A new Constraints bullet names the newly allowed command class and holds Task 2 until the owner's yes is on record, Task 1 gained its pinning test and two acceptance edits naming it, and the pull request handoff bullet lists it among changed verdicts."}
```
