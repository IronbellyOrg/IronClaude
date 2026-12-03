faa8e6012b5940f1c4767893828f540dc14dd2a9
family: gate-log-format
defect form: a gate log holds a filtered summary where the task asked for a command's literal output
command: grep -n -e "stat" -- .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
before: 
coupled sites: g-a.log holds the literal command output already; pr-body-notes.md quotes the G-A result only
after: filled in after the fix
after: 26:== git diff --stat origin/integration (literal output, tracked and staged files)
