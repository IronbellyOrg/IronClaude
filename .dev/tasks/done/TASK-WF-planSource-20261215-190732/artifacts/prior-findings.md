# Revision 3 of the plan: the findings F1 to F4 of the review `re-review-3.md`

Order: the person's reply "One more plan revision and then implement" to the question whether to make one more plan revision for the review's three new Medium findings (F1 to F3) and the F4 wording note, or to implement the plan as it stands. The findings are in `.dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/re-review-3.md` (verdict PASS, no blocking finding). Only those four are repaired here; the notes N2 and N3 and the older open Medium follow-ups listed in the plan contract stay open.

- F1: the document is regenerated only once before the close, so it can still miss the log's tail; record the second read's size and modified time in the run note, close after the single regeneration even if the log grew again, and say in the run note that the document may miss the tail.
- F2: condition (b) matches a claim session by its recorded handle only; a not-yet-settled handoff of the worktree whose claim handle is missing or recorded as unknown (`claim-handle-unknown`) might be the very session, so nothing is closed and the coordinator reports.
- F3: write "never starts again for an uncertain start" (the contract rule at WORKER-CONTRACT.md:446 and :458) instead of "never retries in a loop".
- F4: the acceptance for the Closure clause exception says the test pins the exception wording.

No blocking finding is being repaired. The review that follows is scoped to the changed lines.
