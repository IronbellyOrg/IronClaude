# Revision 1 log

- old package: TASK-WF-planSource-20261215-171338
- new package: TASK-WF-planSource-20261215-174847
- old plan sha256: ba5d3d97237a14390e101815885d6ae1bbe4794e1937f72d0b22785ebbae5c1c
- review report: .dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 7, "note": 6}

## Fix map

## Fix map

Reviser: workflow-reviser (tools Read, Edit, Grep, Glob). Findings repaired: B1 and B2 of `.dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/REPORT.md`. Only Task 12 changed (plus the slug line, set by `prepare`). The reviser could not measure bytes (no shell); its hand count: B1 about +1,090 and -640 bytes, B2 about +1,860 and -800 bytes; measured by the coordinator, the plan grew from 47,449 to 49,202 bytes. The checkout digest, the report hash and the original plan hash were identical before and after its run.

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "Task 12 body: the --migrate sentence now reads id, enabled and reuseSession first, creates with create_args(workspace, enabled=<old value>), checks with list_automations, removes by recorded id last, stops with the old job intact on failure, creates nothing when two rows share the name; the 'recreate is not atomic' sentence is replaced; the failed-create acceptance bullet is replaced by failed-create, disabled-stays-disabled and second-run idempotence checks."}
{"id": "B2", "action": "applied", "reason": "Task 12 body and acceptance bullets: a keyless row counts as not reused (source.md:347) with a whole-reply guard for replies that never carry the field, null and non-boolean values named as unknown, the exists dict kept only for true, needs-migration carrying the observed value, the fake storing reuseSession from the create argv, and test_a_disabled_job_is_reported_not_switched_on rewritten with the rule."}
```
