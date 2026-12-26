# Revision 2 log

- old package: TASK-WF-plan01NoFalsePas-20261225-212911
- new package: TASK-WF-plan01NoFalsePas-20261225-213209
- old plan sha256: 7478cde3eaecba11766fc756de3c2bca50a824e1d0425e3f15108c7320965141
- review report: .dev/reflect/rereview2-plan01NoFalsePas-20261225/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 1}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R2:M1", "action": "applied", "reason": "Task 5 now lists the guide's lines 5, 149, 161 and 177, which I checked against the current file."}
{"id": "R2:M2", "action": "applied", "reason": "The guard test and both other new tests now require exactly three rows, and the guard requires three passes."}
{"id": "R2:M3", "action": "applied", "reason": "The scheduling rules from the source are now the last Constraints line."}
{"id": "R2:M4", "action": "applied", "reason": "A starting run of the three checks is saved before the first edit, and the final check excepts only failures it already shows outside the allowed files."}
{"id": "R2:M5", "action": "applied", "reason": "Task 3 now names the two further docstrings, and its change-limit check allows them."}
{"id": "R2:M6", "action": "applied", "reason": "Task 5 now runs command 4 with the temporary home folder, saves the output and exit code, and writes the guide's observed result from that run."}
```
