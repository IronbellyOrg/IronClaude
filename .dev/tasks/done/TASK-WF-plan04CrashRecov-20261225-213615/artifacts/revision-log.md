# Revision 2 log

- old package: TASK-WF-plan04CrashRecov-20261225-213011
- new package: TASK-WF-plan04CrashRecov-20261225-213615
- old plan sha256: a063181b3b2194c49f7075db5c671852bd07689dfcc83e2ae509f43b69963d61
- review report: .dev/reflect/pre-TASK-WF-plan04CrashRecov-20261225-213011-review2/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 1}
- route: medium

## Fix map

## Fix map

Pass: medium (the one Medium pass; fix cycle count unchanged at 1). Bytes added / deleted, counted by the reviser by hand: R2:F4 114 / 3; R2:F5 553 / 0; R2:F6 477 / 9; R2:F7 157 / 0.

```fixmap-v1
{"id": "R2:F4", "action": "applied", "reason": "The long-line test now uses `a` plus 400 quotes, so the unchanged scan's cut produces output that does not parse, and the expected value is `a` plus 299 quotes."}
{"id": "R2:F5", "action": "applied", "reason": "Added a test that makes only `git status` fail and checks for the stderr line and a successful exit, named in Task 2's acceptance line."}
{"id": "R2:F6", "action": "applied", "reason": "The empty-stderr test now includes a project without `.dev`, and a new test closes `~/.claude/projects`, named in Task 4's acceptance line with the count updated to five."}
{"id": "R2:F7", "action": "applied", "reason": "The odd-lines parser test now includes a text part whose value is the number 5, which raises an error if the text-type check is left out."}
```
