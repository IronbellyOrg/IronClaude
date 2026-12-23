# Revision 3 log

- old package: TASK-WF-remediationSourc-20261222-214956
- new package: TASK-WF-remediationSourc-20261222-215446
- old plan sha256: 811cc4f168d8babb8d491180c80fa462d930935ffd300d268d7036d94d9aaafd
- review report: .dev/reflect/pre-remediationSourc-20261222203841/medium-findings-review-2.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 16, "note": 3}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:F2", "action": "applied", "reason": "Task 6's sweep check now diffs against origin/integration...HEAD plus the uncommitted tree, and Task 4's classifier bullet states the base sweep-detector value for task-notification records literally."}
{"id": "R1:F4", "action": "applied", "reason": "Task 2 resolves code-less relayed asks as competitors and records which specification sentence wins, Task 3 adds the several_fit guard case, and Task 4 adds the competitors-filtered-by-code test variant to its list and to t4-mutants.md."}
{"id": "R1:F5", "action": "applied", "reason": "Task 2's prose and acceptance now skip records whose sessionId differs from the owner record's as relay source, verbatim-shown record and boundary."}
{"id": "R1:F6", "action": "applied", "reason": "Tasks 1 and 2 append their base-code runs to failing-first.log and t4-mutants.md is the single log for every test variant named in Tasks 1 to 3."}
{"id": "R1:F7", "action": "applied", "reason": "Task 3 names the transcript's home-folder path, drops the fixed 88 MB size, and requires an existence and owner-record check with its location recorded in t3-replay.log and t4-classifier.log."}
{"id": "R1:F9", "action": "applied", "reason": "The owner-record refusal is pinned as exit 2 not_owner_record with detail summary_record or sidechain_record in Task 3's prose, acceptance and docstring list, and in Task 6's new exit-2 row."}
{"id": "R1:F15", "action": "applied", "reason": "The Goal now says a question reply is flagged context_request without candidates, and a Constraints bullet records that the specification wins over REQ-1628002 on this point."}
```
