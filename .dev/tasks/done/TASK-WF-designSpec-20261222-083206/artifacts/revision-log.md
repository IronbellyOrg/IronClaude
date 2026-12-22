# Revision 2 log

- old package: TASK-WF-designSpec-20261222-082806
- new package: TASK-WF-designSpec-20261222-083206
- old plan sha256: e47fbfce83e3c595894c846a2c64a93229447f7a01a64c69805ba69ae230c9cf
- review report: .dev/reflect/rereview-3-20261222083100/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 0}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R2:M-01", "action": "applied", "reason": "All three first non-heading line sites (Task 5 twice, Task 6 once) now say first non-blank line after the heading, with one clause saying the plan governs over SPEC:317."}
{"id": "R2:M-02", "action": "applied", "reason": "The Constraints file and path placeholders and the Task 6 step 8 lines are now absolute paths, with a one-clause note that this governs over SPEC:321."}
{"id": "R2:M-03", "action": "applied", "reason": "The budget has one definition (git diff --stat of the six files), the chain-test trim waives Task 3's clauses with the waiver recorded, and a count that stays over 200 is recorded and the run continues."}
{"id": "R2:M-04", "action": "applied", "reason": "A Baseline definition (HEAD at the start of implementation, its merge-base with origin/integration) now governs every integration branch byte-identical, no-change and fails-before check."}
{"id": "R2:M-05", "action": "applied", "reason": "Both uses of on its own new line or sentence now say on its own new separate line, never added to line 115 or any existing line."}
{"id": "R2:M-06", "action": "applied", "reason": "The clean copy is a git archive of the merge-base commit into a temporary folder (no raw git worktree add, no stash), or each failing test is named as unrelated by its path."}
```
