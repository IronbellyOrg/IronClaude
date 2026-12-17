# Revision 3 log

- old package: TASK-WF-planSource-20261215-183917
- new package: TASK-WF-planSource-20261215-185030
- old plan sha256: f28478b0731052a09eb198c58beb09379541b04eb1e2855e17f89453b4cc4909
- review report: .dev/issues/1399/revision-2-medium-fixes.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 3}

## Fix map

## Fix map

Revision 2: the Medium findings M1 to M4 and the stale reference N1 of `re-review-2.md`, repaired on the person's order ("yes, fix mediums"). No reviser agent ran; the author edited the copy with the Edit tool only. Source of the change: `.dev/issues/1399/revision-2-medium-fixes.md`.

Changed text only: Task 10 (one task number); Task 15 (conditions (b), (d), (f), the sentence naming the exception in the Closure clause bullet, and two acceptance bullets); Task 16 (the still-running old agent paragraph); Task 17 (the owner check and the plan's open choices).

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Task 15 text: the sentence added to the Closure clause bullet now names the restart close clause as the exception to the two 'never' sentences, and the acceptance bullet requires a test for it."}
{"id": "M2", "action": "applied", "reason": "Task 15 condition (b): no unsettled handoff of that worktree records the handle (read with handoff-show), plus the Task 16 and Task 17 stop cases."}
{"id": "M3", "action": "applied", "reason": "Task 15 condition (d): log size and modified time recorded, re-read before the close, document regenerated once if the log grew, open ask recorded in the run note."}
{"id": "M4", "action": "applied", "reason": "Task 15 condition (f) and the Task 16 paragraph: a failed or lost start is reported once, the handoff document is named and kept, the start is settled by worker-list and never retried in a loop."}
{"id": "N1", "action": "applied", "reason": "Task 10 text: the coordinator rules are now named Task 16."}
```
