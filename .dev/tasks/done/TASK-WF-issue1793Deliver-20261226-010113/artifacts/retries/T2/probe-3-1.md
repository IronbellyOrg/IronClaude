ebef222d4cea271114f2f690e0b078108b3605ed

# Family probe for review r3-1 of T2

## family brief-inputs (F3.1)

- Defect form: a sentence says what the briefs of the second-reviewer runs held or added, while the saved spawn calls in the session log show otherwise.
- Search: `grep -n -i -E 'each brief|brief of the second chunk 02' .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-step-table.md .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md`
- before:
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-step-table.md:51:| W2.5b | 248-257 | The brief passes the listed inputs and the codegraph run state, and no lead finding | each b
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md:119:12. Line 209, 02:42:54 and 02:43:37: `inputs/files.txt` was first written with one wrong word from memory and c
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md:127:20. Against the retry brief, not against a skill line: the `SEARCH` lines were written to `audit.log` after eac
- Coupled sites: the numbered list of departures in `.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md` (a new item for the shortened body, and the last clause of item 20). Outside the touched files: `.dev/reviews/pr-1723-20261226023526/audit.log` and `REVIEW.md` hold no sentence about the brief inputs (search for the word brief: no hit that states them), and they are outputs of the run, so they are not edited.
- after:
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md:119:12. Line 209, 02:42:54 and 02:43:37: `inputs/files.txt` was first written with one wrong word from memory and c
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md:128:21. Line 248, 02:55:34 and 02:55:44: in the briefs of the first two second-reviewer runs `target_summary` held 
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-step-table.md:51:| W2.5b | 248-257 | The brief passes the listed inputs and the codegraph run state, and no lead finding | each b
  (step table line 51 now marks the shortened body as a departure; record item 20 no longer speaks of the brief, and the new item 21 holds it)
