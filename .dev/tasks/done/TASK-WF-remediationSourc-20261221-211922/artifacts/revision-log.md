# Revision 1 log

- old package: TASK-WF-remediationSourc-20261221-205107
- new package: TASK-WF-remediationSourc-20261221-211922
- old plan sha256: 936f567c95c683bc6c0e8a4db78fc6eeb383add274dfd2f53ef4aea9589b0098
- review report: .dev/reflect/pre-remediationSourc-20261221205613/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 1, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "D-1", "action": "applied", "reason": "Narrowed three hunks: the Constraints sentence now reads 'must not change for any input in which every ask sits on an assistant record', the Task 5 `_scene` seventh-seed clause now shares a uuid only between two assistant records, and the Task 3 pinned row 'two assistant records sharing a uuid' keeps its expected result and names a person's reply as the later holder as the excluded case, guarded by the Task 5 record-type test."}
{"id": "D-2", "action": "applied", "reason": "Added one Task 5 acceptance bullet after the ruff bullet: `uv run mypy src/superclaude/cli/sweep/asks.py tests/sweep/test_asks.py` reports no more errors than the same run on the base commit's copy of the two files."}
{"id": "D-3", "action": "applied", "reason": "Added one Task 5 acceptance bullet after the latest-20 mutant bullet: with the old `_dedupe_announcements` body restored temporarily from the base commit's copy of src/superclaude/cli/sweep/asks.py and never kept, T1 to T3, the pinned-edge table and both differential tests pass and the bound and drop-once tests fail, then pass again once Task 1's change is re-applied."}
```
