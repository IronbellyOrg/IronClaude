# Revision 1 log

- old package: TASK-WF-issueSummaryVari-20261226-132351
- new package: TASK-WF-issueSummaryVari-20261226-141949
- old plan sha256: 856fc0a53bb2df2da5f976bc7e9b682022ecb91a1cfd718e3d379c581c735ced
- review report: .dev/reflect/pre-issueSummaryVari-20261226134030/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 3, "note": 1}
- changed sections: Constraints, Task 1, Task 3, Task 4

## Fix map

## Fix map

Line numbers are those of the candidate before these edits.

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Changed line 87 (last sentence now names only the first long-line test, the round-limit test and the call-count case), line 88 (added the comparison loop and the second long-line test to the tests that already pass) and the end of line 55 (the test file reads the new pattern list only inside test functions)."}
{"id": "M2", "action": "applied", "reason": "Changed line 38 (added the rule for one assignment inside another), lines 66, 68 and 69 (the test texts are now built from string pieces) and added one acceptance line after line 89 (the recorded pre-check of the secret scan over the test files)."}
{"id": "M3", "action": "applied", "reason": "Changed lines 22, 28 (new known limit j), 36, 65, 155, 157, 167, 170 (the publish helper cleans again after joining lines), 200 and 208, and added one acceptance line after line 176."}
```
