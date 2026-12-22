# Revision 1 log

- old package: TASK-WF-remediationSourc-20261222-180314
- new package: TASK-WF-remediationSourc-20261222-184734
- old plan sha256: 868d5f9cafe7f8da9a99dc9acb54703896536349779187668349f54aebfd7372
- review report: .dev/reflect/pre-remediationSourc-20261222180455/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 1, "note": 3}
- route: medium

## Fix map

```fixmap-v1
R1:M-1 applied: the baseline step is in Task 2's body, and Task 3 and Task 5 each have a "no new mypy errors versus the baseline" bullet that names the command and `./artifacts/t3-mypy-baseline.log`.
```

Reviser byte report (approximate, from the reviser): R1:M-1 added about 211 + 230 + 215 bytes, deleted 0. Orchestrator check: the three additions are the only differences from the original plan other than the `slug` line (`diff -u` of the two plans).
