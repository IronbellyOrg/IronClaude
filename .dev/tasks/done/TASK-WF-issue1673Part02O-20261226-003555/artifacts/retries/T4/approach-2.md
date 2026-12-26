Implementer claims (attempts 1 and 2 of Task 4), not verified by a reviewer:
- Attempt 1: pure functions open_intervals, open_at, open_at_candidates, branch_carries, cross_references, presumed_good, files_state and files_for_case, plus the event kinds merged and cross-referenced in the one event parser.
- Attempt 2 (the one fix pass): files_for_case now counts a commit only when it has at most one parent and is dated at or before T, so a list left empty by the merge-commit skip is "lost"; one new test.
- The file ./artifacts/plan-faults.md was planned for a later task of the run (Tasks 6 to 8 name entries for it) and was not written yet; the fix pass did not write the entry the first review asked for.
