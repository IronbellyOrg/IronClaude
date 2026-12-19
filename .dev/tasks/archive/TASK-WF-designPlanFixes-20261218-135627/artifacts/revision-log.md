# Revision 1 log

- old package: TASK-WF-designPlanFixes-20261218-125911
- new package: TASK-WF-designPlanFixes-20261218-135627
- old plan sha256: fda8992113ae23b0ed326f683833ded826b4a532d004942b49e5f0d577deba18
- review report: .dev/reflect/pre-designPlanFixes-20261218130337/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 3, "note": 1}

## Fix map

## Fix map

```fixmap-v1
{"id": "MR-1", "action": "applied", "reason": "Task 8 instruction hunk puts the exception sentence on its own new physical line below line 44 (line 44 byte-identical), with no audited write verb and none added by the script header, the promote.md section or the command text; Task 8 acceptance hunk adds the tests/skills/test_worker_contract.py run."}
{"id": "MR-2", "action": "applied", "reason": "Closing sentence of the Task 5 test paragraph rewrites or removes the Task 4 test that pins the interim line and the missing workflow run call, in the same file, before the whole-file acceptance."}
{"id": "MR-3", "action": "applied", "reason": "Task 11 gate bullet now requires the focused test sets, make lint and make verify-sync with no base-comparison exception, and attaches the clean-checkout alternative only to the full-suite run."}
```
