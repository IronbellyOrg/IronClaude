# Revision 2 log

- old package: TASK-WF-issue1420Stage3R-20261223-040531
- new package: TASK-WF-issue1420Stage3R-20261223-042138
- old plan sha256: 34dc70f03a3de8f73a7abe843eb55f0d2d0ace76a94236fefd206c76d2b1f80f
- review report: .dev/reflect/pre-TASK-WF-issue1420Stage3R-20261223-040531-20261223040759/REPORT.md
- finding_counts: {"blocking": 6, "label_high": 0, "medium": 3, "note": 1}

## Fix map

## Fix map

```fixmap-v1
{"id": "M-01", "action": "applied", "reason": "Task 5 now changes tests/ci_support/test_selection_lane.py lines 25 to 34 to require a non-empty sorted file list and keep the lane command comparison."}
{"id": "M-02", "action": "applied", "reason": "Task 4 keeps all three cases of the negative control at line 467; the test case removes nothing and asserts no problem."}
{"id": "M-03", "action": "applied", "reason": "The Task 14 comparison bullet builds before and after id lists and needs a named reason per full id."}
{"id": "M-04", "action": "applied", "reason": "The Task 14 trials bullet adds save folders, a per-test comparison, a results table and keep or reject."}
{"id": "M-05", "action": "applied", "reason": "The Task 14 after-side and trials bullets start from measure/ci-1420 and check each run's headSha."}
{"id": "M-06", "action": "applied", "reason": "Task 5 predicts from the heaviest group with both figures, states the miss and the next step; the Goal says aimed under 223 s."}
```
