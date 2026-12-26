# Revision 2 log

- old package: TASK-WF-subIssue1813OfIs-20261225-210640
- new package: TASK-WF-subIssue1813OfIs-20261225-211119
- old plan sha256: a66dacd6e8d5ff23c4fe9961fc247f8f9e5303b974c063e5b216efbef36d2bbd
- review report: .dev/reflect/rereview-TASK-WF-subIssue1813OfIs-20261225-210640/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 8, "note": 0}
- route: medium

## Fix map

The Medium pass is done: all 8 listed findings are applied and none is rejected. I did not grade the result.

Candidate: `/tmp/sc-workflow-revise.478pk1jt/TASK-WF-subIssue1813OfIs-20261225-211119/TASK-WF-subIssue1813OfIs-20261225-211119.md`

| Finding (second review) | What changed | Bytes added | Bytes deleted |
|---|---|---|---|
| F3 | Task 6 names the user-guide test that breaks and runs it; Task 10 lists it | 307 | 143 |
| F4 | Task 10 notes what a mixed first-check refusal leaves in a reused folder | 283 | 0 |
| F5 | Task 7 says what happens when the older `done.json` cannot be removed | 157 | 0 |
| F6 | Task 10 notes that the failed ending covers only the default proxy variable names | 249 | 0 |
| F7 | Task 10 notes the second case where resume skips the recipe check | 183 | 0 |
| F8 | Task 3 narrows the file-name clash test; Task 10 names the limit that leaves | 337 | 19 |
| F9 | Task 7 says the existing `workers_failed == 0` assertion stays unchanged | 226 | 103 |
| F10 | Task 2 checks the job's `output.dir` after `--output` is copied into it | 123 | 10 |
| **Total** | | **1865** | **275** |

I counted the bytes by hand because I have no tool that measures them, and I ran no tests. A `SendMessage` copy of this to the team lead was blocked by the launch-level guard hook, so this reply is the only delivery.

## Fix map

```fixmap-v1
{"id": "R2:F3", "action": "applied", "reason": "Task 6's bullet for tests/swarm/test_e2e_user_guide.py now names the line 694 assertion that changes, the file is in Task 6's pass list, and Task 10's changed-tests bullet names it."}
{"id": "R2:F4", "action": "applied", "reason": "Task 10's reused-folder bullet now ends with a sentence saying a mixed first-check refusal replaces the older result file, keeps the older state file and done.json, and makes swarm status show the older job as failed."}
{"id": "R2:F5", "action": "applied", "reason": "Task 7's older-done.json bullet now says any other OSError prints one message naming the file and error and exits 1 without a state or completion file."}
{"id": "R2:F6", "action": "applied", "reason": "Task 10's narrower-than-the-sub-issue bullet now says the failed ending for missing proxy settings covers only the default variable names."}
{"id": "R2:F7", "action": "applied", "reason": "The same Task 10 bullet now names --force-relens on a custom lens as a second case where the recipe check and formatting step are skipped."}
{"id": "R2:F8", "action": "applied", "reason": "Task 3's clash rule now tests worker N's sample name only against worker N's two patterns, and Task 10's limits bullet names the clash this can miss."}
{"id": "R2:F9", "action": "applied", "reason": "Task 7's sentence about the old pin now says the workers_failed == 0 assertion at line 244 tests the unchanged helper and is not edited."}
{"id": "R2:F10", "action": "applied", "reason": "Task 2's folder check now tests the job's output.dir after the --output value has been copied into it."}
```
