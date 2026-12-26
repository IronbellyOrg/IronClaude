# Revision 1 log

- old package: TASK-WF-issue1674Parts03-20261226-095839
- new package: TASK-WF-issue1674Parts03-20261226-112517
- old plan sha256: 10abf74712977bb79a58cc4cfd0e28cab0fc423dc50ebf5e717c043a58edb0b3
- review report: .dev/reflect/pre-issue1674Parts03-20261226100316/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 13, "note": 2}
- changed sections: Task 6, Task 7

## Fix map

The four blocking findings are repaired on the plan copy; nothing has been re-reviewed or graded. A launch-level guard hook blocked my message to the team lead, so this reply is the only return. I did not try another way to send it.

| Status | Result |
|---|---|
| DONE | Applied the agreed repair texts for the four blocking findings (Q1 to Q4) on plan lines 156, 168, 180, 182, 186, 188 and 190. No Medium repair applied. |
| NEXT | Re-review of the copy. |

**File:** `/tmp/sc-workflow-revise.m_08sy5n/TASK-WF-issue1674Parts03-20261226-112517/TASK-WF-issue1674Parts03-20261226-112517.md`

**Size:** 38,790 bytes before, 40,167 after (net +1,377; 1,532 added, 155 deleted).

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| Q1: the number of the existing issue had no field and no check | 333 | 36 |
| Q2: the second secret-scan hit was not printed | 309 | 89 |
| Q3: a draft held the line number in the notes file, not the code lines | 337 | 30 |
| Q4: a draft title was cut before secrets were masked | 553 | 0 |

The before and after sizes come from a byte count. I counted the split per finding by hand, and it adds up to the measured difference.

Plan lines 179 and 182 are unchanged. Read alone, their short phrases still allow the old title and line-number faults, but the new checks on lines 186 and 188 would fail such a build.

## Fix map

```fixmap-v1
{"id": "Q1", "action": "applied", "reason": "The line 156 hunk gives a recorded group the key `issue_number`, and two line 168 hunks check its value (7 for one recorded source, and 7 as the first `put off` source among three)."}
{"id": "Q2", "action": "applied", "reason": "The line 182 hunk prints the second scan line with the draft id, and two line 190 hunks use two hit kinds (assignment, bearer) and require two printed lines."}
{"id": "Q3", "action": "applied", "reason": "The line 180 hunk takes `line` from the finding's cited `lines` field, and the line 186 addition checks it with a finding whose notes line number differs."}
{"id": "Q4", "action": "applied", "reason": "The line 180 hunk masks the whole text the title comes from before cutting it to 80 characters, and the line 188 addition checks a `ghp_` token starting at character 60 in both title sources."}
```
