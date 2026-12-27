# Outside review: two points the coordinator ordered fixed before the build

## In plain words

Background: the coordinator ordered findings F4 and F5 of the last re-review fixed (message msg_c9ed8ba9ae5d).
What each answer does: No answer needed.
Risks: without repair the sender could interrupt a session and never press Enter, or never act on a session with one dead helper log.

- Reviewer: the coordinator, who graded both as required before the build. Text recorded by the worker.
- Plan: .dev/tasks/to-do/TASK-WF-planInput4-20261227-070116/TASK-WF-planInput4-20261227-070116.md
- Verdict: FAIL.

## Findings

| Id | Grade | Where | Finding |
|---|---|---|---|
| F4 | Blocking (Decision) | Task 2 (observation O4 and the paragraph "Decide from the run") | Task 2 never observes what the display read shows for the typed, unsent resume line. It must observe it; when it cannot be observed, or does not show the line, the job must not interrupt in the two-step way (text first, Enter after). |
| F5 | Blocking (Decision) | Rule P7 in Constraints, check A of Task 5 and its test, the contract text of Task 8 and the limit in Task 9 | One old helper log ending in a tool call without a result blocks its parent session for good. It must not: the block has to end with time or with other evidence that the helper is gone. |
