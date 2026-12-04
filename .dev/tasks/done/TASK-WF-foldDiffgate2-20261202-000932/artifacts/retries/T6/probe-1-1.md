c357fd80502f7d4650e7f39650dbde81b3f704e1
family=hash-half-exit-status
defect form: a half of the scope check prints no exit status of the command whose output it filters
search command: grep -n -e 'hash-exit' -e 'find-exit' -e 'META package-hashes' .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log
before-output:
7:META package-hashes=28 findings-hashes=44 printed: [d144aa097ea1558515848cc44efe6837f9f47e42db20a84fcccc68328fbaa4e1]
17:META package-hashes=27 findings-hashes=44 printed: []
coupled sites: the tracked half and the untracked half print git-exit; the log is written by /tmp/impl877/t6_scope.sh
family=unstaged-package-file
defect form: a file under the package exists untracked after the staging step
search command: git ls-files --others --exclude-standard -- .dev/tasks
before-output:
.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/retries/T6/notes.md
.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/retries/T6/probe-1-1.md
.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/retries/T6/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/retries/T6/review-1.md
.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-handoff.log
coupled sites: every log written after the staging step (t6-handoff.log), the ledger progress.md
