# Revision 1 log

- old package: TASK-WF-issueSummary-20261224-062055
- new package: TASK-WF-issueSummary-20261224-064603
- old plan sha256: 39ec8c7ca5b94dc417713bbd1d30f262e83cbb91905a010b280e0a2c9fe645c9
- review report: .dev/reflect/pre-issueSummary-20261224062434/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 0, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "In Task 6 (the 20 minute time limit) I added the wait, the longer Bash timeout, use of an already arrived reply and the early timer cut handling to the description paragraph, and added the wait to the static test acceptance line."}
{"id": "F2", "action": "applied", "reason": "In Task 3 (refuse practice-run rows) the first acceptance line now requires each of the three checks with `isolated: false` and with no `isolated` field."}
{"id": "F3", "action": "applied", "reason": "In Task 1 (mask gateway credentials) I added masking of saved model replies and output, including `--shared-log` runs, to the description, and a new first-listed-after-proxy acceptance line testing it with made-up credentials."}
```
