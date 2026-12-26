# Revision 1 log

- old package: TASK-WF-issueSummary-20261225-040331
- new package: TASK-WF-issueSummary-20261225-044251
- old plan sha256: 977766aefb27e43c95f4a37d17ba20dcbd97fd87ed21810abb1a9b2d9962262a
- review report: .dev/reflect/pre-issue-1740-20261225041456/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 2, "medium": 2, "note": 3}

## Fix map

# Fix map (blocking pass, fix cycle 1)

Reviser: workflow-reviser agent. Candidate grew from 15854 to 16985 bytes (1319 added, 188 deleted). Per finding: M1 698 added, 187 deleted; M2 248 added, 0 deleted; M4 373 added, 1 deleted.

Reviser's caveats: it ran no code; the new search options (`-a`, `-i`) have not been timed and the plan's speed figures predate them; the binary-marked-record behaviour is unproven until the new test runs.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "The 'Change after the check' rule in Constraints (line 28), Task 3's re-check paragraph (line 90) and its rewritten-file acceptance line (line 101) now hash and search a changed file again, keep the worktree only if it is named, unreadable, the search fails or it changes during hashing, and leave the existing test unchanged."}
{"id": "M2", "action": "applied", "reason": "Task 1's permitted command (line 36) now has --no-line-number, --no-column and --no-color, and a new Task 2 acceptance line (line 73) tests with grep.lineNumber set in the test repository."}
{"id": "M4", "action": "applied", "reason": "Task 1's command (line 36) uses -a and -i instead of -I, Task 2 lower-cases matched checksums (line 57), a new acceptance line (line 68) tests upper-case and binary-marked records, and the measured times in Constraints (line 27) are marked as taken before the change."}
```
