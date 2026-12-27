# Revision 1 log

- old package: TASK-WF-part02Request-20261227-004357
- new package: TASK-WF-part02Request-20261227-012752
- old plan sha256: 09df0f1554aa19bf309523d21430a4202f55cb68860e77fc7ed1447309a856d2
- review report: .dev/reflect/pre-part02Request-20261227005100/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 3, "note": 4}
- changed sections: Constraints, Task 3, Task 4

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired all four blocking faults (M1 to M4) in the revised plan copy. |
| NEXT | The changed plan needs its re-review. I have not graded it. |

File: `/tmp/sc-workflow-revise.of1s6bsf/TASK-WF-part02Request-20261227-012752/TASK-WF-part02Request-20261227-012752.md`

**Size:** 51,009 bytes before and 54,834 after, a net gain of 3,825. Net change per finding was measured with a byte-counting search. Deleted bytes were counted by hand, and added bytes are net change plus deleted.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| M1: values written inside backticks are read wrongly | 1,189 | 41 |
| M2: finding ids wrapped onto the line under an unmet mark are refused | 1,471 | 171 |
| M3: a finding in a tight table row or behind `[chk=` is silently dropped | 643 | 0 |
| M4: a forbidden path with a space inside a quoted anchor is missed | 807 | 73 |

- New citations read "(second review M1)" and so on, because the plan already uses bare M1 to M11 for the first review's findings.
- Medium findings and notes were left alone.
- My message to `team-lead` was blocked by the launch-level guard hook, which stops this session from messaging other agents. I did not try another route, so this reply is the only report.

**One gap I saw and did not fix, because it is outside the M1 correction:** a whole `anchor="..."` pair wrapped in backticks is still cut if its quote holds a colon and a space and it is the last value on the line. I got this from reading the rule text; no code exists to run.

I did not run any code or tests. The main risk is that the new reading rules are untested wording until the re-review and the implementation.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Changed the Constraints bullet on finding lines (backticks after = stay in the value, code marks around key and equals sign, backtick-plus-quote values) and on places (backticks cut from the file part), with the Task 3 code-mark and answer-form tests and the Task 4 forbidden-path test."}
{"id": "M2", "action": "applied", "reason": "Changed the Constraints bullet for plan decision 13 (continuation lines under an unmet mark) and the finding-ids sentence of the criterion-marks bullet, rewrote the end of the Task 3 test that said the wrapped id is not added, and added one table test for wrapped ids."}
{"id": "M3", "action": "applied", "reason": "Added the second chk test to the plan decision 13 bullet, three tight rows to the Task 3 error-code test and the accepted closing remark to the ignored-lines test."}
{"id": "M4", "action": "applied", "reason": "Changed the Constraints bullet on the outcome (anchors with white space that read as file and line), rewrote the white-space expectation in the Task 4 forbidden-path test and added three limits to the known-limits bullet."}
```
