# Revision 1 log

- old package: TASK-WF-designSpec-20261204-055333
- new package: TASK-WF-designSpec-20261204-063851
- old plan sha256: 1ff516ab44815601969f065d72c914e5db2b3e79adf719896073706ef564c5da
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-770/.dev/reflect/pre-designSpec-20261204055824/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 1, "medium": 6, "note": 2}

## Fix map

## Fix map

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "Task 4 now checks stage and level against the closed sets for every source before classification, maps out-of-set values and bad-stage to the existing word level-unknown (seven words kept), sends only research, spec, plan and debug to adopt_show, turns other per-item exceptions into report rows, and adds the unknown, blank and upper-case test cases."}
{"id": "B2", "action": "applied", "reason": "The Task 5 read-only test now patches write-capable calls by mode or flags (open, os.open, Path.write_text, Path.write_bytes, os.mkdir, os.makedirs) while reads keep working, uses a recursive snapshot that includes the launch_cwd tree, and applies the same patches to the verb through CliRunner once Task 6 registers it."}
{"id": "B3", "action": "applied", "reason": "The Task 8 check now matches only sentences that name /sc:sweep with result.md or stage.md and say the sweep notices or finds the file, and the blanket remaining-mentions restriction is removed."}
```
