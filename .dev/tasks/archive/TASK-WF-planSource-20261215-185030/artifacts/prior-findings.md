# Revision 2 of the plan: the Medium findings M1 to M4 and the stale reference N1 of the review `re-review-2.md`

Order: the person's reply "yes, fix mediums" to the question whether to fix the four Medium findings (M1 to M4) and the stale Task 10 reference (N1) in one more plan revision before `/sc:implement`. The findings are in `.dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/re-review-2.md` (verdict PASS, no blocking finding). Only those five are repaired here; the other Notes of that review (N2, N3) and the older open Medium follow-ups listed in the plan contract stay open.

- M1: the Closure clause sentences "It never closes a terminal whose handle is unrecorded" and "it never takes a handle from a list filter" contradict condition (a) of the restart close clause unless the sentence added to the Closure clause bullet names the restart close clause as the exception to those two sentences.
- M2: the claim-session exclusion has no operational test; add that no handoff of the worktree that is not yet `settled` records the handle (condition (b)).
- M3: the handoff document is a snapshot of a log the running agent keeps writing; re-read the log's size and modified time just before the close and regenerate the document once if it grew; record any open question or permission prompt in the run note.
- M4: a failed or lost-reply `worker-start` after the close leaves the worktree without an agent; report once, keep and name the handoff document, settle by reading `worker-list`, no retry loop.
- N1: Task 10 still says "the coordinator rules (Task 15)"; the restart rules are Task 16.

No blocking finding is being repaired. The review that follows is scoped to the changed lines.
