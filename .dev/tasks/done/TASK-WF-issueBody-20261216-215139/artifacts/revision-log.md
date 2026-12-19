# Revision 2 log

- old package: TASK-WF-issueBody-20261216-214655
- new package: TASK-WF-issueBody-20261216-215139
- old plan sha256: ea2229347bfe71d4a0a88fa17188b53700d23c3f9aa19bb89b662b45c3fef46f
- review report: .dev/reflect/pre-issueBody-20261216203643/rereview-1/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 1}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:rereview-2:F1", "action": "applied", "reason": "The gate bullet is deleted from the Task 5 hunk and appended unchanged to the end of the Task 8 acceptance criteria."}
{"id": "R2:reviewer-1:F1", "action": "applied", "reason": "Task 3 hunk now keeps \"$FINAL_JQ\" as the only jq program argument and puts the three rebinding lines in the FINAL_JQ heredoc, so the pin at test line 3041 still counts 1."}
{"id": "R2:reviewer-1:F3", "action": "applied", "reason": "Task 4 hunk names the rebinding of $rows[0] and $humans[0] at the start of PROPOSE_JQ and states that cmd_propose has no make_work, so the files come from process substitution."}
{"id": "R2:reviewer-2:F2", "action": "applied", "reason": "Task 8 hunk leaves REPO_NAMED unchanged, adds an anchored re.match allowance for the item-add line and a damage case where another gh line carrying only the URL is still rejected."}
```
