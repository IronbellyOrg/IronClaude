approach-2 (implementer claims, not evidence)
Built: apply-level write cases in test_release_order.py (journal order, approved last, never on approved or unreadable, held back by failed or drift rows, no approved row for approver rule no/unknown, writer-owned story, blockers, hard prerequisite after planning, assignees, 81st story, Date header wait, None) and in test_never_overwrite.py (each piece, drift, other assignee with and without a ruling, move ruling).
Chose a shared apply world (apply_world, apply_box, apply_planned fixtures) because both files have their own `world` fixture the apply fixtures would clash with.
Believed met: T18.AC1 by the cases above plus five breakages of apply.py and gh.py that each fail the new tests; T18.AC2 because only imports of the two files changed.
After review 1 the executor added journal assertions through states_of, believing it read the journal; it reads the plan rows.
