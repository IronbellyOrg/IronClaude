# Revision 1 log

- old package: TASK-WF-issueSummary-20261224-193623
- new package: TASK-WF-issueSummary-20261224-195519
- old plan sha256: dd57f48923e33fba95ffcc4949a8ed3f3be8b49a45bdeed631bfdef296ea9dec
- review report: .dev/reflect/pre-TASK-WF-issueSummary-20261224-193623-20261224193716/REPORT.md
- finding_counts: {"blocking": 8, "label_high": 3, "medium": 4, "note": 0}

## Fix map

## Fix map

```fixmap-v1
{"id": "S-01", "action": "applied", "reason": "In Task 1's third acceptance criterion, the reply case is now limited to the ask coming first, and a new sentence says that in the order Write, reply, ask only the Bash ask is listed."}
{"id": "S-02", "action": "applied", "reason": "In Task 5's t5-combined.md criterion, the note now records the tested commit and checks that commit's own history for issue 1685's change instead of origin/integration."}
{"id": "S-03", "action": "applied", "reason": "Task 4's late-result paragraph now says last non-blank line, and its first test criterion adds the empty numbered line after the exit trailer to the test record."}
{"id": "S-04", "action": "applied", "reason": "Task 3's first rule treats the no-output text as empty, and the stays-listed criteria of Task 3 and Task 5 test it."}
{"id": "S-05", "action": "applied", "reason": "In Task 4's paragraph on which asks a late reply may answer, the cut-off is now when the job's own start result arrived."}
{"id": "S-06", "action": "applied", "reason": "In Task 5, the same-words suppression paragraph is replaced by a known-limit sentence, and the matching clause is removed from the second acceptance criterion."}
{"id": "S-07", "action": "applied", "reason": "Task 1's opening paragraph now uses _ends_exchange in has_human_reply, and a new criterion tests that the backward read goes past a job notice."}
{"id": "S-08", "action": "applied", "reason": "Task 5's message-id paragraph now takes the id from a whole read of the ask's output with any exit code, with a new test criterion."}
```
