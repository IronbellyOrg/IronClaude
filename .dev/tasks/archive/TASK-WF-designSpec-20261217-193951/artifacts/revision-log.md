# Revision 2 log

- old package: TASK-WF-designSpec-20261217-171950
- new package: TASK-WF-designSpec-20261217-193951
- old plan sha256: 05931f9fc6c3eba57b383d140e6ef09fcea9c619aa1d7201aeb10c0bb5c5710e
- review report: .dev/reflect/pre-TASK-WF-designSpec-20261217-171950-20261217172400/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 14, "note": 8}

## Fix map

fixmap-v1
{"id": "M01", "action": "applied", "reason": "Task 19 now depends on Task 18 and names where the pilot's case folder (dev/), analysis-plan.md and leak-audit.json come from; Task 18 also audits the 3 development cases and writes the pilot root's leak-audit.json."}
{"id": "M03", "action": "applied", "reason": "Task 18 now has one replacement source (next eligible candidate in selection.json beyond the drawn 30), builds each replacement with eval build-case and runs eval leak-check before its reader audits, the second source clause is deleted, and the acceptance line covers it."}
{"id": "M04", "action": "applied", "reason": "Task 13 now owns the judge and score command entries (verify first, then the frozen entry script) and its first acceptance line adds a changed-byte test where one changed byte makes run, judge and score refuse with E-FREEZE-MISMATCH."}
