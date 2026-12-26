# Revision 1 log

- old package: TASK-WF-plan1873ARequest-20261225-172134
- new package: TASK-WF-plan1873ARequest-20261225-180620
- old plan sha256: 5f07b434c09b226fc30a32e435f7e75791dadbad45501808635abfb72d358e5a
- review report: .dev/reflect/pre-plan1873ARequest-20261225172700/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 6, "note": 3}

## Fix map

All four blocking findings are repaired in the candidate plan. I claim no PASS.

File: `/tmp/sc-workflow-revise.rsexnija/TASK-WF-plan1873ARequest-20261225-180620/TASK-WF-plan1873ARequest-20261225-180620.md`

Size: 25,899 bytes before and 26,506 after (607 added, 0 deleted).

| Finding | What was wrong | Bytes added | Bytes deleted |
|---|---|---|---|
| M1 | No test refused a missing requested model name | 92 | 0 |
| M2 | No test refused a result set on a failed repeat | 112 | 0 |
| M3 | The label's review side (`arm`) and run number (`repeat`) had no allowed values or test | 155 | 0 |
| M4 | The short finding's result (`outcome`) had no stated values | 248 | 0 |

The M4 repair is a new format decision: `kept`, `disproved`, `unproven`, or empty (null). No source line states these word for word, and the review report says the coordinator should see this in the approval request.

I also tried to send this report to `team-lead`. The launch-level guard hook blocked the message because this session may not message other agents. I did not retry, so this reply is the only copy.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "In Task 3's call-entry test criterion, added that an empty text, a null and a missing key in requested_model are each refused."}
{"id": "M2", "action": "applied", "reason": "In Task 3's repeat-row test criterion, added that a row differing from the accepted failed row only by a string in outcome is refused."}
{"id": "M3", "action": "applied", "reason": "In Task 4, gave arm and repeat their allowed values in the label format paragraph and added refusal tests, including true in repeat, to the test criterion."}
{"id": "M4", "action": "applied", "reason": "In Task 3, stated the short finding's outcome values in the findings entry paragraph and added a refused-value test to the short-finding test criterion."}
```

Not checked: no code or tests were run, and the medium findings and notes (M5 to M13) are untouched.
