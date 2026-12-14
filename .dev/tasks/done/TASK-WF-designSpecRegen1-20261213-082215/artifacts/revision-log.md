# Revision 1 log

- old package: TASK-WF-designSpecRegen1-20261213-071027
- new package: TASK-WF-designSpecRegen1-20261213-082215
- old plan sha256: ed9b59c2b61b1da424e1beb0f3a08883a6f588f107a74e827ffabc54236c866a
- review report: .dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 6, "note": 8}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Deleted the package-validation/chain-count bullet and the old-package bullet from Task 6's acceptance criteria (the hunk under 'Task 6: Add the package-validation and chain-count helpers to remediate.py'), since Task 8's bullets already hold those CLI tests; Task 6 keeps its cmp bullet."}
{"id": "F2", "action": "applied", "reason": "Deleted the third acceptance bullet of Task 19 (the pr-notes.md disposition check) and changed the disposition clause in Task 21's body from 'changed in which task' to 'changed in one of tasks 11 to 17, or in task 19 for docs/designs/surgical-remediation.md and docs/developer-guide/review-severity-rule.md', so Task 21's last bullet carries the check with the corrected range."}
{"id": "F3", "action": "applied", "reason": "In Task 8's third acceptance bullet, replaced the substring filter -k \"test_route or cli or reader or package\" with the name-prefix filter -k \"test_route or test_cli\" (noting the test_remediation_ref_* pins are not selected), and added one sentence to Task 2's body naming all its CLI tests with the prefix test_cli_ so the filter selects them."}
```
