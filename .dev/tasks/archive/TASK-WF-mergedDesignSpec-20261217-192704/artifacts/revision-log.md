# Revision 1 log

- old package: TASK-WF-mergedDesignSpec-20261217-181700
- new package: TASK-WF-mergedDesignSpec-20261217-192704
- old plan sha256: a55b293dd44d0e924553fda4176e8afd0ce59264ace921c4632266b3bd4f5e69
- review report: .dev/reflect/pre-TASK-WF-mergedDesignSpec-20261217-181700-20261217182713/REPORT.md
- finding_counts: {"blocking": 8, "label_high": 0, "medium": 9, "note": 8}

## Fix map

fixmap-v1
M01: applied. Tasks 9 and 15 now route the direct-t3 and direct-t4 arms without a panel file (no-resolve path).
M02: applied. Task 12 no longer runs a pytest file that Task 20 creates; the order was repaired.
M03: applied. Task 2 registry test ("not built") has an owner after the stubs are replaced.
M04: applied. Tasks 7 and 23 name the existing test files they update instead of a new test file.
M05: applied. Task 26 no longer needs tests/agents green while G-769 is open; the held-default check is stated.
M06: applied. The two Track C measurements (ask delivery time, transcript size) now have a task.
M07: applied. The skill-side "installed CLI too old" probe has an owner task.
M08: applied. The answered-B7 case has a task step.
