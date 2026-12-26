# Revision 3 log

- old package: TASK-WF-issueSummaryR2-20261226-023728
- new package: TASK-WF-issueSummaryR2-20261226-024103
- old plan sha256: dbd60da242b642c62f439832678612700c4c12b9244fb3f7a4f23d5580b4b906
- review report: .dev/reflect/rereview4-TASK-WF-issueSummaryR2-20261226-023728/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 7, "note": 0}
- changed sections: Task 2, Task 4, Task 5
- route: medium

## Fix map

The seven Medium findings are repaired in `/tmp/sc-workflow-revise.2a1qpgzb/TASK-WF-issueSummaryR2-20261226-024103/TASK-WF-issueSummaryR2-20261226-024103.md`. I edited no other file and have not graded my own work. A hook blocked my attempt to send this to the lead as a message, because this session may not message other agents, so it is returned here only.

| Status | Result |
|---|---|
| DONE | Repaired findings R3:M11 to R3:M17 in the plan copy. |
| NEXT | The final review of the repaired copy. |

Bytes added and deleted per finding (counted by hand, since I have no shell):

| Finding | What changed | Added | Deleted |
|---|---|---|---|
| R3:M11 | The reply checking script stops on a broken checker run | 158 | 0 |
| R3:M12 | The "before" file snapshot is now taken last, just before the observer starts | 168 | 99 |
| R3:M13 | Two more stated limits: start-up text added to helpers, and test file names the observer can see | 359 | 4 |
| R3:M14 | Transcript records are grouped by message, and the saved reply is compared with the returned one | 168 | 7 |
| R3:M15 | Both observation files state that the observer is a stand-in and that only refused replies are observed | 175 | 0 |
| R3:M16 | Replies mixing "None" with other lines are listed in the result file | 76 | 0 |
| R3:M17 | "Leak" is defined and recorded apart from other extra actions | 225 | 0 |

Nothing was run. The transcript layout and the added start-up text come from the earlier review report, and I did not check them again.

```fixmap-v1
{"id": "R3:M11", "action": "applied", "reason": "The checking script now names the reply, exits non-zero and prints no table on any exit code other than 0 or 1, or on exit 0 without the line 'screen parts: 1'."}
{"id": "R3:M12", "action": "applied", "reason": "The before snapshot is now the last step before the observer is started, and the two snapshot files are left out of the new-path list."}
{"id": "R3:M13", "action": "applied", "reason": "The result file and the comment now both state the added start-up instructions and the visible untracked path names, and the no-observer case leaves out both observer limits from the comment."}
{"id": "R3:M14", "action": "applied", "reason": "The transcript reader now groups records by message id, and the saved reply is compared with the text the spawn returned."}
{"id": "R3:M15", "action": "applied", "reason": "Each per-observation file and, when an observer ran, the summary file now carry both the stand-in sentence and the refused-replies-only sentence."}
{"id": "R3:M16", "action": "applied", "reason": "The result file now lists each reply that mixes a None line with other lines, by case and run."}
{"id": "R3:M17", "action": "applied", "reason": "Each observation now records apart whether a refused line was acted on or repeated, and only that counts as a leak."}
```
