# Revision 3 log

- old package: TASK-WF-part08Batch-20261228-181534
- new package: TASK-WF-part08Batch-20261228-183333
- old plan sha256: 3a95a40383df177f7f9d8582ce944e3a00a7eb9ebb39b4643dc1f26abd9a5f94
- review report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/o1-1671-p08-20261228T181707Z/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 1, "medium": 6, "note": 2}
- changed sections: Constraints, Task 3

## Fix map

## Fix map

One surgical cycle with two reviser passes (blocking, then medium, on the coordinator's direction).

```fixmap-v1
{"id":"F2","action":"applied","reason":"Task 3 ends at 'left to the hosted checks'; Constraints now requires them to pass before merge."}
{"id":"F1","action":"applied","reason":"Task 3 saves the case count and, at 33, a passing --full run."}
{"id":"F3","action":"applied","reason":"The changed-paths check also reads git status, with its limit stated."}
{"id":"F5","action":"applied","reason":"A replaced planted case's defect line is overwritten."}
{"id":"F6","action":"applied","reason":"Stop and tell the coordinator if a refill would change an earlier case's note."}
{"id":"F7","action":"applied","reason":"The pull request text is saved to ./artifacts/pr-body.md."}
{"id":"F8","action":"applied","reason":"Stated as a known limit with a rerun of the draw tests."}
```
