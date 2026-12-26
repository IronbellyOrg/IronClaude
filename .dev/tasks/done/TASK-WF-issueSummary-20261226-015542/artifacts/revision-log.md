# Revision 2 log

- old package: TASK-WF-issueSummary-20261226-014623
- new package: TASK-WF-issueSummary-20261226-015542
- old plan sha256: 0a86dc696f5ac2d07fa6067231824dc17b5f16c24fa1b372631cbd90c3c7daea
- review report: .dev/reflect/rereview-TASK-WF-issueSummary-20261226-014623/rereview-3.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 2}
- route: medium

## Fix map

# Fix map of the Medium pass (findings F3, F5, F6 of `.dev/reflect/pre-TASK-WF-issueSummary-20261226-011224-20261226011700/adversarial/merged-card.md`, listed by the script as R2:F3, R2:F5, R2:F6)

Bytes added and deleted per finding, as the reviser reported them (counted by hand): R2:F3 347 added, 29 deleted; R2:F5 218 added, 86 deleted; R2:F6 55 added, 0 deleted.

## Fix map

```fixmap-v1
{"id": "R2:F3", "action": "applied", "reason": "Line 58 now says how a re-read is saved and which answer is latest, and lines 67, 89, 103 and 136 check the latest answer, with 'once' changed to 'at least once' on lines 67, 89 and 103."}
{"id": "R2:F5", "action": "applied", "reason": "Lines 58, 67, 89, 103 and 136 now require ranges from line 1 (or byte 1) to the end with no gap, and line 39 requires the delivered file to say the read record is the helpers' own report."}
{"id": "R2:F6", "action": "applied", "reason": "Line 37 now has the owner say whether the call is automatic or on request for the places named under 'Other places', and line 128 already reuses that meaning."}
```
