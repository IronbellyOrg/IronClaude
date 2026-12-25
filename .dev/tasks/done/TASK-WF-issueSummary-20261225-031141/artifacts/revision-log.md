# Revision 2 log

- old package: TASK-WF-issueSummary-20261225-024451
- new package: TASK-WF-issueSummary-20261225-031141
- old plan sha256: 1f7be3c4744fb859336150442e21307e7fb850201230109e0a36ef74eb0229c7
- review report: .dev/reflect/pre-issue-1247-20261225020635/rereview-2/card.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 2}
- route: medium

## Fix map

# Reviser output, Medium pass (pass_kind: medium, ids R1:N1, R1:N2, R2:F4, R2:F5, R2:F6, R2:F7)

Byte counts as reported by the reviser (worked out by hand):

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| R1:N1 | 249 | 0 |
| R1:N2 | 29 | 11 |
| R2:F4 | 330 | 1 |
| R2:F5 | 773 | 0 |
| R2:F6 | 93 | 0 |
| R2:F7 | 793 | 0 |

Notes from the reviser:

- The answer for a partial check list is a choice made in the plan: a Python repository that declares only a shell-script rule gets no Python checks.
- It did not check that the full test suite, lint and format check already pass on the unchanged branch.

## Fix map

```fixmap-v1
{"id": "R1:N1", "action": "applied", "reason": "A failed run of the Python checks now also prints the temporary instruction, on both the review-fix and merge-conflict paths, without changing how a Python repository is recognised."}
{"id": "R1:N2", "action": "applied", "reason": "The new conflict test now asserts the phrase \"Every mode, both tiers\" instead of the sync-check label that today's text already contains."}
{"id": "R2:F4", "action": "applied", "reason": "The last task's acceptance criteria now require the full test suite, lint, format check, sync check and a reading of the fixture test results on the finished change."}
{"id": "R2:F5", "action": "applied", "reason": "Task 4 now updates the pull request comment text and explains below the quoted rule what \"validated\" means outside the Python default."}
{"id": "R2:F6", "action": "applied", "reason": "An existing acceptance criterion now requires the status to be \"validated\" when no command applies, while the sync check stays judged in every mode."}
{"id": "R2:F7", "action": "applied", "reason": "The plan now says an empty list counts as no list and a list with any rule replaces the Python checks for every path."}
```
