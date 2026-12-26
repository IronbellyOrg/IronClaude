# Revision 1 log

- old package: TASK-WF-subIssue1813OfIs-20261225-201050
- new package: TASK-WF-subIssue1813OfIs-20261225-210640
- old plan sha256: 7cc2dcde58b3c39e88b8cb003be5eee812368b67f36d2e288d71f3d24546ef2e
- review report: .dev/reflect/pre-TASK-WF-subIssue1813OfIs-20261225201900/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 8, "note": 3}

## Fix map

I repaired both blocking findings in the plan copy, `/tmp/sc-workflow-revise.7_cqkf38/TASK-WF-subIssue1813OfIs-20261225-210640/TASK-WF-subIssue1813OfIs-20261225-210640.md`. Both changes are in Task 7, the ending for an empty model list.

| Status | Result |
|---|---|
| DONE | F1: the reused-folder test now names a check that fails before the code change. The result file must name this run's state file, and today that field is empty. |
| DONE | F2: the test for an empty model list plus a bad recipe is now two cases, an unused folder and a folder with an older completion file (`done.json`). |
| NEXT | Re-review of the two changed lines. |

**Byte report**

The plan was 44,035 bytes before and is 44,300 bytes after (+265).

| Finding | Bytes deleted | Bytes added | Net |
|---|---|---|---|
| F1 | 84 | 212 | +128 |
| F2 | 201 | 338 | +137 |

The deleted and added figures count each whole replaced passage, including words that were kept. I counted them by hand, and their net matches the measured change in file size.

I ran no tests, because these are plan text edits only. I left the Medium findings and the notes alone, and I give no PASS.

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "In Task 7's reused-folder test bullet (Finding M5, plan line 227), the sentence that named no failing check now requires `artifacts.state_path` to name this run's state file and says that this assertion fails first."}
{"id": "F2", "action": "applied", "reason": "In Task 7's mixed-failure test bullet (Finding M8, plan line 228), the checks are split into an unused folder (no `done.json`) and a folder with an older marked `done.json` (unchanged byte for byte), with no state file in either."}
```
