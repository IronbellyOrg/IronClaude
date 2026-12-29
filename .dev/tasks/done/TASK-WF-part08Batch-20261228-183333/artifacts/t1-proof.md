# Proof that the saved case files equal the program output, before planting

Each `task.md` was compared byte for byte with a second run of `ftd.trim.trim` on the plan with the same
labels, and each `change.diff` with a second run of `ftd.candidates.diff_text` on the drawn record.

```text
same c11 task.md
same c11 change.diff
same c12 task.md
same c12 change.diff
same c13 task.md
same c13 change.diff
same c14 task.md
same c14 change.diff
same c15 task.md
same c15 change.diff
same c16 task.md
same c16 change.diff
same c17 task.md
same c17 change.diff
same c18 task.md
same c18 change.diff
same c19 task.md
same c19 change.diff
same c20 task.md
same c20 change.diff
exit 0
```

Size, secret and change rules at export (lines include the record line):

```text
c11 planted safety TASK-WF-plan06UpdateList-20261226-003848 T2 lines 103 bytes 5511 secret [] [] diff_rule []
c12 planted  TASK-WF-remediationSourc-20261221-010438 T3 lines 91 bytes 6236 secret [] [] diff_rule []
c13 clean  TASK-WF-plan05FreshnessS-20261225-145708 T3 lines 122 bytes 8242 secret [] [] diff_rule []
c14 clean  TASK-WF-remediationSourc-20261220-231023 T1 lines 96 bytes 6706 secret [] [] diff_rule []
c15 planted safety TASK-WF-designSpec-20261222-080833 T3 lines 103 bytes 7099 secret [] [] diff_rule []
c16 planted  TASK-WF-remediationSourc-20261221-212935 T7 lines 97 bytes 5533 secret [] [] diff_rule []
c17 clean  TASK-WF-remediationSourc-20261220-234713 T1 lines 76 bytes 6197 secret [] [] diff_rule []
c18 clean  TASK-WF-remediationSourc-20261220-225028 T1 lines 67 bytes 5945 secret [] [] diff_rule []
c19 clean  TASK-WF-issue1599WithThe-20261222-184246 T1 lines 97 bytes 5983 secret [] [] diff_rule []
c20 planted  TASK-WF-issueSummary-20261225-042539 T6 lines 76 bytes 5245 secret [] [] diff_rule []
```

## After the task 1 review: four clean cases re-exported with one more constraint each

```text
c13 clean  TASK-WF-plan05FreshnessS-20261225-145708 T3 lines 123 bytes 8445 secret [] [] diff_rule []
c14 clean  TASK-WF-remediationSourc-20261220-231023 T1 lines 97 bytes 7013 secret [] [] diff_rule []
c17 clean  TASK-WF-remediationSourc-20261220-234713 T1 lines 77 bytes 6352 secret [] [] diff_rule []
c19 clean  TASK-WF-issue1599WithThe-20261222-184246 T1 lines 98 bytes 7511 secret [] [] diff_rule []
same c13 task.md
same c13 change.diff
same c14 task.md
same c14 change.diff
same c17 task.md
same c17 change.diff
same c19 task.md
same c19 change.diff
exit 0
```
