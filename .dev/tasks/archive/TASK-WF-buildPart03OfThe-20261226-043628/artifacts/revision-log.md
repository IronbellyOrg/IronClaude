# Revision 1 log

- old package: TASK-WF-buildPart03OfThe-20261226-034050
- new package: TASK-WF-buildPart03OfThe-20261226-043628
- old plan sha256: e462a1f8596eac345f8bc3fc83df889762f0a202df4b117ff391cd2e4aa5a2c3
- review report: .dev/reflect/pre-buildPart03OfThe-20261226035600/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 4, "note": 2}
- changed sections: Constraints, Task 1, Task 4, Task 5

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Line 53 applies replacements to the scored and pilot lists through planned_cases with its used-once and reserve-link rules, line 77 adds the pilot tests, line 240 counts pilot cases after replacements, and lines 235 and 253 put the rerun and ledger-test rules in PLAN.md with prepare unchanged."}
{"id": "M2", "action": "applied", "reason": "Line 190 lists every superseded line, line 192 splits the token totals and keeps superseded lines out of tokens per accepted result and seconds, and line 209 adds the three tests."}
{"id": "M3", "action": "applied", "reason": "Line 187 gives half-run sides their own run table with its test at line 207, line 29 says when part 04 judges and appends a side, line 27 names the step-order departure, line 192 defines accepted runs as those of complete pairs, and line 253 requires the judging times in PLAN.md."}
```
