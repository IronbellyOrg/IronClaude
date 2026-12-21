# Revision 2 log

- old package: TASK-WF-remediationSourc-20261221-002610
- new package: TASK-WF-remediationSourc-20261221-003117
- old plan sha256: da005dba0b2dcaa7b69ed0f0a47eab4a4bcb877a474698d1a61eb0c6294261cf
- review report: .dev/reflect/pre-remediationSourc-20261220234450/re-review-2/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 7, "note": 0}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:R1", "action": "applied", "reason": "Task 4 acceptance now runs tests/pr_submit/test_pr_open_check.py, the file Task 4 creates."}
{"id": "R2:M2", "action": "applied", "reason": "Added one Task 7 acceptance bullet requiring make lint to exit 0."}
{"id": "R2:M3", "action": "applied", "reason": "REQ-1153001 is cited in the Goal and in Tasks 3 and 4, and REQ-1153002 in the Goal and in Tasks 6 and 7."}
{"id": "R2:M4", "action": "applied", "reason": "Tasks 3 and 4 now write git ls-remote, and Task 4 requires the step 10(d) fence to be exactly two plain command lines with no comment or push mention."}
{"id": "R2:M5", "action": "applied", "reason": "Tasks 3 and 4 key every new write-verb line, and Task 5 acceptance now runs tests/skills/test_worker_contract.py."}
{"id": "R2:M6", "action": "applied", "reason": "Task 4 states that a re-drive of kind merge, sync or ci runs the open check before its push, and Task 7's consumer test and acceptance cover it."}
{"id": "R2:M7", "action": "applied", "reason": "Task 1 now says the Python value None (not the string None) is rejected, and Task 4's line-156 rewrite names the open check as the fourth delta."}
```
