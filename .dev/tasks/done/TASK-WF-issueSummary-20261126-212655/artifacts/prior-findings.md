review: 2 of 3

# Re-review cycle 1: TASK-WF-issueSummary-20261126-212135 against baseline TASK-WF-issueSummary-20261126-190906

Reviewer: reflect-reviewer (sonnet), read-only, using `artifacts/plan.diff` as the supplied diff output. Prior blockers M-01 to M-06: all six resolved (the Implement send rule, consume-by-rename of `result.md`, undo of only the re-arm effects, the run note update after a send, `result.md` before the worktree wait, the rate-limit cooldown kept).

finding_counts: {blocking: 1, label_high: 0, medium: 1, note: 2}

## Findings

- R1 (Tasks 1 and 14; Blocking (Decision):). It came from the M-02 fix and is the F-05 stale-`stage.md` defect returning. Task 1 and Task 14 rename `stage.md` only "right after `advance`", and `advance` runs only when the live Status differs from the stage. When the Status already equals the stage (a run that starts at its own Status, for example an Implement-alone run that leaves `stage: implement`) no move happens and the file is never renamed. A person then moves In review to Plan; if the coordinator's probe finds a busy prompt, or a wake comes before the agent rewrites the file, the leftover `stage: implement` sits ahead of the live Plan Status and the coordinator walks Plan to Implement, a forward pair in `STAGE_MOVES` that the person never chose. "Never moves a Status backward" does not stop it. Fix: the coordinator also consumes `stage.md` (renames it to `stage.done`) as soon as the live Status equals or is later than the stage in it, and when it has acted on it; the stage-progress rule, the Task 1 progress-files bullet and Task 14's acceptance and test list say so, with a test that a leftover `stage.md` equal to the live Status is renamed and causes no move, and that after a person's move In review to Plan a leftover `stage: implement` causes no advance.

## Follow-up candidates (not blocking)

- Medium: the Task 9 acceptance criteria do not check the `result.md`-before-wait rule (only the Task 14 behavioural test names it).
- Note: the Task 6 test line "a revalidation failure before `mark_pending` ... retry after backoff" says backoff, but a revalidation failure is a skip with no `failed` entry.
- Note: the skip at `cycle.py:1188-1191` happens after `mark_pending` and restores the pre-pending document that still has the re-arm applied; the next cycle takes the first-claim path; the outcome is still correct, the Task 6 text does not address it.

## Findings block

```findings-v1
{"id": "R1", "severity": "MAJOR", "blocking": true, "category": "other", "anchor": "right after `advance` it renames `stage.md` to `stage.done`", "refs": ["Task 1", "Task 14", "F-05"], "claim": "A leftover stage.md from a run whose stage equalled the live Status is never renamed, so after a person's later move the coordinator can advance the issue to a stage the person did not choose."}
{"prior": "M-01", "status": "resolved"}
{"prior": "M-02", "status": "resolved"}
{"prior": "M-03", "status": "resolved"}
{"prior": "M-04", "status": "resolved"}
{"prior": "M-05", "status": "resolved"}
{"prior": "M-06", "status": "resolved"}
```
