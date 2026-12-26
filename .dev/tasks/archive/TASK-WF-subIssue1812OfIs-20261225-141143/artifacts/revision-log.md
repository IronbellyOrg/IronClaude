# Revision 1 log

- old package: TASK-WF-subIssue1812OfIs-20261225-133044
- new package: TASK-WF-subIssue1812OfIs-20261225-141143
- old plan sha256: 92c2b3ff4e51878e4f041371fe42402a0fa1090a04b4bf618e34a1da5aaf1555
- review report: .dev/reflect/pre-TASK-WF-subIssue1812OfIs-20261225133424/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 4, "note": 4}

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired the three blocking findings (F1, F2, F3) in the candidate plan for sub-issue 1812 (`swarm run` keeping a job file's settings after a resume). |
| NEXT | Re-review of the changed lines. No PASS is claimed. |

The only file edited is `/tmp/sc-workflow-revise.tpca2bo5/TASK-WF-subIssue1812OfIs-20261225-141143/TASK-WF-subIssue1812OfIs-20261225-141143.md`.

Byte size: 39,146 before, 41,059 after (1,913 more). The net change per finding was measured. The added and deleted figures were counted by hand from the replaced phrases.

| Finding | Added | Deleted | Net |
|---|---|---|---|
| F1: pass criteria that cannot be met | 342 | 102 | +240 |
| F2: wrong expected failure, and a test that could send a request | 199 | 4 | +195 |
| F3: a key typed into a variable-name field gets saved and printed | 1,564 | 86 | +1,478 |

I tried to send this to `team-lead` as a message, but a launch-level guard hook blocked it because this session may not message other agents. I did not retry, so this reply is the only copy.

I left the Medium and Note findings alone, and ran no tests. Tasks 2 and 4 still say "every test passing", because a search found no skips in their test files. One risk from the F3 repair: a variable name with a hyphen or dot will now be refused, although such a job runs today because the field is ignored.

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Added the sentence about running tests with T2ProxyKey unset to the Constraints bullet on test runs, and reworded the pass-log criteria of Tasks 3, 5, 6 and 7 to no failure and only the skips the test files declare."}
{"id": "F2", "action": "applied", "reason": "In Task 6 the third resume test now patches the send step with a recording stand-in, and the fail-log criterion gives that test its own reason (today nothing refuses the resume)."}
{"id": "F3", "action": "applied", "reason": "Added to Task 5 a refusal in run_preflight (which also covers the background parent) with its tests and updated fail-log, pass-command and no-secret criteria, and corrected the Constraints sentence on unnamed code changes and the change and limit bullets of Task 8."}
```
