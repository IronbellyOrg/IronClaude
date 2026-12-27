# Revision 1 log

- old package: TASK-WF-buildPart04OfThe-20261226-105550
- new package: TASK-WF-buildPart04OfThe-20261226-114637
- old plan sha256: 0af87367d9c935d295a3985498710f46492f6a09164be61dbabab6cacb5e4515
- review report: .dev/reflect/pre-buildPart04OfThe-20261226110400/REPORT.md
- finding_counts: {"blocking": 7, "label_high": 4, "medium": 12, "note": 0}
- changed sections: Constraints, Task 1, Task 2, Task 3, Task 4, Task 5, Task 6

## Fix map

## Fix map

```fixmap-v1
{"id": "P1", "action": "applied", "reason": "Line 140 now accepts a dispute only through one `dispute:` line, line 63 adds that line's form to adviser.md outside the copied passage, and line 154 tests a minor dispute, a blocking dispute and a missing dispute line."}
{"id": "P2", "action": "applied", "reason": "Lines 29, 174 and 202 limit deletion to entries named `xsf-`, line 174 refuses a folder that is or holds the checkout or home and renames the lock file, and the tests on lines 185, 189 and 190 are changed to match."}
{"id": "P3", "action": "applied", "reason": "Lines 96, 98, 99 and 101 pass the tool name, test `pattern` only for Glob, leave out search and written text but not interpreter input, and follow `cd`, while line 63 adds the temporary folder instruction and line 116 the tests, run together with P5's."}
{"id": "P4", "action": "applied", "reason": "Line 109 replaces known credential values by plain replacement in every returned text and broken detail, with tests added on lines 119 and 161."}
{"id": "P5", "action": "applied", "reason": "Lines 96, 98 and 99 follow links inside the call's folders before `..` with the narrow interpreter exemption, lines 88 and 108 run the check while the folders exist, lines 40 and 100 state the limits, and line 116 holds the tests, run together with P3's."}
{"id": "P6", "action": "applied", "reason": "Line 108 now kills each process group by saved id after every wait and in the finally block with the stated guards, line 40 records the own-group limit, and line 119 adds the tests with `os.killpg` replaced."}
{"id": "P7", "action": "applied", "reason": "Line 180 marks each single held record with its line before appending and recovers a stop between the two writes, lines 177 and 178 are narrowed so they no longer forbid that mark, and line 188 adds the tests."}
```
