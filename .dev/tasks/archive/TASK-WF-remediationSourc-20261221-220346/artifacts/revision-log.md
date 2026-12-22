# Revision 1 log

- old package: TASK-WF-remediationSourc-20261221-205611
- new package: TASK-WF-remediationSourc-20261221-220346
- old plan sha256: 5a40eb2f7b5437d707d576d4a57102bf3d1017444b3614e6224849bed1735061
- review report: .dev/reflect/pre-remediationSourc-20261221205935/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 2, "note": 2}

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Task 3's last acceptance bullet now says 'and the inserted block names no repository (the pinned sentence already in the test file is left as it is)' instead of 'and no repository name appears in the file', so the check can pass beside the pinned sentence that already names a repository."}
{"id": "M2", "action": "applied", "reason": "Task 1's second acceptance bullet now says 'on the same physical line, immediately after the new text (record line 186); the line is not split' instead of 'on the line that follows the new text', so it matches the replace-all that keeps revision 2's trailing sentences on one line."}
```
