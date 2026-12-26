# Revision 1 log

- old package: TASK-WF-plan1873BRequest-20261226-000459
- new package: TASK-WF-plan1873BRequest-20261226-003540
- old plan sha256: 1484dffced93a90d7be24d0a62ce5c51c250c4197c9cc7e103d0f8f5f7b8f422
- review report: .dev/reflect/pre-plan1873BRequest-20261226001800/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 1, "note": 0}

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired the four blocking findings (M1 to M4) on the candidate copy of the plan. The copy is ready for re-review; I give it no PASS. |
| NEXT | Re-review the copy. The coordinator approves or refuses two departures from the request: items 6 and 9 of `source.md`. |

The repaired plan is `/tmp/sc-workflow-revise.g73jfh31/TASK-WF-plan1873BRequest-20261226-003540/TASK-WF-plan1873BRequest-20261226-003540.md`.

I tried to send this to `team-lead`, but the session's launch-level guard (a hook) blocked the message. I did not retry, so this reply is the only copy.

**Size:** 47,395 bytes before and 49,262 after, a net gain of 1,867. I counted the file sizes by matching every byte, and counted the deleted bytes by hand from the replaced text.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| M1 | 866 | 276 |
| M2 | 616 | 7 |
| M3 | 418 | 0 |
| M4 | 314 | 64 |

**Where each addition is:**
- **M1 (a ruling whose reader and maker are the same name is no longer refused):**
  - A new "Departure from ./source.md item 6" bullet in Constraints.
  - A new test bullet in Task 3 showing that equal names pass.
  - A new carried-work bullet for parts 06 to 09.
  - The refusal code `ruling-own-case` is removed everywhere.
- **M2 (a third scored case from one task package is now refused):**
  - The new code `package-over-limit`, in the code list, the second-case decision and the Task 4 rule.
  - One new test table row, and a pilot-record addition to the passing test.
- **M3 (a case list or cases folder that is a shortcut link is not read):**
  - The Task 4 loading function and its tests.
  - Task 5's list of unreadable lists. No new refusal code.
- **M4 (an indented label now ends the list of acceptance criteria):**
  - The criterion rule, one Task 3 test row and one new passing test.

A third record with no note now gets only `package-over-limit`, not also the missing-note code. I left the medium finding (M5) alone and ran no tests, since only the plan changed.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Removed ruling-own-case from the code list, ruling decision, sample builder, Task 3 rule and test row, and added the item 6 departure bullet in Constraints, the equal-values pass test in Task 3 and the carried bullet for parts 06 to 09."}
{"id": "M2", "action": "applied", "reason": "Added package-over-limit to the code list and the second-case-from-one-package decision (scored records only, package compared by JSON text), the Task 4 rule, a third-record table row and the pilot-record addition to the Task 4 pass test."}
{"id": "M3", "action": "applied", "reason": "Changed the Task 4 loading function to raise OSError before reading a linked list or linked cases folder, added the Task 4 test for both with no check_case call, and listed both among the exit 2 cases in the Task 5 output paragraph."}
{"id": "M4", "action": "applied", "reason": "Rewrote the end of the criterion decision so the block ends at any non-blank line whose unindented text is not a bullet, added the indented-label row to the Task 3 no-criterion tests and the indented-bullet pass test in Task 3."}
```
