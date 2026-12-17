# Revision 2 log

- old package: TASK-WF-foldDiffgate2-20261201-230039
- new package: TASK-WF-foldDiffgate2-20261202-000149
- old plan sha256: dbd6bbbf9deb86cce5f79d304fd039cb026442615d14f6fdb8b09a9f0961628e
- review report: .dev/reflect/pre-foldDiffgate2-20261201230459/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 4, "note": 9}

## Fix map

## Fix map

Source: output of the `workflow-reviser` agent (reflect2-reviser), copied verbatim. Rename edits made afterwards by the coordinator on the same copy (not blocking findings, mechanical consequences of the new package id): the two occurrences of the old package id in the plan text (Constraints locate command, Task 6 hand-off) and three wording changes in Task 6 so that the allow-list text names both archived predecessor packages.

```fixmap-v1
{"id": "MF-1", "action": "applied", "reason": "Task 3's pin-sensitivity step now imports the test's own section helper and pin, asserts helper(base)==PIN, then deletes each of the six non-flag section lines (455, 458, 459, 460, 462, 463) with a content check and asserts helper(mutated)!=PIN, and the acceptance names these assertions."}
{"id": "MF-2", "action": "applied", "reason": "Task 5 now replays every failing check (pytest, make lint, the sync-dev and verify-sync pair, the front-matter awk) in the base clone, defines per check type what 'also fails on the base' means, records PRE-EXISTING with a node id or check command, and accepts 'passing or listed as PRE-EXISTING'."}
{"id": "MF-3", "action": "applied", "reason": "Task 6 now carries a hand-off for the owner's session (commit and push, pr-submit with the Refs or Fixes rule, body quoting retirements.md and the BASE/PRE-EXISTING block, re-stage by located paths) plus an acceptance line that compares it with source.md:36, checks both files exist and reads gh pr view after opening."}
```
