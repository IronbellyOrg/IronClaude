# Revision 1 log

- old package: TASK-WF-remediationSourc-20261222-203531
- new package: TASK-WF-remediationSourc-20261222-214024
- old plan sha256: bba952f12d791966520b9458174bd0f2cb7d76e01d78f6bb1b205f6c36be6a4a
- review report: .dev/reflect/pre-remediationSourc-20261222203841/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 7, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Changed two hunks in Task 3: added the Replay harness (F1) passage after 'both are read only to make the copies.' and rewrote the second half of the t3-replay.log bullet (harness rooted at the temporary folder with the source-path assertion, a second fresh copy for the base-code run, hashes of the live files' first bytes instead of whole-file hashes, hash_mismatch reported)."}
{"id": "F3", "action": "applied", "reason": "Changed three hunks in Task 6: added the (F3) passage in the body listing requirements lines 204, 455, 503 and 672, the new owner-record exit-2 row and the two-path rewrite of docs lines 122 and 129; extended the first acceptance bullet and added the line-damage test bullet; widened the allowed hunks in the git diff -U0 bullet to cover those lines."}
```
