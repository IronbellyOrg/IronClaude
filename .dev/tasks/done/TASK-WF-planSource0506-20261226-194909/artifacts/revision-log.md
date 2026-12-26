# Revision 3 log

- old package: TASK-WF-planSource0506-20261226-194617
- new package: TASK-WF-planSource0506-20261226-194909
- old plan sha256: 8c151e868daaf62f411f54497b4005f69a0a1ef2d67e0542eded7b75a4296dc6
- review report: .dev/reflect/rereview-planSource0506-20261226194900/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 15, "note": 0}
- changed sections: Constraints, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 8
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired all 15 listed Medium findings in the plan copy; none rejected. |
| NEXT | The repaired copy still needs its own review. I have not graded it. |

The edited file is `/tmp/sc-workflow-revise.8ehprcsu/TASK-WF-planSource0506-20261226-194909/TASK-WF-planSource0506-20261226-194909.md`. No other file was changed.

**Choices made**
- **Minimum quote length in the settings file (R3:Q16, optional):** applied, because the work order says `pass-rule.json` holds "every number".
- **Off-form `serious` words (R3:Q7):** the new definition of a serious mark already covers them, so I added only the `secret_text` storage rule, not the report's longer sentence.
- **Quote shown to the checking reader (R3:Q8):** I took the small fix (state the limit), not the fuller one that would add code.

**Bytes per finding (my own character count, approximate)**

| Finding | Added | Deleted |
|---|---|---|
| R2:F2 | 82 | 38 |
| R3:Q7 | 683 | 34 |
| R3:Q8 | 329 | 69 |
| R3:Q9 | 132 | 0 |
| R3:Q10 | 236 | 0 |
| R3:Q11 | 57 | 0 |
| R3:Q12 | 88 | 4 |
| R3:Q13 | 258 | 0 |
| R3:Q14 | 66 | 0 |
| R3:Q15 | 75 | 0 |
| R3:Q16 | 206 | 0 |
| R3:Q17 | 143 | 0 |
| R3:Q18 | 210 | 0 |
| R3:Q19 | 70 | 0 |
| R3:Q20 | 111 | 0 |

I ran no commands or tests, so whether the line-count limits for the code still hold is unchecked.

```fixmap-v1
{"id": "R2:F2", "action": "applied", "reason": "The evidence command now passes `--owner <slug>`, defined as the value of this plan's `slug` line."}
{"id": "R3:Q7", "action": "applied", "reason": "The serious-mark definition is now any value that is not empty and not `none`, an off-form `secret_text` is stored as `yes`, two checks were added, and the known limits state the risk of a wrong FAIL."}
{"id": "R3:Q8", "action": "applied", "reason": "The false reason in Reading F was replaced, the limit was added to the result's block of limits, and a check with a kept trigger and quote was added."}
{"id": "R3:Q9", "action": "applied", "reason": "An incomplete stage 2 now states which pass lines it carries, and a check names that case."}
{"id": "R3:Q10", "action": "applied", "reason": "The packet checks now require the prompt, the code line and the issue line."}
{"id": "R3:Q11", "action": "applied", "reason": "The leak checks now include a folder beside the export whose name starts with the export's name."}
{"id": "R3:Q12", "action": "applied", "reason": "The reader prompt sentence about searching now also gives the rule on search patterns."}
{"id": "R3:Q13", "action": "applied", "reason": "A check was added for `result.json`, the control warning line, the two-by-two table and the limits block."}
{"id": "R3:Q14", "action": "applied", "reason": "The `minutes` field in the reader prompt now says it is a guess of the minutes a person needs to decide."}
{"id": "R3:Q15", "action": "applied", "reason": "The known limits now say that no text gives a reader the meaning of `worth_filing`."}
{"id": "R3:Q16", "action": "applied", "reason": "`quote_min_chars` (20) was added to the settings file keys, with a check that ties it to the existing quote rule."}
{"id": "R3:Q17", "action": "applied", "reason": "The safety rule now hands the decision on a row file that cannot pass the scan to the plan of part 07."}
{"id": "R3:Q18", "action": "applied", "reason": "Both row builders now require a reply entry to be an object, the item number is compared as text, and a check was added."}
{"id": "R3:Q19", "action": "applied", "reason": "An empty `call_id` now raises `ValueError`, and the check names it."}
{"id": "R3:Q20", "action": "applied", "reason": "The middle value per package is now defined as the median, taking the lower of two middle values."}
```

END-OF-REPLY-REVISER
