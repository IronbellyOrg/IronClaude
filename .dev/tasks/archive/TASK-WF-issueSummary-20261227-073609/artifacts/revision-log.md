# Revision 1 log

- old package: TASK-WF-issueSummary-20261227-072942
- new package: TASK-WF-issueSummary-20261227-073609
- old plan sha256: 20bb25decffc2d868227bb8dfd4f4e3f401fda6b3c654337d768646b3c023204
- review report: .dev/reflect/pre-issueSummary-20261227073010/REPORT.md
- finding_counts: {"blocking": 8, "label_high": 3, "medium": 3, "note": 1}
- changed sections: Task 3, Task 4, Task 5, After merge

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Task 3 collect, masking paragraph and tests; Task 4 copy-only reading; Task 5 limits."}
{"id": "M2", "action": "applied", "reason": "Task 3 outputs exit rule and test; Task 4 outputs bullet."}
{"id": "M3", "action": "applied", "reason": "Task 3 state paragraph: placeholders or nothing written; detect-then-raise test."}
{"id": "M4", "action": "applied", "reason": "Task 3 masking paragraph: every file shown by the name search is scanned; test."}
{"id": "M5", "action": "applied", "reason": "Task 4 bullet: later text searches go through collect."}
{"id": "M6", "action": "applied", "reason": "The closing post-landing section was removed; live runs added to Task 4 criteria."}
{"id": "M7", "action": "applied", "reason": "Task 3 outputs bullet changes nothing; Task 4 end-to-end test."}
{"id": "M8", "action": "applied", "reason": "Task 3 masking paragraph: changed fingerprint writes nothing; test."}
```
