# Revision 1 log

- old package: TASK-WF-issue1667Judge-20261227-023009
- new package: TASK-WF-issue1667Judge-20261227-041215
- old plan sha256: b1119fb8d3dcc7dc00c992eb770c8e63d5588720935c0abc1c240282e157092c
- review report: .dev/reflect/pre-issue1667Judge-20261227023647/REPORT.md
- finding_counts: {"blocking": 7, "label_high": 1, "medium": 2, "note": 1}
- changed sections: Constraints, Task 3, Task 4, Task 5, Task 6

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Line 105 (Task 4 shell-call bullet) now has the quote-aware reading rule and no longer counts an unreadable command as a write, and new acceptance line 118 holds the near misses."}
{"id": "M2", "action": "applied", "reason": "Line 137 (Task 5 invalid_grader_replies bullet) also counts audit-raw records with valid false and non-blank text, and new acceptance line 152 tests the garbled and the blank reply."}
{"id": "M3", "action": "applied", "reason": "Line 103 (Task 4 protected path definition) now matches the folder boundary after resolving the path text, and new acceptance line 113 holds the look-alike near misses."}
{"id": "M4", "action": "applied", "reason": "Line 105 adds the missing write forms, the prefix stripping, the failed compound call rule and the unseen forms in the stated limit, and new acceptance line 119 tests them."}
{"id": "M5", "action": "applied", "reason": "The null sentence on line 137 now covers any started review step without a report and the case of no started review step, and acceptance line 153 adds both cases."}
{"id": "M6", "action": "applied", "reason": "New Constraints line 30 and the Task 6 hidden-check bullet on line 165 make every non-zero exit check-error, including after an empty object, and acceptance line 182 tests the three crash cases."}
{"id": "M7", "action": "applied", "reason": "Constraints line 25 redefines a started step, acceptance line 93 follows it, and new acceptance line 180 covers the failed wait and the failed start beside the existing limit-before-start line 179."}
```
