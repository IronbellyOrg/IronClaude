# Revision 1 log

- old package: TASK-WF-planTheResearchI-20261217-055127
- new package: TASK-WF-planTheResearchI-20261217-062949
- old plan sha256: f8133525b9bda0cb0a65153be8cf0b7f9adf7c91452bd6a7900e654d8e25b8f3
- review report: .dev/reflect/pre-planTheResearchI-20261217055519/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 2, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Task 10's check sentence and first acceptance bullet now run `git apply --check -v` from the repository root on the diff named by its package folder path (resolved by the plan's id at run time), and require the recorded line \"Checking patch .github/PULL_REQUEST_TEMPLATE.md\" with no \"Skipped patch\", without a cd into the package."}
{"id": "M2", "action": "applied", "reason": "Task 10's check now uses `-p0`, and the sentence about building the temp copy now requires template text only (change note removed) with the file mode and trailing newline kept."}
```
