# Revision 1 log

- old package: TASK-WF-plan04CrashRecov-20261225-204206
- new package: TASK-WF-plan04CrashRecov-20261225-213011
- old plan sha256: 0540d676213dc400aa31d731f9b4ee714cf7364b792cd5551a28a1bd09d29adf
- review report: .dev/reflect/pre-TASK-WF-plan04CrashRecov-20261225-204206-20261225205200/review-1-findings.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 4, "note": 1}

## Fix map

## Fix map

Pass: blocking (fix cycle 1). Candidate size 25,691 bytes before, 28,098 bytes after. Bytes added / deleted: F1 601 / 0; F2 1,276 / 443; F3 989 / 16.

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "In Task 1, the closed-log-folder test (line 45) and the home-with-space test (line 51) now also create the log folder under today's name, and the failing-run sentence (line 63) says the run is not made as root."}
{"id": "F2", "action": "applied", "reason": "The Task 6 skip-rule and fallback bullet (line 187) now lists and routes by every place any stderr message names, with a new closed `.superclaude` scan test (line 46), a routing-sentence text test (line 175) and matching acceptance lines (68, 129, 197)."}
{"id": "F3", "action": "applied", "reason": "The Task 2 repository-detection bullet (line 81) now keeps git's message and prints a git line for anything but the plain-folder message, with a new subfolder test (line 48) and matching acceptance lines (68, 84)."}
```
