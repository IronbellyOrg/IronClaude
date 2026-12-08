51666374995ad0641147592cb738f807340d4f84
family suite-baseline-unproven
defect form: a failing check is called unrelated without an evidence row of the baseline run
command: grep -n -F "origin/integration" .dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/t11-suite.log
before-output:
(no hit)
coupled sites: ./artifacts/t11-suite.log and the task notes file
family status-extra-path
defect form: a path outside the allowed groups is listed by git status
command: grep -n -F ".dev/reflect/" .dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/return-contract.yaml
before-output:
12:reflect_report_path: /home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/reflect/pre-issuesummary-20261201204005/REPORT.md
coupled sites: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/return-contract.yaml reflect_report_path
after:
.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/t11-failures.log:12:## scratch copy of HEAD (the same commit as origin/integration, without the changes of issue 921)
.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/retries/T11/notes.md:2:A2 r2-1 F2.1 note .dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/t11-failures.log:1 ac=T11.AC2 n
11:reflect_status: partial
12:reflect_report_path: ./artifacts/reflect-pre/REPORT.md
14:  - "reflect M1 (Medium): the last two Done-when items (staged-file list, pull request through /sc:pr-submit --monitor 3) have no task; the launch prompt carries them"
15:  - "reflect M2 (Medium): Tasks 2 and 3 leave tests/skills/test_issue_protocol.py red until Task 4 lands"
