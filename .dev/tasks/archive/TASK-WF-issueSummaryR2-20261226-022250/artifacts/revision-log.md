# Revision 1 log

- old package: TASK-WF-issueSummaryR2-20261226-013847
- new package: TASK-WF-issueSummaryR2-20261226-022250
- old plan sha256: 23d06fdd58fd8e3552ff0d742cbd1947365f457f7f05678d42261a9c72c99500
- review report: .dev/reflect/pre-issueSummaryR2-20261226014342/REPORT.md
- finding_counts: {"blocking": 10, "label_high": 0, "medium": 7, "note": 2}

## Fix map

All ten blocking findings are repaired in the candidate plan; I have not graded the result. A launch guard blocked my `SendMessage` to the team lead, so this reply is the only return and needs passing on if the lead does not receive it.

| Status | Result |
|---|---|
| DONE | Edited only `/tmp/sc-workflow-revise.vz02m83l/TASK-WF-issueSummaryR2-20261226-022250/TASK-WF-issueSummaryR2-20261226-022250.md`. |
| NEXT | The team lead has the changed parts re-reviewed. |

**Size:** 24128 bytes before, 26814 after (net +2686), both measured by pattern search.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| M1 | 192 | 40 |
| M2 | 225 | 0 |
| M3 | 250 | 0 |
| M4 | 630 | 126 |
| M5 | 352 | 130 |
| M6 | 375 | 0 |
| M7 | 218 | 0 |
| M8 | 25 | 16 |
| M9 | 206 | 0 |
| M10 | 524 | 0 |
| Total | 2997 | 312 |

The per-finding figures are my own counts of the changed words. They add to a net of +2685, one byte less than measured, and I did not find that byte.

**Check in the re-review:** when the checker refuses no reply, the M10 repair replaces the sentence "zero leaks shows only that the rule held in the cases tried", as the review report asks. The source (`source.md`, lines 45 and 88) requires that sentence without mentioning this case, so compare the new wording with it.

I ran no tests, since this is a change to plan text only. I left the lower-grade findings alone, and did not change the plan's header block, headings, task numbers or `Covers:` line.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Lines 28, 83, 103 and 135 now put the draft run folders directly under .dev/issues/, list them in W/runs.md, and let the final status check allow exactly those folders and no draft-* wildcard."}
{"id": "M2", "action": "applied", "reason": "The comment text on line 130 now gives the decision (4) reason and what accepted bullet replies mean, and the acceptance check on line 134 asks for both."}
{"id": "M3", "action": "applied", "reason": "Line 130 now names the limits the comment must hold, and line 134 checks every one of them."}
{"id": "M4", "action": "applied", "reason": "Lines 21 and 128 add a separately counted probe call, line 64 starts a probe subagent that makes one Read and changes selfcheck to read that agent's record, and line 72 stops the plan if the call and its input cannot be read back."}
{"id": "M5", "action": "applied", "reason": "The contamination clause on line 108 now covers every call that can return file content, resolves folder and pattern targets, includes the copies under W/cases/ and W/replies/, and treats an unresolved read as contaminated."}
{"id": "M6", "action": "applied", "reason": "Line 114 lets a folder with an unreadable observer record pass without record.jsonl or final-message.md, and line 85 stops and reports an unreadable helper record with no retyped reply."}
{"id": "M7", "action": "applied", "reason": "Line 66 says which line breaks belong to the marker lines, and line 108 counts screen-1.md as unchanged with at most one added final line break."}
{"id": "M8", "action": "applied", "reason": "Line 74 drops the grep -F -f option and requires a Python comparison of each whole quote."}
{"id": "M9", "action": "applied", "reason": "The 'refused only' rule on line 108 now also requires that no marker word and no reply line failing the checker's pattern (a bare None aside) appears outside the save of screen-1.md."}
{"id": "M10", "action": "applied", "reason": "Lines 128, 130 and 134 give the result file, the comment and its check separate wording for the case where no reply was refused and no observer ran."}
```
