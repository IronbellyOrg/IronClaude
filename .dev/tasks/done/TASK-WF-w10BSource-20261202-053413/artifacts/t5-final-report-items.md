# Items for the final report of this run (not part of docs/designs/issue-watcher-live-test.md)

Issue text of 818 that still conflicts with the owner's decision of 2026-12-01 (drop the second-approver gate: no block, no flag). Item 3 is the corrected version of the source's item 3.

1. "What to build" says to block a second approver until per-actor permission checks exist. The owner dropped the gate, so nothing blocks.
2. "Done when" says adding a second approver is refused or flagged until a check exists. The owner dropped it: no refusal and no flag.
3. "Research and debate results" quotes the runbook sentence "Do not add a second approver before FU-6." That sentence is no longer in docs/designs/issue-watcher-setup.md: a case-insensitive grep for "second approver" and "second-approver" in that file finds nothing.
4. "Watch out" says the plan keeps the approver list, so a second approver stays possible, and treats that as a problem to block. That framing is outdated.
5. "Done when" says "the S17 record names the observed permission mode" and "state it in the go/no-go record". The S17 record does not exist; the real place is docs/designs/issue-watcher-live-test.md (runbook section 14.1.2).
6. "What to build" says to read the mode of "the session the poll launches during the live test". The live test must not run a poll launch (runbook section 14.1), so the poll row stays unobserved until the first real poll cycle.

Request to the coordinator: ask the owner to amend items 1, 2, 5 and 6 on issue 818, or to record in chat that the second-approver half is dropped, which the issue's own "Done when" allows.
