# Revision 1 log

- old package: TASK-WF-issueSummary-20261224-051115
- new package: TASK-WF-issueSummary-20261224-052553
- old plan sha256: fda9f3f6467f31eae086dd21093bf39d4f9b44a367159a86444e8d022cdf92e9
- review report: .dev/reflect/pre-issueSummary1736-20261224051448/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 1, "medium": 2, "note": 2}

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Task 1: changed the lead-in 'Two tests' to 'Three tests', added the bullet for tests/identity/test_github_files_and_floors.py, and added that file to the pytest acceptance criterion."}
{"id": "M2", "action": "applied", "reason": "Task 3, 'Apply after the merge' bullet: the 'Before applying' sentence now requires one observed Evidence guard success from app 15368 and records merge-back and fork reporting as not yet observed."}
{"id": "M3", "action": "applied", "reason": "Task 3, 'Set up the staging branch' bullet: ruleset-rules now fails while the three branches' rules differ, and required-checks fails whenever any of them requires a status check."}
```
