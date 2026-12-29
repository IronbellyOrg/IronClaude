# Revision 1 log

- old package: TASK-WF-part08Batch-20261228-181048
- new package: TASK-WF-part08Batch-20261228-181339
- old plan sha256: 53f9f459168aac1bb92ace355cef712bdd0cce1dfc3415897fd519dcc74e4df2
- review report: .dev/reflect/coordinator-part08Batch-20261228181200/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 2, "medium": 1, "note": 1}
- changed sections: Task 2, Task 3

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 2 body records each case file's sha256 in ./artifacts/t2-hashes.md and again after any later write; the packet check now requires a planted line per planted slot and matching hashes."}
{"id": "F2", "action": "applied", "reason": "Task 3's second criterion now requires the hosted checks to pass on the pull request."}
```
