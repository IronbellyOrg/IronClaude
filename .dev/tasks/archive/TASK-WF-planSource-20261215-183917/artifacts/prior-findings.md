# Revision 1 of the plan: an order from the owner, not a review finding

Source: the coordinator's message to this session on 2026-12-15 (the owner answered the DECISION NEEDED line of the previous report). The owner's words, verbatim:

"yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run"

The coordinator's request, as relayed (paraphrase of its words):
- Add to the plan TASK-WF-planSource-20261215-174847 a task, or extend the existing restart task, so that for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent, then starts the new agent inside the Run.
- Widen the closing rule in the worker contract (`src/superclaude/core/WORKER-CONTRACT.md`, near line 463) for exactly this case, with tests.
- Re-run the plan review on the changed tasks; fix cycle rules unchanged: at most 3 cycles, stop if a blocker returns twice. When the review passes, report and stop. No commit, no push.

What this revision changes in the plan (changed text only): the Goal and Constraints (the owner's answer is quoted), a new Task 15 (the restart close clause, with tests), the former Task 15 renumbered Task 16 (the guard sentence and two acceptance bullets replaced by the order handoff document, close, start), the former Task 16 renumbered Task 17 (the interface document and its owner check), and the `Depends on` lines of the renumbered tasks.

Blocking findings: none are being repaired; this is an owner-ordered change. The review that follows is scoped to the changed lines (new Task 15, Task 16, Task 17, the Goal and the Constraints).
