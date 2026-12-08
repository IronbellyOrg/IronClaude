943f9a36028c271165d78c2768dfabad9a8ebf9d

## Family staging-evidence (covers F1.1 of review r1-1)

- Defect form: a final-state record that claims or must show ".dev/tasks is staged" has no line that shows the staging state of untracked package files.
- Search command: grep -n -F ".dev/tasks is staged" .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-232448/artifacts/local-checks.md .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-232448/artifacts/t2-final-state.log
- before-output: (no hit)
- Coupled sites: the "Final state checks" section of local-checks.md, which must cite the check; the t2-final-state.log file, which must show `git status --porcelain -- .dev/tasks` with no untracked (`??`) and no unstaged-modified (` M`) entry; the ledger progress.md, which is rewritten by every run step and must be staged again after its last line is written.
