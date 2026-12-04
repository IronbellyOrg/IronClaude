# Revision 1 log

- old package: TASK-WF-issue950ShrunkSc-20261203-082753
- new package: TASK-WF-issue950ShrunkSc-20261203-093325
- old plan sha256: a3e483b4ee3f53c6d68bfe966b0357d48bb3a6ad8fee6df59136706ae8c97c20
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/reflect/pre-issue950shrunksc-20261203082938/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 1, "note": 5}

## Fix map

```fixmap-v1
{"id": "WSG-01", "action": "applied", "reason": "Task 1 now adds a one-minute screen-check step after A1 and keeps A1, A2, A3 (5 minutes), A4, the veto, the one-copy limit and the typed-copy line unchanged, and Task 2 keeps the existing A2 and A3 pins and adds one new pin."}
{"id": "WSG-02", "action": "applied", "reason": "The by-hand fake-orca smoke run with the resolver-smoke.md record moved from Task 4 to Task 5's acceptance criteria and reads its result from the log row."}
{"id": "WSG-03", "action": "applied", "reason": "Task 4 uses timeout -k 0.5 with t = min(2.5, 3.5 - elapsed) and maps exit 124 and 137 to orca_timeout, and Tasks 5 and 6 add a TERM-ignoring fake that must still end within 5 s with exit 0 and a logged row."}
```
