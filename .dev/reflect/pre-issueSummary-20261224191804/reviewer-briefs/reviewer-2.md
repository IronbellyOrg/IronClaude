## T1 card excerpt

## Findings

- T1-1 (Decision): item 5 excludes a worker that waits for its own helpers. Task 3 detects only Claude background agents and jobs. A worker that started Orca helper workers (`worker-start`) and ended its turn to wait for their mail has nothing pending in its transcript, so Task 4 would show it as live but silent.
- T1-2 (Medium): Task 1 drops the rows of dead workers of an idle Run. The change watcher will report them gone once, and sessions of left-out workers whose worktree still exists become unjoined transcript rows. Task 1 states neither effect for the watcher.
- T1-3 (Missing): no task carries the closing-note sentence of INF-005. It belongs in the pull request body; the plan should say so.
- T1-4 (Note): no task names docs/developer-guide/sweep-engine.md; check it for a sentence that the idle rule changes.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-24T19:11:25Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1699 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1699

Plan under review: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-191125/TASK-WF-issueSummary-20261224-191125.md
Source (spec): .dev/tasks/to-do/TASK-WF-issueSummary-20261224-191125/source.md

Audit the coverage matrix AGAINST the spec body (source.md, lines 1-83): surface any requirement-bearing span absent from the matrix, and any acceptance criterion in the plan that cannot be checked or would pass without the change.
- tests/sweep/test_classify.py (test_which_settled_rows_are_silent, about line 3482)
- tests/observe/test_sweepfile.py:326-369
- src/superclaude/cli/sweep/report.py:206-219, 355-373
- src/superclaude/cli/sweep/classify.py:120-139, 1094-1099
- src/superclaude/cli/coord_watch/observation.py:276-298, 371-399

## Coverage slice

## Coverage

parsed 5 (REQ-1699001..005), all mapped to Tasks 4, 5, 6, 9, 7. coverage_pct 1.0.

## Inferred requirements (Pass 2)

| id | quote (source.md line) | match |
|----|------------------------|-------|
| INF-001 | "Order: do item 7 first." (:68) | Task 1 + Constraints |
| INF-002 | item 7 acceptance, limit held, coordinator Run and transcripts read, live worker listed (:72) | Task 1 |
| INF-003 | item 8, a stopped Dispatch counts as ended (:76) | Task 2 |
| INF-004 | item 5, show a turn-ended worker as waiting sooner, not one waiting for its own jobs or helpers (:80) | Tasks 3, 4 |
| INF-005 | item 5, "the closing note says plainly that a settled worker with no reply after the close stays could not determine" (:80) | none |
| INF-006 | item 3, mark as historical (:81) | Task 9 |
| INF-007 | item 2 test in test_pending.py (:82) | Task 6 |
| INF-008 | "Correct the inbox comment" (:46) | Task 8 |
| INF-009 | "Watch docs/developer-guide/sweep-engine.md" (:83) | none |

coverage_pct_union 12/14 = 0.857. coverage_degraded: parsed-sparse (inferred 9 > parsed 5).

