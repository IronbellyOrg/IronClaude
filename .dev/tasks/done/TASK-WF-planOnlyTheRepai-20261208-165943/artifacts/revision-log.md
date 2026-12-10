# Revision 1 log

- old package: TASK-WF-planOnlyTheRepai-20261208-160507
- new package: TASK-WF-planOnlyTheRepai-20261208-165943
- old plan sha256: 20a508f531d8372cd83e1cfdb7ba8105a401dd4f5dd64120fe92ae9ca424d4a5
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/issues/1162/repair-plan-20261208-1602/nested/reflect-1/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 2, "note": 2}

## Fix map

# Revision fix map

## Returned reviser decision
Restricted workflow-reviser returned B1 action=applied after two surgical Edits, only on the private candidate. It pinned uncaught state.OutputConfinementError for invalid escapes, distinct from empty ordinary missing references, and a partial-resume JSONL-log case after dispatch with explicit error/exit/new-contract/state/marker assertions and paired missing-file success. No product tests or source edits. M1/M2/N1/N2 left alone. Raw returned fixmap shape used a B1 object key; the final block below mechanically normalizes that same returned decision to the governing id/action/reason schema, with no new judgment.

Original/report/repository digest comparison after the agent matched before: original plan 20a508f531d8372cd83e1cfdb7ba8105a401dd4f5dd64120fe92ae9ca424d4a5; report e341a297060a9fb2795a525e420bbf84881ac808fc1bbb30e1cd4896a4062c81; checkout digest 1ba42065f75a5aeefbb963156a69a402faf61ea0430e50729045bf2ee84b6f76. Only the private copy changed.

## Measured byte accounting
Machine byte counts: before 15296, after 16131, net +835. The two full replaced B1 lines total 825 bytes deleted and 1660 added. Reviser hand estimates (1106 added/274 deleted, net832) were unmeasured and are retained as estimates only, not used as verification. The identity-only slug replacement is helper-owned and equal length. Copy full gate PASS: four phases/tasks, acceptance sections, schema/slug/source correct, no forbidden markers.

## Fix map
```fixmap-v1
{"id":"B1","action":"applied","reason":"Pins uncaught confinement rejection separately from ordinary missing references, and names the partial-resume JSONL candidate plus discriminating error, exit, contract, state and marker assertions.","bytes_added":1660,"bytes_deleted":825}
```
