# Revision 3 log

- old package: TASK-WF-designSpec-20261221-214508
- new package: TASK-WF-designSpec-20261221-215442
- old plan sha256: da2c4f22c12af60229857ce692a131856c91906d11568b8b154569508d36fda2
- review report: .dev/issues/1347/worker-spec/nested/reflect-3/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 10, "note": 0}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:G1", "action": "applied", "reason": "The Task 5 carry-over guard now covers a delivered `row_gone` or `pr_gone`, names `OBLIGATION_KINDS` and `_combined_snapshot` as places that treat `pr_gone` the same, and adds one `pr_gone` case to `test_accepted_resend_does_not_resurrect_a_delivered_row_gone`."}
{"id": "R1:G2", "action": "applied", "reason": "One sentence was added after the Task 4 `workers` marker sentence, saying a source scanned complete at the first seed gets its marker then (`pr` and `inbox` included) and only a source that first reads complete after the seed joins silently."}
```
