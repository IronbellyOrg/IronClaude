# Revision 1 log

- old package: TASK-WF-issue1673Part02O-20261225-233753
- new package: TASK-WF-issue1673Part02O-20261226-002540
- old plan sha256: 7c74753d67ee80bed1a63d433869a92587ef08426073a04ddf6ce178d74536d1
- review report: .dev/reflect/pre-issue1673Part02O-20261225234403/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 9, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "D-M1", "action": "applied", "reason": "In Task 6, the description now leaves pull requests created after the cutoff out of the reader case file and states the branch-name limit, and the acceptance bullet about the pull request merged after the cutoff now also tests one created after and one exactly at the cutoff."}
{"id": "D-M3", "action": "applied", "reason": "In Task 7, the Rerun sentences now compare against a separate reader-cases.sha256 list that derive never writes and reruns only remove lines from, and the acceptance bullet about reruns now tests a plain derive then a rerun, two reruns in a row, and a claim with no line."}
```
