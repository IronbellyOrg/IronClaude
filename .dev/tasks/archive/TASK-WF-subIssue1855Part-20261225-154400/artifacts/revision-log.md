# Revision 1 log

- old package: TASK-WF-subIssue1855Part-20261225-145401
- new package: TASK-WF-subIssue1855Part-20261225-154400
- old plan sha256: d99137152b59016033d6cd642e046496fdd4a4ede892066000968a6219eec7bb
- review report: .dev/reflect/pre-subIssue1855Part-20261225145915/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 3, "note": 11}

## Fix map

# Fix map of the blocking pass (fix cycle 1)

Saved by the coordinator from the reviser's reply. Brief ids: D-M1, D-M2, D-M3 (the blocking findings of `.dev/reflect/pre-subIssue1855Part-20261225145915/REPORT.md`).

Size of the plan: 27,286 bytes before, 28,790 after.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| D-M1 | 121 | 22 |
| D-M2 | 1,111 | 37 |
| D-M3 | 453 | 122 |

Left out by the reviser: the report's own proposal of a sentence on what the result files hold after an early stop (no source line).

## Fix map

```fixmap-v1
{"id": "D-M1", "action": "applied", "reason": "In Task 6 I added the bullet for new part 8.8 (design part 4.6, result.json and result.md, word for word) after the 8.7 bullet, and added 8.8 and 4.6 to the first acceptance check."}
{"id": "D-M2", "action": "applied", "reason": "In the Task 6 part 8.4 bullet, Block 1 now carries the claim moment, its rule and the claimer's name, Block 7 adds section 3's opening paragraph and three rule bullets, and a closing sentence declares these as additions; the 8.4 acceptance check, the Task 7 part 10.1 opening paragraph and its first acceptance check name them too."}
{"id": "D-M3", "action": "applied", "reason": "I reworded the open-field wording in the Task 1 section 9 check and the Task 7 whole-plan check so both hold before and after Task 8, and extended Task 8's overrule bullet to correct and re-check affected made-up examples and to read earlier checks with the owner's answer."}
```
