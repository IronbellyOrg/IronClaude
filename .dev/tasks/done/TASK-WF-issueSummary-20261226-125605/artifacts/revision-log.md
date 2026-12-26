# Revision 2 log

- old package: TASK-WF-issueSummary-20261226-124407
- new package: TASK-WF-issueSummary-20261226-125605
- old plan sha256: 3d89e605d5ec24161ceb946a49df57534fd59fea14f1d929f5d279fe06096fd2
- review report: .dev/reflect/re-TASK-WF-issueSummary-20261226-124407/review-2.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 1}
- changed sections: Task 1, Task 2
- route: medium

## Fix map

The Medium repair pass is done: 5 findings are applied to the plan copy and 1 is declined. I could not send this to the team lead as a message, because the launch-level guard (a hook that stops this session from messaging other agents) blocked it, so it is only here.

| Status | Result |
|---|---|
| DONE | Edited `/tmp/sc-workflow-revise.1xs0sbn0/TASK-WF-issueSummary-20261226-125605/TASK-WF-issueSummary-20261226-125605.md`; no other file changed. |
| NEXT | Team lead: raise the shell-quoting point (R2:F6) with the plan approval request. The coordinator will put a person's free text on a shell command line, where wrong quoting could alter or run it (unverified). |

| Finding | What it was | Bytes added | Bytes deleted |
|---|---|---|---|
| R1:F8 | A source made only of invisible characters was accepted | 40 | 0 |
| R1:F9 | The test-evidence command named the replaced plan | 14 | 6 |
| R2:F4 | Two length limits were enforced but stated nowhere | 0 | 126 |
| R2:F5 | Two code comments would become false | 338 | 0 |
| R2:F6 | Shell quoting of a person's free text | 0 | 0 |
| R2:F7 | The refusal line could not hold the phrase its test requires | 44 | 15 |

The byte counts are hand-counted. I ran no commands or tests and did not grade the result.

```fixmap-v1
{"id": "R1:F8", "action": "applied", "reason": "The no-visible-character refusal and its test case now cover the source as well as the words."}
{"id": "R1:F9", "action": "applied", "reason": "The evidence capture command now passes this plan's own id as owner."}
{"id": "R2:F4", "action": "applied", "reason": "Both length caps and their test cases were deleted, since the issue summary asks for no cap."}
{"id": "R2:F5", "action": "applied", "reason": "Task 1 and Task 2 now update the two module docstring statements that free-text values make false."}
{"id": "R2:F6", "action": "rejected", "reason": "declined R2:F6: the finding's own remediation asks for no plan change, only that it be recorded as a follow-up candidate for the approval request."}
{"id": "R2:F7", "action": "applied", "reason": "The refusal line now holds the shared phrase unbroken and names the date format after it."}
```
