# Revision 1 log

- old package: TASK-WF-remediationSourc-20261221-002154
- new package: TASK-WF-remediationSourc-20261221-005924
- old plan sha256: 27f74d4fa1644de12262df8b704addf120f49cd861796bb9eaee2e97a496b4ee
- review report: .dev/reflect/pre-issue1051-20261221002429/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 2, "note": 5}

## Fix map

## Fix map

```fixmap-v1
M1 | applied | Changed hunks: Task 3 first bullet (Related fixture asserts only the merge's own problem list, one recommendation line and the annotated text), Task 3 re-validation bullet (annotated-line fixture defined once, `check.problems_of(text) == []` on that named fixture only), Task 4 first bullet (merge's own problem list, no `check.problems_of` call) and Task 4 command-line bullet (uses the annotated-line fixture).
M2 | applied | Changed hunk: one new bullet in the Task 2 Acceptance criteria, before the "Each new refusal test fails" bullet, requiring the whole-reply pair with exit 0, and exit 1 with exactly one reason for the comment pointing at #3.
```
