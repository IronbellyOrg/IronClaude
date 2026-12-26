# Revision 1 log

- old package: TASK-WF-regenSource-20261225-051525
- new package: TASK-WF-regenSource-20261225-060217
- old plan sha256: 10723abe52f08f8f6e763f1ba34d6d4c0f72494d8f208a584ab7e185dcfefdd8
- review report: .dev/reflect/pre-regenSource-20261225051931/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 4, "note": 4}

## Fix map

## Fix map

Size: 17956 bytes before, 18136 after. M1: 301 bytes added, 121 deleted.

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "In the second paragraph under Task 1, the third-build sentence now sets the pinned clock back to the first build's time and the second and third builds also assert reused true and result_present false after the folder assertions, so the first failing run still fails because the run folder differs."}
```
