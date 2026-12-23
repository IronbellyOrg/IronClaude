# Revision 2 log

- old package: TASK-WF-fixC4C5Brief-20261223-065832
- new package: TASK-WF-fixC4C5Brief-20261223-070222
- old plan sha256: 2ae4169dcacbfdee0eb4f010876350281e171c135b6ee750bbbbd569c08c3fb4
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/archive/TASK-WF-fixC4C5Brief-20261223-065832/artifacts/review-2.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 8, "note": 1}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:F10", "action": "applied", "reason": "The fail-first check now exempts unchanged behaviour and makes reply tests assert the question is still listed first."}
{"id": "R2:F2", "action": "applied", "reason": "The decision ledger split is recorded as a follow-up under Constraints."}
{"id": "R2:F3", "action": "applied", "reason": "The double relay from a question file plus a background ask is recorded as a follow-up under Constraints."}
{"id": "R2:F4", "action": "applied", "reason": "Task 1 now gives a reply only to a waiting ask and uses each reply id once, which also covers F6, with a matching acceptance check."}
{"id": "R2:F5", "action": "applied", "reason": "Task 1 and its acceptance check now exclude the two other automatic Orca notices."}
{"id": "R2:F7", "action": "applied", "reason": "Both unread reply routes are recorded as a follow-up under Constraints."}
{"id": "R2:F8", "action": "applied", "reason": "Task 1 now looks for --wait only outside quoted text, and the background-notice check covers a question that mentions it."}
{"id": "R2:F9", "action": "applied", "reason": "Task 5 now gives the short model session's steps and pass or fail signs."}
```
