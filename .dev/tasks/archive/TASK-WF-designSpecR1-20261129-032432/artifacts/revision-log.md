# Revision 4 log

- old package: TASK-WF-designSpecR1-20261129-030501
- new package: TASK-WF-designSpecR1-20261129-032432
- old plan sha256: 14044f336a81d3546827d9411513595ea93f529f1f4dc2128eaa2b1091d2a906
- review report: .dev/tasks/archive/TASK-WF-designSpecR1-20261129-030501/artifacts/re-review-3.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 1, "note": 1}

## Fix map

# Fix map (owner revision 2 of TASK-WF-designSpecR1-20261129-030501)

Not a finding repair: the owner (Clay, 29 Nov 2026) asked for two additions. Reviser: workflow-reviser (Read, Edit, Grep, Glob), edits to the plan and to `source.md` (new section 13). Requirement ids: R2-1 (projected time varies with complexity; decision A-6) and R2-2 (overhead components from timestamps; standard allowance as Clay's owner value; decisions A-4, A-5).

```fixmap-v1
{"id": "R2-1", "action": "applied", "reason": "Task 10 complexity section, ratios and tests, Task 12 section, Task 14 section and decision A-6 now show how projected time varies by complexity, with n and floors."}
{"id": "R2-2", "action": "applied", "reason": "Overhead definitions, per-record components, tests, table figures, findings and proposal allowance sections now hold the overhead measured separately with a standard allowance as Clay's owner value."}
```

Bytes (hand-estimated by the reviser, no shell): added about 9,100 (3,600 of them in source.md), deleted about 440.
