# Revision 2 log

- old package: TASK-WF-part04Score-20261227-130337
- new package: TASK-WF-part04Score-20261227-130854
- old plan sha256: a994472c769c3da064a52cb668112407abf54835d2a99fe6bf25d768a30f211c
- review report: .dev/reflect/coordinator-part04Score-20261227130800/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 0, "note": 0}
- changed sections: Constraints, Task 1, Task 3, Task 4, Task 5

## Fix map

I repaired all four blocking findings in the revised plan and have not graded the result: `/tmp/sc-workflow-revise.bcdkdecd/TASK-WF-part04Score-20261227-130854/TASK-WF-part04Score-20261227-130854.md`

| Finding | What changed | Bytes added | Bytes deleted |
|---|---|---|---|
| C1: the output path could overwrite saved records | Exit code and writing rule (P11) and one Task 4 acceptance line | 328 | 0 |
| C2: a pass was possible with token records missing | New rule P14, a sentence and an acceptance line in Task 1, and Task 5 now lists P1 to P14 | 455 | 1 |
| C3: a malformed freeze or marker file could exit as "no verdict" | P11 and one Task 4 acceptance line | 295 | 0 |
| C4: the result did not say loosened inputs only get a warning | Printed pass-rule numbers rule (P12), Task 3 result text and one acceptance line | 411 | 0 |

I counted the bytes by hand because I have no shell, and I ran no tests. Two readings to check:
- **C2:** runs lost to an outside fault do not need the call, because the finding does not name them.
- **C4:** every result with tables says the two checks are warnings only until part 11, even when neither warning fires. A result that fails the integrity check has no tables and is not covered.

```fixmap-v1
{"id": "C1", "action": "applied", "reason": "P11 now exits 2 when the resolved output path is an input file, a marker file or anything in the results folder other than the scored study's result.md, and Task 4 has a matching acceptance line."}
{"id": "C2", "action": "applied", "reason": "New P14 stops the scorer on each of the three missing calls, Task 1 adds it with an acceptance line that covers zero-token fixes to test records, and Task 5 now lists P1 to P14."}
{"id": "C3", "action": "applied", "reason": "P11 now exits 2 for a malformed freeze or marker file and for any other unexpected error, and Task 4 has a matching acceptance line."}
{"id": "C4", "action": "applied", "reason": "P12 adds the case-count warning and the warnings-only-until-part-11 sentence, and Task 3 lists both in the result text with an acceptance line."}
```
