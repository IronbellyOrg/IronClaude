# Revision 2 log

- old package: TASK-WF-designSpec-20261204-180528
- new package: TASK-WF-designSpec-20261204-231345
- old plan sha256: e54852dce8fb13a3b661fd6602e340ed0e92f97d46bdaa09816a5ff3e0bfd435
- review report: .dev/reflect/pre-designSpec-20261204180815/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 13, "note": 7}

## Fix map

## Fix map

```fixmap-v1
{"id": "M-1", "action": "applied", "reason": "Task 12 now replaces C4's relay_count(...) == 1 with the distinct-id count from distinct_relay_ids(relay_messages(check_scan(...), ask_id)) and has an acceptance bullet naming it."}
{"id": "M-2", "action": "applied", "reason": "Task 2's port list and acceptance now include test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail, keeping its assertions and changing only its transcript to the check-envelope shape."}
{"id": "M-3", "action": "applied", "reason": "Tasks 18 to 21 each open their acceptance criteria with a skip-file bullet: when u3-skipped.md exists, only the file's existence and no U3 file changing are checked."}
{"id": "M-5", "action": "applied", "reason": "Task 16 now mirrors every sc-git-protocol and sc-implement-protocol edit byte for byte under plugins/superclaude/skills/, names the two parity tests in acceptance, and settles V6 by running them instead of make verify-sync."}
```
