# Revision 1 log

- old package: TASK-WF-remediationSourc-20261221-203714
- new package: TASK-WF-remediationSourc-20261221-212505
- old plan sha256: a41f26ebfb77c838550f42593250227e6f228c29504fcc4d5b3844a18c8f548a
- review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261221-203714-20261221204130/adversarial/merged-output.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 4, "note": 10}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 11 acceptance hunk: the retire test now lowers SAVE_MAX_FILES by monkeypatch instead of calling Setup.remove(skip=...), so it can pass before Task 13 adds the skip parameter."}
{"id": "F2", "action": "applied", "reason": "Task 13 hunks: the sentence 'accepted and unused' is replaced by a refusal of a no-match skip (including retire with no save and the dry-run behaviour), and one acceptance bullet lists the four report rows."}
{"id": "F3", "action": "applied", "reason": "Task 16 acceptance hunk: one bullet gates make lint, make test and uv run mypy against a baseline taken before Task 1, with no new task added."}
```
