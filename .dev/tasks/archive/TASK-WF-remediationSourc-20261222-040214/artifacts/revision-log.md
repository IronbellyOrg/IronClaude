# Revision 3 log

- old package: TASK-WF-remediationSourc-20261222-035403
- new package: TASK-WF-remediationSourc-20261222-040214
- old plan sha256: 274fd6294d3e3eccb971ca241c84d4a17e1b44746a261346bcdb989b7f50fab1
- review report: .dev/reflect/pre-remediationSourc-20261222030046/medium-pass/medium-findings.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 0}
- route: medium

## Fix map

## Fix map

Transcribed by the coordinator from the workflow-reviser reply (the reviser wrote ids without the `R1:` prefix of the brief; the ids and reasons are unchanged, one line per id of the brief).

```fixmap-v1
{"id": "R1:D-003", "action": "applied", "reason": "Tasks 1, 2 and 3 each gained a ruff format and ruff check bullet with exit 0, and the Task 6 sentence now stops the run for an operator ruling."}
{"id": "R1:D-004", "action": "applied", "reason": "Task 5's three-line wording and its acceptance line now follow the report's default remediation, including the never-created-reads-as-empty rule."}
{"id": "R1:D-005", "action": "applied", "reason": "The Constraints line names the exact file list, Task 1 records the starting commit, and Task 6 logs a git diff --name-only check with its own acceptance bullet."}
```
