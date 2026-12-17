review: 2 of 3

# Re-review 2 of the repaired plan (excerpt of the reflect-reviewer's returned text)

Candidate: .dev/tasks/to-do/TASK-WF-designSpec-20261211-182129/TASK-WF-designSpec-20261211-182129.md (sha256 bedb7f770f2045c5611a026ec1701550d7235aa6750886add904e7f4f8baf65e)
Baseline: .dev/tasks/archive/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md (sha256 bf6332bd5f710002960dbffa1dcae5c13cc4a37b8290eb5cc66687c57f738be0)
Prior: .dev/reflect/pre-designSpec-20261211174528/REPORT.md

Prior blocking findings: D-1 resolved, D-2 resolved, D-3 resolved (as named; the replacement check is itself broken, see F1).

## F1 (Blocking (Decision), origin=changed): Task 10's new check contradicts Task 10's own instructions

An implementer who follows the text as written rewrites three passages of `docs/designs/issue-watcher.md`, as candidate line 140 instructs ("update the passages that state a 12-element launch argv ... They now say: 12 elements, or 14 ..."): the sentence at line 636, the T10 row at line 684 and the AC-8 row at line 920. The third acceptance bullet (candidate line 145) then fails: it requires that "comparing each file with its baseline copy shows only added lines and no removed or changed line", and those rewrites are changed lines. A table row cannot be amended by adding a line either, and the second bullet (candidate line 144) requires that the file no longer says the launch argv is exactly 12 elements without the 14-element case.

Fix direction: limit the "only added lines" rule to `docs/designs/issue-watcher-live-test.md`. For `docs/designs/issue-watcher.md`, allow the three named passages to change and require no other changed line.

## Follow-up candidates (not blocking, left alone)

- F2 Medium: Task 11 does not say the recorded build ruling is not the run approval.
- F3 Medium: Task 11's heading rename is a changed line, so the only-added-lines check fails if re-checked after Task 11.
- F4 Note: Task 11 does not say where the blocked state is recorded.

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "comparing each file with its baseline copy shows only added lines and no removed or changed line", "refs": ["TASK-WF-designSpec-20261211-182129.md:140", "TASK-WF-designSpec-20261211-182129.md:144", "TASK-WF-designSpec-20261211-182129.md:145", "docs/designs/issue-watcher.md:636", "docs/designs/issue-watcher.md:684", "docs/designs/issue-watcher.md:920"], "claim": "Task 10 requires rewriting lines 636, 684 and 920 of docs/designs/issue-watcher.md, so its check that the file shows only added lines and no changed line cannot pass."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "safety", "anchor": "Only when the owner has given the run approval in chat (record who and when in the live-test record)", "refs": ["TASK-WF-designSpec-20261211-182129.md:151", "docs/designs/issue-watcher-live-test.md:240", "source.md:249"], "claim": "Task 11 does not say the recorded build ruling is not the run approval, so a worker could take it as approval and start a real Orca session without the separate approval FR-1 requires."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "unpassable-check", "anchor": "at the start of Task 10 the two docs files were copied into ./artifacts/task10-before/", "refs": ["TASK-WF-designSpec-20261211-182129.md:145", "TASK-WF-designSpec-20261211-182129.md:151"], "claim": "Task 11's heading rename is a changed line, so Task 10's only-added-lines check fails if it is re-checked after Task 11."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "record the task as blocked with the reason \"awaiting run approval in chat\"", "refs": ["TASK-WF-designSpec-20261211-182129.md:151", "TASK-WF-designSpec-20261211-182129.md:19"], "claim": "Task 11 does not say where the blocked state is recorded, while the Constraints allow it only the record entry and heading rename in the live-test record."}
{"prior": "D-1", "status": "resolved"}
{"prior": "D-2", "status": "resolved"}
{"prior": "D-3", "status": "resolved"}
```
