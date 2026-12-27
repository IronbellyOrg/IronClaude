020e6327763c11d4c9bee8b9382a87c6aeb13679 3902e8918acc03b7a11a0199015fe07780e4ad61

## Acceptance criteria

Paths below are under `.dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/` unless they start with `.dev/eval-workspaces/`.

- T10.AC1 (hand-check file: three cases, the rule, each fact with both values, differences under three headings): met. t10-hand-check.md:5, t10-hand-check.md:13-32, t10-hand-check.md:34-46. One sentence in line 5 is false (F10.1); the three picked cases are still the right ones.
- T10.AC2 (table of the four assumptions, with items and numbers): met. t10-assumptions.md:5-10, t10-assumptions.md:14.
- T10.AC3 (fallback named, with the numbers, no saved value changed): met. t10-assumptions.md:10, t10-assumptions.md:18-26.
- T10.AC4 (part 3 record holds each listed item): met. part3-record.md:3-7, part3-record.md:9-66, part3-record.md:72-74.
- T10.AC5 (full path of `raw/`, only in this worktree, do not remove before copying): met. part3-record.md:68-70.
- T10.AC6 (no issue, pull request or comment text copied): met. t10-hand-check.md:13-48, t10-assumptions.md:5-26, part3-record.md:15-74 hold numbers, dates, states, counts, logins and hashes.
- T10.AC7 (the worker ran no GitHub read for this task): met. t10-hand-check.md:9. A search of this worktree's session logs found no `gh issue view` or issue timeline read for 842, 599 or 1387 in any shell command.

F1.1 sev=blocking trigger=B2 ac=T10.AC1 at=.dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/t10-hand-check.md:5 anchor=.dev/eval-workspaces/exp-claim-preflight/cases.jsonl:274 chk=n,y,n,n family=pick-rule-wording fix=say "No line in that order has either" and name issue 1392 first=A1 origin=new: The file says no line has a non-empty reopened_after or state_at_t closed; line 274 (issue 1392) has reopened_after. The pick script counted only lines inside the seeded order.
