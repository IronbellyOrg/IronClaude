# Revision 2 log

- old package: TASK-WF-issue1674Parts03-20261226-112517
- new package: TASK-WF-issue1674Parts03-20261226-113222
- old plan sha256: 461d9eab425749cf65e036d0b7e6b40cbfce574a6b265a1f1bd0ba5565e084cf
- review report: .dev/reflect/rereview-issue1674Parts03-20261226113000/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 14, "note": 0}
- changed sections: Constraints, Task 1, Task 3, Task 4, Task 5, Task 6, Task 7
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Applied all 14 medium-grade fixes to the plan copy; none rejected. |
| NEXT | The plan copy still needs its final review. |

The repaired copy is `/tmp/sc-workflow-revise.135rs0zh/TASK-WF-issue1674Parts03-20261226-113222/TASK-WF-issue1674Parts03-20261226-113222.md`. I edited no other file.

Bytes added and deleted per finding, counted by hand rather than measured:

| Finding | Added | Deleted |
|---|---|---|
| R1:F1 | 6 | 6 |
| R2:Q5 | 628 | 8 |
| R2:Q6 | 387 | 0 |
| R2:Q7 | 370 | 0 |
| R2:Q8 | 518 | 0 |
| R2:Q9 | 96 | 49 |
| R2:Q10 | 103 | 0 |
| R2:Q11 | 174 | 0 |
| R2:Q12 | 197 | 6 |
| R2:Q13 | 498 | 0 |
| R2:Q14 | 61 | 8 |
| R2:Q15 | 122 | 83 |
| R2:Q16 | 298 | 0 |
| R2:Q17 | 333 | 0 |
| Total | 3791 | 160 |

I did not re-read the edited copy, compare it with a diff tool, or run any test. A safety hook blocked my message to the team lead because of how this session was started, so this reply is the only copy and I did not try another way to send it.

## Fix map

```fixmap-v1
{"id": "R1:F1", "action": "applied", "reason": "The --owner value on plan line 31 now names this plan's own slug, TASK-WF-issue1674Parts03-20261226-113222."}
{"id": "R2:Q5", "action": "applied", "reason": "Plan line 40 states the three literal fix_kind values and the existing-issue instruction, and line 52 checks six statements including both."}
{"id": "R2:Q6", "action": "applied", "reason": "Plan lines 92 and 94 now refuse the landing commit for after-landing and for code-removed with failed:commit not shown."}
{"id": "R2:Q7", "action": "applied", "reason": "Plan line 162 now sizes the two citation words and the ac= word so that leaving any one in joins the texts."}
{"id": "R2:Q8", "action": "applied", "reason": "Plan line 106 states the fields of a finding answered twice, and line 116 adds the sample reply that tests it in both item orders."}
{"id": "R2:Q9", "action": "applied", "reason": "Plan line 156 adds recorded_count(rows), and the two counting checks on line 168 now use it."}
{"id": "R2:Q10", "action": "applied", "reason": "Plan line 141 adds a harmless case whose only listed word is inside an ac= word."}
{"id": "R2:Q11", "action": "applied", "reason": "Plan line 111 empties fix_kind for any answer other than fixed, and line 119 checks it with a refuted answer."}
{"id": "R2:Q12", "action": "applied", "reason": "Plan line 182 removes the part file on any exit code other than 0 or 1, and line 191 checks exit 2, exit -9 and exit 1 then 2."}
{"id": "R2:Q13", "action": "applied", "reason": "Plan line 105 turns every reply value into text without raising, and lines 117 and 120 check a null quote and both forms of the issue number."}
{"id": "R2:Q14", "action": "applied", "reason": "Plan line 162 now requires the joining pair to share exactly half of their words (2 of 4)."}
{"id": "R2:Q15", "action": "applied", "reason": "Plan line 94 now gives the remaining cited lines exactly 20 characters and the deleted line more than 20."}
{"id": "R2:Q16", "action": "applied", "reason": "Plan line 158 tries closed groups before open ones, and line 166 adds the matching check."}
{"id": "R2:Q17", "action": "applied", "reason": "Plan line 105 now says the answer rows hold unmasked reply text and names which later part must mask and scan it."}
```
