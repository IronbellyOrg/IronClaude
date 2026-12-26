98b16510b8daac5a5f21777d06792715964c6d76

# Family probe for review r1-1 of T7

## family grep-results-missing (F1.1)

- Defect form: a project-copy fact that the plan tells the record to hold (the four sha256 values, the two marker lines, the two searches with no match) is absent from the record.
- Search: `grep -n -o -E 'no match|sha256|Marker lines[^:]*|MCP Integration|PR base branch' .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md`
- before:
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:9:sha256
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:16:Marker lines that only the cut texts have
- Coupled sites: none outside the record. The sha256 values and the marker lines were present; both searches were absent. The searches were made with the Grep tool at 08:38 UTC on the two project copies (count 0 each), and the two sha256 values of the project copies were taken again at 08:38:56Z and are unchanged. The record now says that the searches were made after the three runs and not before run 1. One more sentence was added under departure 1 for the note F1.2 (the project copies were not read again for run 3, as the reviewer found).
- after:
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:9:sha256
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:16:Marker lines that only the cut texts have
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:21:no match
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:21:sha256
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:23:MCP Integration
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:23:no match
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:24:PR base branch
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:24:no match
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md:127:sha256
