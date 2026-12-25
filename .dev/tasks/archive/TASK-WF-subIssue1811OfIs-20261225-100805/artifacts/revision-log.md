# Revision 1 log

- old package: TASK-WF-subIssue1811OfIs-20261225-092918
- new package: TASK-WF-subIssue1811OfIs-20261225-100805
- old plan sha256: ad82027b06dc180a5a4083e5c22dc4f272ab612ad0c8459f9cd42cc3d3068145
- review report: .dev/reflect/pre-TASK-WF-subIssue1811OfIs-20261225093546/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 2, "note": 2}

## Fix map

The three blocking findings are repaired in the candidate build plan for sub-issue 1811 (background swarm runs keep every option), but it has not been re-reviewed. A launch-level guard hook blocked my message to the team lead, so this reply is the only copy of the result.

| Status | Result |
|---|---|
| DONE | Repaired findings F1, F3 and F4, one edit each. |
| NEXT | A fresh reviewer re-checks the plan. |

Candidate: `/tmp/sc-workflow-revise.7zsr2ksc/TASK-WF-subIssue1811OfIs-20261225-100805/TASK-WF-subIssue1811OfIs-20261225-100805.md`

Size: 17,189 bytes before, 17,329 bytes after (140 more). I had no shell. I found the after size with exact-length pattern searches, and the before size is that minus my hand count of the changes.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| F1 (the test expected a refusal the code cannot give) | 164 | 119 |
| F3 (the test job's id had a dot, which background runs refuse) | 38 | 0 |
| F4 (the test's prompt file lacked the required safety sentence) | 57 | 0 |
| Total | 259 | 119 |

I ran no tests and left the medium findings and notes alone. The review report also lists an unchecked risk that is not one of its findings: the early prompt check added for sub-issue 1810 may reject the default `user.txt` used by the custom-prompt tests in Tasks 2 and 3. I did not check it either.

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "In Task 4's test list, the third bullet now uses an empty workers.models list (rule inv007.env_missing) instead of unset T2 variables and says missing server settings are caught only by the background job."}
{"id": "F3", "action": "applied", "reason": "In Task 2's test paragraph, the custom-prompt job setup now says to give it a job_id without a dot, which Task 3's prompt-folder test inherits by reusing that job."}
{"id": "F4", "action": "applied", "reason": "In Task 2's test paragraph, the start without --auto-inject-guard now uses a system.txt that holds the guard sentence."}
```
