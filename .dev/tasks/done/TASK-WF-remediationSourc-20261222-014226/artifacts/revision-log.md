# Revision 1 log

- old package: TASK-WF-remediationSourc-20261222-012141
- new package: TASK-WF-remediationSourc-20261222-014226
- old plan sha256: 48b0c35cd966d7e57c8aea186c350acf61cbc3081f58f409b042daba94fede34
- review report: .dev/reflect/pre-remediationSourc-20261222012303/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 4}
- route: medium

## Fix map

```fixmap-v1
R1:M-1 applied: Task 5 acceptance now requires a mypy run on commands.py with no new errors versus the pre-change file.
R1:M-2 applied: Task 5 acceptance now requires `ruff format --check` on the two changed files, matching the CI step.
R1:M-3 applied: Task 1's pytest command now includes tests/cli/eval/test_home_isolation_extend.py, which pins the allowlist-before-mkdir order.
```
