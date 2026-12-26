# Revision 1 log

- old package: TASK-WF-remediationSourc-20261225-231821
- new package: TASK-WF-remediationSourc-20261225-233905
- old plan sha256: 008519f4fb659b046e1dc9109072ce16aeac75a788ce1312b1e968a49d8d887e
- review report: .dev/tasks/archive/TASK-WF-remediationSourc-20261225-231821/artifacts/reflect-pre/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 0, "note": 1}

## Fix map

# Reviser output (pass_kind: blocking, finding F1)

Both changes are in Task 3. The task text no longer says to copy the source's test code "exactly": it says to lay it out as `ruff format` writes it, because one line is 91 characters and the limit is 88. The acceptance criteria allow that layout difference and require `scripts/ruff.sh format --check tests/skills/test_issue_research_runner.py` to exit 0.

| Measure | Bytes |
|---|---|
| Size before (worked out by the reviser) | 8577 |
| Size after | 8831 |
| Added for F1 | 270 |
| Deleted for F1 | 16 |

The reviser did not write the wrapped code into the plan; the formatter decides the layout. It ran no commands.

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "In Task 3, the description hunk now has the test laid out as ruff format writes it, and the acceptance criteria hunk allows that layout and adds the format check command."}
```
