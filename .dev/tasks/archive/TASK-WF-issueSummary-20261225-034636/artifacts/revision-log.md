# Revision 1 log

- old package: TASK-WF-issueSummary-20261225-030742
- new package: TASK-WF-issueSummary-20261225-034636
- old plan sha256: 8e04db98dd352cdcee8c56d740c0cb7621a1472d6bb9e03238f70360ec49cecc
- review report: .dev/reflect/pre-issue1264-20261225031029/REPORT.md
- finding_counts: {"blocking": 12, "label_high": 1, "medium": 0, "note": 5}

## Fix map

| Status | Result |
|---|---|
| DONE | Applied all 12 blocking findings to the plan copy, none rejected. The five minor notes are untouched. |
| NEXT | A fresh reviewer re-reviews the changed parts. This is not a PASS. |

A launch guard blocked my message to `team-lead` (this session may not message other agents), so this reply is the only return.

Plan copy: `/tmp/sc-workflow-revise.lt64rs37/TASK-WF-issueSummary-20261225-034636/TASK-WF-issueSummary-20261225-034636.md`

**Size:** 34,612 bytes before and 40,090 after (+5,478). I measured "before" on the original plan, assuming it matches the copy before my edits. The per-finding figures are counted by hand and approximate; they net to +5,475, 3 off the measured total.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| M-01 | 1449 | 1266 |
| M-02 | 271 | 21 |
| M-03 | 608 | 60 |
| M-04 | 1116 | 674 |
| M-05 | 611 | 168 |
| M-06 | 941 | 0 |
| M-07 | 748 | 0 |
| M-08 | 454 | 0 |
| M-09 | 314 | 133 |
| M-10 | 399 | 0 |
| M-16 | 454 | 83 |
| M-17 | 515 | 0 |

**One gap for the re-review:** if the owner picks the background job as the sender, the plan has it treat declared waits on worker sessions as unknown, so it never sends to them. That follows the review's recommendation, but the plan says nothing about what the job passes for other sessions.

I ran no code or tests and did not re-open the code lines the review cites.

## Fix map

```fixmap-v1
{"id": "M-01", "action": "applied", "reason": "Changed the Task 1 capture paragraph and acceptance bullet (ending-record type, `slow` behaviour, 900-second stop rule), replaced the Task 3 hung test with `RETRY_RUN_AGE_S` with its limits and sending kept off, updated the Task 3 test cases and removed the grace wording from Task 9."}
{"id": "M-02", "action": "applied", "reason": "The Task 1 acceptance bullet now records whether a capture reaches the mark, and the Task 9 paragraph uses only such a gateway behaviour, else `not run`."}
{"id": "M-03", "action": "applied", "reason": "Limited the Goal line to rows the watcher reads in full, added to the Task 3 watcher paragraph that unread rows wake nobody and are counted, and changed the Task 3 test bullet to use a payload from `classify_all` and `report.to_json`."}
{"id": "M-04", "action": "applied", "reason": "Replaced `reported_at` with `spent_at` or the derived state in both Task 7 paragraphs and its acceptance bullet, the Task 5 recovery block, the Task 8 sender paragraph and the Task 8 cap test, with the watcher reader keeping the new value."}
{"id": "M-05", "action": "applied", "reason": "Changed the Constraints incident definition so only a real reply renews the per-session limit, added `last_real_reply_at` and its test to Task 2, and used it in the Task 7 `incidents.py` paragraph."}
{"id": "M-06", "action": "applied", "reason": "Added frozen plan, declared wait and sleeping worker to the Task 5 eligibility list and the Task 7 refusal list with `declared_wait` and unknown refusing, and added `--declared-wait` to the Task 8 entry-point paragraph."}
{"id": "M-07", "action": "applied", "reason": "Added the `first` and `after_escape` stages to the Task 7 `eligibility.py` paragraph, a check before each of three sends and a between-sends test to Task 8, and dropped the log conditions after the first Escape in the Task 5 block."}
{"id": "M-08", "action": "applied", "reason": "Added the listed-session exception to the Task 5 recovery block, the Task 7 `eligibility.py` paragraph and its test, and the Task 9 gate."}
{"id": "M-09", "action": "applied", "reason": "The Task 7 refusal list now rejects any state but `busy` at the first stage, Task 6 gives typed text priority and adds a seventh sample to its rules and test, and the Task 8 sender test covers an idle first read."}
{"id": "M-10", "action": "applied", "reason": "Added `tool_request` to the Task 1 gateway paragraph and unit-test bullet, and named the setup for the two dialog samples in the Task 6 capture paragraph."}
{"id": "M-16", "action": "applied", "reason": "The Task 2 helper-log paragraph now lists workflow folders and counts a failed listing as unscanned, with two tests in its acceptance bullet."}
{"id": "M-17", "action": "applied", "reason": "The Task 3 hung-test paragraph now counts a helper only while the parent has written nothing newer and states both limits, and the Task 3 test bullet adds the dead-helper and two-helper cases."}
```
