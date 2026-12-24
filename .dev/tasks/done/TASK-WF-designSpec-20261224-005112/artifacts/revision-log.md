# Revision 2 log

- old package: TASK-WF-designSpec-20261224-004734
- new package: TASK-WF-designSpec-20261224-005112
- old plan sha256: bd438da97c5d55b578934d7454cac9f964f24d478cc71ac25312e32c1d85e364
- review report: .dev/reflect/pre-designSpec-20261224004155/medium-restate/review.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 0}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id":"R1:F2","status":"applied","reason":"Added an acceptance line requiring both organizations in the handoff document's allowed_owners example, which today lists only IronbellyOrg."}
{"id":"R1:F3","status":"applied","reason":"Added an acceptance line requiring run_sweep to skip, as foreign_owner and ignoring case, a loaded config whose owner is not in allowed_owners, with a test."}
{"id":"R1:F4","status":"applied","reason":"Stated that allowed_owners names are compared ignoring case and that a test loads a lower-case name."}
{"id":"R1:F5","status":"applied","reason":"The migration line now records allowed_owners in the baseline and requires run-all --dry-run to exit 0 after each upgrade."}
{"id":"R1:F6","status":"applied","reason":"Stated that the owner is read from the local origin, so a transfer that leaves the old owner there is not detected."}
{"id":"R1:N1","status":"applied","reason":"The skip text criterion now also says that this computer's allowed_owners setting may leave the owner out."}
```
