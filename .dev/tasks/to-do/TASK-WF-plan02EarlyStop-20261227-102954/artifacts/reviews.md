# Build reviews, part 02

Coordinator allowed Sonnet 5.6 review helpers: one per task and one at the end (msg_360a14dae53a). Each ran once. Faults were repaired and tested; the repairs were not reviewed again.

| Review | Result | Repaired |
|---|---|---|
| Task 1 (events) | fail, 1 blocking | Codex "running" markers have null findings and were never read; starts and answers now recorded per turn |
| Task 2 (replay) | fail, 4 findings | late request counted as started; Codex activity window; CI comparison note; red record (t1-red.md covers both test files) |
| Task 3 (count) | 3 blocking, 2 minor | old result.md survived; commits GitHub lost not listed; 24 hour check order; empty input; merged-first unit |
| End | issues, 4 findings | late-asked reviews unanswered at ready; late Codex answer moved the wait; dropped commits tallied; information numbers printed |

The coordinator asked for one more check of the repairs before the census (msg_64668d8ade1b). It found 2 blocking faults, now repaired and tested (91 passed), not reviewed again: a late second request erased a review answered in time; one early answer hid a later request. The sample replay gave 0 before and after (`raw/sample-out/count-before-fix.json`).

Open, not repaired:
- A commit counts when Codex's code review is unanswered and the late Medium thread comes from its security review (plan.md does not settle it).
- A count.json over 1000 lines is only reported; keeping it out of git is done by hand.

Departures:
- The new scripts were run on the three saved probe pull requests before their hashes were recorded, against the coordinator's condition. No count was written and no code changed because of it.
- The ledger holds no `complete` lines: they need a re-review after repair, which was not allowed.
