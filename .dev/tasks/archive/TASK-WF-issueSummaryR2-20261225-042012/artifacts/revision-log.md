# Revision 1 log

- old package: TASK-WF-issueSummaryR2-20261225-032704
- new package: TASK-WF-issueSummaryR2-20261225-042012
- old plan sha256: 6a589e3d7a7b48aea216cf99db19125397931d81225f64fd29b4e8e556b6f3dd
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1170/.dev/reflect/pre-issueSummaryR2-20261225033136/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 1, "medium": 9, "note": 6}

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired all 3 blocking findings on the candidate plan. No re-review has run, and I give it no PASS. |
| NEXT | A fresh review of the candidate. |

Candidate: `/tmp/sc-workflow-revise.dle_0x3h/TASK-WF-issueSummaryR2-20261225-042012/TASK-WF-issueSummaryR2-20261225-042012.md`

**Size:** 21969 bytes before, 24232 after (2263 more).

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| M1: the check relied on a plan fingerprint that the review model often leaves empty | 1051 | 161 |
| M2: the new command was missing from the release test catalogue, so the full test run would fail | 607 | 0 |
| M3: a review that asks for a person could still start the build | 766 | 0 |

**Choices the findings left open**
- The coordinator keeps the plan fingerprint in its own session, never in a file. If the plan changed, it goes to the owner at once, with no rerun.
- A missing "needs a person" flag counts as set. A partial review that dropped a citation goes to the owner.

**Cost of the second choice:** by a text search, 18 of 27 recent review result files (20 to 25 December, from worker-run reviews) dropped at least one citation, and several lack some flags. The coordinator will probably still ask the owner often. That is safe, but it saves less asking than hoped.

**Sending the report:** a launch guard blocked my message to the team lead, because this session may not message other agents. I did not retry, so this reply is the only copy of the report.

I ran no tests and left the Medium and Note findings (M4 to M18) alone. The `covers:` line at the top of the release test step file `G08-coordination.md` is not part of the M2 fix, and no test reads it.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Changed the Task 2 call form, added the plan-hash-invalid check line, rewrote the plan-changed check line, the test intro and the pass, plan-changed and bad-hash test cases, and the Task 4 'Steps under standing order O1' sentence (record the sha256 before each review run, pass --plan-sha256, send plan-changed to the owner)."}
{"id": "M2", "action": "applied", "reason": "Changed the Task 2 first paragraph (catalogue row G08 covers and paths cells, the '#### cli: coordinator' entry in the step file) and the Task 2 pytest acceptance line, which now runs tests/skills/test_release_testing_coverage.py."}
{"id": "M3", "action": "applied", "reason": "Added the review-needs-person check line before 'Otherwise: pass', the test intro default for the five flags and citations_dropped, the review-needs-person test case, and the words in the Task 4 'Steps' sentence that send it to the owner."}
```
