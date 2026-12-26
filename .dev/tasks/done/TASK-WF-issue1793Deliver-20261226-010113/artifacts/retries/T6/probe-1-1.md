14961bcfe416a76a94ad5f5015053015bd2306fb

# Family probe for review r1-1 of T6

## family cited-line-recheck (F1.1)

- Defect form: the record states when, in which order or with which tool a check was made, and the run did it otherwise.
- Search: `grep -n -o -E 'read again[^.]*|checked again[^,]*|after all four[^.]*|before the run (and again after it|with[^:]*)|State after the run \([^)]*\)|line 14 in run 1, line 15 in run 2|Run 1: [^)]*' .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md`
- before:
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:31:before the run and again after it
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:72:after all four findings files existed
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:72:read again in its numbered copy (`0006
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:106:line 14 in run 1, line 15 in run 2
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:153:read again in its numbered copy in Wave 3
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:163:State after the run (2026-12-26T07:57:59Z)
- Coupled sites: none outside the record (the run's own `audit.log` is left as the run wrote it; the record now says so). Each hit checked against what the lead did: line 72 was false for the 8 findings on the test file (F1.1); line 153 said "every excerpt" where only the chunk 01 excerpts are meant; line 31 named the Grep tool for a search that was a shell grep before the run (F1.2); line 163 gave one time for three checks made between 07:57:59 and about 08:00 (F1.2); line 106 gave one line number per log where the pull request and the head commit are on different lines (F1.3). The missing check itself was made up: the 8 excerpts were checked in `0010.txt` at 08:06.
- after:
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:31:before the run with a shell `grep -c` (07
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:72:read again in Wave 3, after all four findings files existed
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:72:read again in Wave 3: that copy was last read in full during the lead's chunk 02 pass, before `findings-02
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:72:checked again after the run
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:106:Run 1: `slug: pr-1723` on line 3, `head_commit` on line 14. Run 2: the pull request on lines 3 and 14, `head_commit` on line 15
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:153:read again in its numbered copy (`0006
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:164:State after the run (2026-12-26, 07:57:59Z to 08:00Z)
