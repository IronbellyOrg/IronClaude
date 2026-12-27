# Revision 2 log

- old package: TASK-WF-issueSummary-20261227-030504
- new package: TASK-WF-issueSummary-20261227-030935
- old plan sha256: 1b908def9862757c7814c8d39aab79c75d94829db47357ce068b89ca2063c7e4
- review report: .dev/reflect/pre-issueSummary-20261227023056/rereview/review-2.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 7, "note": 6}
- changed sections: Constraints, Task 1, Task 2, Task 4
- route: medium

## Fix map

## Fix map

pass_kind: medium. Bytes per id (counted by the reviser by hand): R1:R1 +14 -6; R2:M2 +140; R2:M3 +75; R2:M4 +77; R2:M5 +197; R2:M6 +164; R2:M7 +297.

```fixmap-v1
{"id": "R1:R1", "action": "applied", "reason": "The Task 4 bullet that runs the shipped script now passes --owner TASK-WF-issueSummary-20261227-030935, this plan's id."}
{"id": "R2:M2", "action": "applied", "reason": "A new Task 2 bullet after 'Attach and resume' says the step also runs at L0 and that the description is the one stated exception to the byte-for-byte sentence."}
{"id": "R2:M3", "action": "applied", "reason": "Task 2's 'Build' bullet now says the build keeps every checklist line of the template."}
{"id": "R2:M4", "action": "applied", "reason": "Task 2's 'Build' bullet now says the build keeps every level-two heading of the caller's own --body text."}
{"id": "R2:M5", "action": "applied", "reason": "The 'Required headings' line under Constraints now records that checking every heading is a superset of the source's seven and works in other repositories."}
{"id": "R2:M6", "action": "applied", "reason": "The Task 4 paragraph about the submit steps now says to refresh the table rows and issue line after the full run and before submission."}
{"id": "R2:M7", "action": "applied", "reason": "Task 1's test-file paragraph now says to write the test first and capture its failing run to ./artifacts/t1-red.md."}
```
