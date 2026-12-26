4c99b392645b69dafb0ddcc1e63eb499ea208c2c

# Family probe for review r1-1 of T4

## family wrong-log-line (F1.1)

- Defect form: a record cites a line number of a saved log, and that line does not hold the quoted text.
- Search: `grep -n -o -E 'log lines? [0-9]+( and [0-9]+)?|lines [0-9]+ and [0-9]+' .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-full-run.md .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-inventory.md`
- before:
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-full-run.md:7:log line 920
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-full-run.md:15:log lines 802 and 803
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-inventory.md:14:lines 11 and 261
- Coupled sites: none outside the two records. Checked each hit against its log: full-run log lines 802 and 803 hold the two quoted message lines (correct); line 920 holds the FAILED line, the summary is line 921 (wrong); t4-sync.log lines 11 and 261 hold rc=0 (correct).
- after:
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-full-run.md:7:log line 921
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-full-run.md:15:log lines 802 and 803
  .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-inventory.md:14:lines 11 and 261
