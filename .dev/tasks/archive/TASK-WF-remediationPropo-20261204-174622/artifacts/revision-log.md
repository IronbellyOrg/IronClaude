# Revision 2 log

- old package: TASK-WF-remediationPropo-20261204-174212
- new package: TASK-WF-remediationPropo-20261204-174622
- old plan sha256: 6691db99471874733f99893d6d3ff6ca8c77124019659c118dde738228c38cbf
- review report: .dev/reflect/pre-remediationPropo-20261204173357/review-2.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 4, "note": 1}

## Fix map

fixmap-v1
F1 applied - Task 4 names the push-step registry line in tests/skills/test_worker_contract.py (near line 4074), re-checks the commit line near 4058, and lists the file in its tests and pytest acceptance line.
F2 applied - Task 16 states the throwaway fixture carries reviewed_plan_sha256 equal to the sha256 of its own plan file, for both refusal witnesses and the record-pass witness.
