# Revision 2 log

- old package: TASK-WF-issue1667Judge-20261227-041215
- new package: TASK-WF-issue1667Judge-20261227-043637
- old plan sha256: d6c901ef80c48e58563ead805343b8a5c0b893c5b95f966171083cec7a1a2bab
- review report: .dev/reflect/rereview-issue1667Judge-20261227041500/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 7, "note": 3}
- changed sections: Constraints, Task 3, Task 4
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:N1", "action": "applied", "reason": "An earlier write in a failed command now counts only when no && or || comes before it."}
{"id": "R1:N2", "action": "applied", "reason": "The stated limit now says some valid shell cannot be read and is not counted as a write, with the reviewer's example."}
{"id": "R1:N3", "action": "applied", "reason": "A --target-directory= value is now read the same way as the cp -t target folder."}
{"id": "R2:M8", "action": "applied", "reason": "The plan now states as a limit that a run with a missing main session file can still pass with a question unseen."}
{"id": "R2:M9", "action": "applied", "reason": "Refused edit paths are stored relative to the job folder, checked in the existing refused-edit criterion, and quoted session text in questions is stated as exempt."}
```

## Revision 3 (size cap only)

- old package: TASK-WF-issue1667Judge-20261227-043637
- new package: TASK-WF-issue1667Judge-20261227-045454
- 5 ledger lines for Tasks 1 to 3 were carried over unchanged from the old ledger; Tasks 1 to 6 have the same text except the Task 6 size criterion, which had not been judged.

## Revision 4 (scan wording and size cap)

- old package: TASK-WF-issue1667Judge-20261227-045454
- new package: TASK-WF-issue1667Judge-20261227-052647
- 11 ledger lines carried over unchanged; Tasks 1 to 3 have the same text, Task 4 was open.
- Changed-lines review: PASS; its one medium (four spellings the code reads were not listed) was added to the list before any task resumed.

## Revision 5 (size only)

- old package: TASK-WF-issue1667Judge-20261227-052647
- new package: TASK-WF-issue1667Judge-20261227-055536
- 14 ledger lines carried over unchanged; Tasks 1 to 5 have the same text, Task 6 has not started.

## Revision 6 (runtime guard in place of the source scan)

- old package: TASK-WF-issue1667Judge-20261227-055536
- new package: TASK-WF-issue1667Judge-20261227-061022
- 17 ledger lines carried over unchanged; Tasks 1 to 6 have the same text, Task 7 was open.

## Revision 7 (seventh signal adds its name to REASONS)

- old package: TASK-WF-issue1667Judge-20261227-061022
- new package: TASK-WF-issue1667Judge-20261227-061128
- 17 ledger lines carried over unchanged; Task 3 code and test are updated in Task 7.
