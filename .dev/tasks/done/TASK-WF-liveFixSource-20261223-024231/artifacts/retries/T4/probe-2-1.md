fd29f252075375a9c817605957d8858d861a3f69
family: stale-failure-record
defect form: a recorded failing run that describes an earlier version of the test
command: grep -n -F "live_worktree" .dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md
before: .dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t4-fails-without.md:9 ("and the live_worktree reason is not set")
coupled sites: none outside that line; t4-checks.log is regenerated after each change
after: line 9 rewritten from the repeated run; no claim about the live_worktree reason remains: 0 match(es)
