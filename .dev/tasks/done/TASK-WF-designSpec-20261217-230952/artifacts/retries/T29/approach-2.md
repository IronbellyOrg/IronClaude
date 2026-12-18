b6873ba9b8ca4f636b4ae334de21c7093f8c0956
Implementer claims (not evidence). Attempt A2 = the fix pass after the A1 review.
1. Built: the gate outputs under artifacts/gates/ (sync-dev, lint, verify-sync, helper check, two full test runs, reruns of the failing tests), the comparison of the changed paths with the allowed list (gates/changed-files.md) and the running list artifacts/allowed-list-differences.md; two forced edits outside the allowed list, to the release-testing catalogue template and its step file for the new hook.
2. Why: Task 29 asks for the repository's own gates and for the changed files to be checked against the allowed list, with every difference explained.
3. A2 fix pass: a second full test run after the last edits (41,253 passed, 3 failed), and a run of the three remaining failing tests on a clean export of the start commit, where they fail the same way.
4. Believed met: T29.AC3 (the comparison is rerun by the submit step after staging) and T29.AC4 (the comparison and each difference explained in changed-files.md). Not met and not meetable by a file change: T29.AC1 (`make test` exits 2 in this environment before and after this work) and T29.AC2 (five paths outside the allowed list; four have no Ruling).
5. Both open findings need an owner's Ruling, relayed by the coordinator, that the run cannot create.
