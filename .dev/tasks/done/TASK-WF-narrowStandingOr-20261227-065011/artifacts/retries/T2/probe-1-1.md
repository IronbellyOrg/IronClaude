183e2651adcbb675c179c6b2a863eb31d330a81a
family: sync-evidence
defect form: an acceptance criterion about a command's result has no saved evidence file.
command: grep -E -n -e 'exit code|result:' -- .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-065011/artifacts/t2-sync.md .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-065011/artifacts/t2-staged-2.md
before: neither file existed when the review ran.
coupled sites: none beyond the two evidence files.
after:
.dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-065011/artifacts/t2-sync.md records exit code 0, result pass (make sync-dev verify-sync).
.dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-065011/artifacts/t2-staged-2.md records exit code 0 and lists the six staged files outside .dev, none under the .claude folder.
note: written after the evidence files were produced.
