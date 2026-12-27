review: 3 of 4

## In plain words

Background: This is the third review of the task plan for issue 1673, part 3 of 8 (freeze the rule for picking 30 claims to read as a check, then run the first real collection of past claims from GitHub). The plan was revised to fix four blocking faults the second review found.
What each answer does: No answer needed.
Risks: All four faults are fixed. One lesser fault is now more serious: if a claim can never be read cleanly, the part now stops after the collection and needs a new plan.

**verdict: PASS** (with notes): 0 blocking, 1 Medium, 3 Note findings.

## Step 1: evidence block

File names used below (all read only):

- PLAN (the candidate, the revised task plan): `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-010647/TASK-WF-part3Of8OfIssue-20261227-010647.md`
- BASE (the plan before the revision): `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/archive/TASK-WF-part3Of8OfIssue-20261227-001835/TASK-WF-part3Of8OfIssue-20261227-001835.md`
- PRIOR (the second review's report): `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/reflect/pre-part3Of8OfIssue-20261227002600/REPORT.md`
- FROZEN (the frozen analysis plan): `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/plan.md`
- COLLECT (the collector, the program that reads past claims): `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/collect.py`

The changed lines come from the `diff -w` output the coordinator supplied.

BEFORE (baseline)

```
< slug: TASK-WF-part3Of8OfIssue-20261227-001835
< - `## Status of this plan`, first paragraph, two changes. First: the current fingerprint is now the single line of `artifacts/plan.sha256` in this task package (`TASK-WF-part3Of8OfIssue-20261227-001835`); the package `TASK-WF-amendTheFrozenPl-20261226-223033` keeps the fingerprint before this change, and the first package keeps the first one. Second: the sentence "The last task record of that package's `progress.md` cites that file." becomes "The record of Task 3 in that package's `progress.md` cites that file.", because in this package the fingerprint is written by Task 3 and the last task is another one.
< The printed line "did not come back" does not say why. For each pull request with that line the worker reads the saved end records (the file `end.json` in each of its `trial-` folders; a local read, no GitHub call) and records their `state` and `reason`. A reason of `runner_error`, `runner_failed` or `not_json` is a failed call, not an answer of GitHub about the data: the worker reports it and asks the coordinator for one rerun of the same command. The record of the rerun replaces the first one, and the first printed lines are kept in the file.
< When the command stops with an error, the worker records the error text and reports it to the coordinator; the same command is run again only on the coordinator's word (a rerun keeps the collection date and the claim list). An exit code 0 does not mean that every read came back: Task 9 counts the failed reads.
< The failed reads: each line of `cases.jsonl` carries `read_failed`, a list of the flags `issue`, `timeline`, `blockers` and `pr_list`. The worker counts the lines with a non-empty list, for each flag and for each of the four groups, and sends the numbers to the coordinator. When any line of a group other than "unreadable" carries a flag, the coordinator decides whether round 1 is run again before part 4 (a rerun keeps the collection date and the claim list). After a rerun the records of Task 8 and of this task are written again from the new run, and the earlier numbers are kept in the files under a heading that names the first run. Flags that remain after one rerun are reported to the coordinator as a fault of the collector or of the read: the coordinator then decides between a collector repair (a new plan change: Tasks 1 to 4 again, then round 1 again) and going on with those claims listed by number and flag in the record of this part. The collector is not changed for this inside this task.
< - The file holds a table of the failed reads: one row per flag, one column per group, each cell the number of lines of `cases.jsonl` whose `read_failed` holds that flag, and the total number of lines with a non-empty `read_failed`. When that total outside the group "unreadable" is above zero, the file quotes the coordinator's decision word for word with its message id, and the task is not complete before that message exists.
< What a difference means. Part 3 asks that the three cases "are compared by hand with their GitHub pages and agree". A difference counts as agreement in two cases only: it is explained by an event dated after the end time of round 1 (the end time in `./artifacts/t8-round1.md`), and is then listed with that date; or a second read by the coordinator shows that the hand read was the slip, and is then listed with both reads. Any other difference leaves this task not complete: the worker reports it to the coordinator, and the way on is a collector repair, which is a new plan change (Tasks 1 to 4 again) and round 1 again. The collector is not repaired inside this task.
```

AFTER (candidate)

```
> slug: TASK-WF-part3Of8OfIssue-20261227-010647
> - `## Status of this plan`, first paragraph, three changes (review 2, D-M1). First: the current fingerprint is now the single line of `artifacts/plan.sha256` in this task package, whose name is the `slug` line in the frontmatter of this plan file at the time Task 2 runs and is written into `plan.md` in full (review 2, D-M1); the package `TASK-WF-amendTheFrozenPl-20261226-223033` keeps the fingerprint before this change, and the first package keeps the fingerprint from before the 2026-12-26 change (review 2, D-M1). Second: the sentence "The last task record of that package's `progress.md` cites that file." becomes "The record of Task 3 in that package's `progress.md` cites that file.", because in this package the fingerprint is written by Task 3 and the last task is another one. Third: the bracket "(the entry of 2026-12-26 below)" names the date of the new entry instead (review 2, D-M1).
> - What the status paragraph says of each older package matches that package's `plan.sha256`, and the bracket carries the date of the new entry (review 2, D-M1).
> The printed line "did not come back" does not say why. For each pull request with that line the worker reads the saved end records (the file `end.json` in each of its `trial-` folders; a local read, no GitHub call) and records their `state` and `reason`. A reason of `runner_error`, `runner_failed` or `not_json` is a failed call, not an answer of GitHub about the data: the worker reports it and asks the coordinator for one rerun of the same command. The record of the rerun replaces the first one, and the first printed lines are kept in the file. Before any rerun of the trial or of round 1, the coordinator copies `raw/`, `cases.jsonl`, `prs.jsonl`, `raw.sha256` and `reader-cases.sha256` (those that exist) to a new, named folder outside the repository, and the record of the rerun gives its full path; no rerun starts before that copy exists (review 2, D-M4).
> When the command stops with an error, the worker records the error text and reports it to the coordinator; the same command is run again only on the coordinator's word (a rerun keeps the collection date and the claim list), and only after the copy that Task 7 describes exists (review 2, D-M4). An exit code 0 does not mean that every read came back: Task 9 counts the failed reads.
> The failed reads: each line of `cases.jsonl` carries `read_failed`, a list of the flags `issue`, `timeline`, `blockers` and `pr_list`. The worker counts the lines with a non-empty list, for each flag and for each of the four groups, and sends the numbers to the coordinator. When any line of any group carries a flag, the coordinator decides on a rerun before part 4 (a rerun keeps the collection date and the claim list) (review 2, D-M2). The rerun starts only after the copy that Task 7 describes exists (review 2, D-M4). After a rerun the records of Task 8 and of this task are written again from the new run, and the earlier numbers are kept in the files under a heading that names the first run. The one rerun is one completed round 1 with exit code 0, and every flag in its lines counts, new ones included (review 2, D-M2). When the coordinator decides against a rerun, or a flag is left after the rerun, this task is not complete: the worker reports the claim numbers and flags as a fault of the collector or of the read and stops; the way on is a new plan change on the coordinator's word and round 1 again, and that plan change decides how a read that can never succeed is treated (review 2, D-M2). With no flag at all, the record says that no decision was needed (review 2, D-M2). A plan change after round 1 is not made by running Tasks 1 to 4 of this plan again: it gets its own plan and task package on the coordinator's word, with its own fingerprint and freeze, and then round 1 again with the same collection date and claim list (review 2, D-M3). The collector is not changed for this inside this task.
> - The file holds a table of the failed reads: one row per flag, one column per group, each cell the number of lines of `cases.jsonl` whose `read_failed` holds that flag, and the total number of lines with a non-empty `read_failed`. When that total is above zero, the file quotes the coordinator's rerun decision word for word with its message id; when the coordinator decides against a rerun, or a flag is left after the rerun, the task is not complete. With no flag at all, the file says that no decision was needed (review 2, D-M2).
> - The record of every rerun (`./artifacts/t7-trial-unmerged.md` for the trial, `./artifacts/t9-counts.md` for round 1) names the full path of the copy made before it (review 2, D-M4).
> What a difference means. Part 3 asks that the three cases "are compared by hand with their GitHub pages and agree". A difference counts as agreement in two cases only: it is explained by an event dated after the end time of round 1 (the end time in `./artifacts/t8-round1.md`), and is then listed with that date; or a second read by the coordinator shows that the hand read was the slip, and is then listed with both reads. Any other difference leaves this task not complete: the worker reports it to the coordinator. A plan change after round 1 is not made by running Tasks 1 to 4 of this plan again: a collector repair gets its own plan and task package on the coordinator's word, with its own fingerprint and freeze, and then round 1 again with the same collection date and claim list (review 2, D-M3). The collector is not repaired inside this task.
```

## Prior blocking findings

| id | status | AFTER text that decides it |
|---|---|---|
| D-M1 (the analysis plan would record a false history of its fingerprints and a false date) | resolved | "the first package keeps the fingerprint from before the 2026-12-26 change" and "Third: the bracket ... names the date of the new entry instead", plus the new acceptance line (PLAN:65, PLAN:76). Both older fingerprint files agree with the two statements: the amending package holds `4195e8ec...` and the first package holds `b535e15b...` (FROZEN:28). |
| D-M2 (the part could complete with failed reads) | resolved | "When any line of any group carries a flag, the coordinator decides on a rerun" and "When the coordinator decides against a rerun, or a flag is left after the rerun, this task is not complete" (PLAN:179). The acceptance line says the same (PLAN:183). The option of going on with flagged claims is gone. |
| D-M3 (the way on after the collection could not be carried out) | resolved | "A plan change after round 1 is not made by running Tasks 1 to 4 of this plan again" with its own plan, task package, fingerprint and freeze (PLAN:179, PLAN:198). The one other order to redo tasks (PLAN:100) applies before the collection. |
| D-M4 (a second run deletes the first run's saved replies) | resolved | "Before any rerun of the trial or of round 1, the coordinator copies `raw/`, `cases.jsonl`, `prs.jsonl`, `raw.sha256` and `reader-cases.sha256` ... no rerun starts before that copy exists" (PLAN:147), repeated at PLAN:162 and PLAN:179, and checked at PLAN:185. |

## New findings

| id | grade | What is wrong and the wrong outcome | Evidence | Suggested correction | origin |
|---|---|---|---|---|---|
| R3-1 | Medium | This is the second review's Medium finding D-M9 (a claim that sits on a pull request may fail its blocker read on every run), made worse by the revision. Before, the coordinator could order the part to go on with such a claim. Now one such claim leaves Task 9 incomplete after the collection, and the only way on is a new plan and another collection. The dead end is clearly described, so it does not contradict any acceptance line. Not verified: that GitHub rejects the blocker query for a pull request number, and that any real claim sits on a pull request. | PLAN:179, PLAN:183. The issue read accepts either kind (COLLECT:48), the blocker query asks for an issue only (COLLECT:66) and is sent for every claim (COLLECT:1781-1786). FROZEN:304 allows a claim on a pull request. | In the Medium pass, have Task 4 (approval before any real data) ask the coordinator to decide this case before the freeze, as D-M9 proposed. | origin=changed |
| R3-2 | Note | The review labels sit inside the instructions for what Task 2 writes into the analysis plan. An implementer could copy "(review 2, D-M1)" into that file. No rule or number would change, but removing it after the freeze would need another plan change. The quoted replacement sentences carry no label, so this is unlikely. | PLAN:65 | Delete the three "(review 2, D-M1)" labels from PLAN:65. | origin=changed |
| R3-3 | Note | "With no flag at all" can be read as "no flag in the latest run". After a rerun that clears every flag, the record could then say no decision was needed although the coordinator made one. | PLAN:179, PLAN:183; the final record asks for that decision (PLAN:211). | Write "With no flag in any run". | origin=changed |
| R3-4 | Note | A rerun after the collection command fails in Task 8 happens before the Task 9 count file exists, yet that file is named as the record of the copy's path for the collection. Both lines can still be met, but the path has to be carried from Task 8 to Task 9. | PLAN:147, PLAN:162, PLAN:165-169, PLAN:185 | Also name the path in `./artifacts/t8-round1.md` when the rerun happens in Task 8. | origin=changed |

## Follow-up candidates

- R3-1 (Medium): decide before the freeze how a claim that sits on a pull request is treated.
- R3-2 (Note): remove the review labels from the Task 2 instruction.
- R3-3 (Note): "no flag in any run".
- R3-4 (Note): record the copy's path in the Task 8 record too.

## What was covered

Covered: the supplied changed lines, the four prior blocking findings, and what they depend on. That was the whole candidate as context, FROZEN, the parts of COLLECT that write and delete files or send the reads, the two older fingerprint files, the request file and PRIOR.

The coordinator's four questions:

- **Review labels in Task 2:** they could be copied, which is unlikely and changes form only (R3-2).
- **Package name:** "the `slug` line in the frontmatter of this plan file" is enough. That line (PLAN:6) equals the package folder's name. The statements about both older packages match their fingerprint files.
- **Copy before a rerun:** the list is complete. The collector deletes or rewrites only things inside `raw/`, plus `cases.jsonl`, `prs.jsonl`, `raw.sha256` and `reader-cases.sha256` (COLLECT:229-230, 1282, 1675-1687, 1743, 1831, 1850-1860, 1885-1887). The coordinator makes the copy. Its path goes in the trial record for the trial and in the count record for the collection (PLAN:185).
- **Task 9:** with no flag it can complete (PLAN:179, PLAN:183). With a flag that never goes away it stops with a report, and the paragraph and acceptance lines agree.

Self-check: I ran no commands. I compared the AFTER lines by reading the candidate, and confirmed each BEFORE line in BASE by searching for a distinctive fragment of it, not the whole line.

Not checked:

- I did not compare the two plans in full myself, so the list of changed lines is the coordinator's.
- I did not recompute any sha256.
- I did not read GitHub or run the collector or its tests.
- I did not recheck the second review's other Medium findings or notes, apart from D-M9 because a changed line makes it worse.
- Unchanged lines were not reviewed for new faults.

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "R3-1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "When the coordinator decides against a rerun, or a flag is left after the rerun, this task is not complete", "refs": ["D-M9", "Task 9", "Task 4"], "claim": "A claim whose read can never succeed, such as a possible blocker read on a pull request number (not verified), now leaves Task 9 incomplete after the real collection and forces a new plan and another collection."}
{"id": "R3-2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "is written into `plan.md` in full (review 2, D-M1)", "refs": ["Task 2"], "claim": "An implementer could copy the review labels into the analysis plan before it is frozen."}
{"id": "R3-3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "With no flag at all, the file says that no decision was needed (review 2, D-M2).", "refs": ["Task 9", "Task 10"], "claim": "After a rerun that clears every flag, the record could say no decision was needed although one was made."}
{"id": "R3-4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The record of every rerun (`./artifacts/t7-trial-unmerged.md` for the trial, `./artifacts/t9-counts.md` for round 1)", "refs": ["Task 8", "Task 9"], "claim": "The copy path for a rerun made during Task 8 is assigned to a record file that does not exist yet."}
{"prior": "D-M1", "status": "resolved"}
{"prior": "D-M2", "status": "resolved"}
{"prior": "D-M3", "status": "resolved"}
{"prior": "D-M4", "status": "resolved"}
```
