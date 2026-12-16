f718c22af19f64e29e1f54d0045cdcde874ec060
family diffcheck-scope: a file the branch adds or changes under .dev/tasks holds trailing whitespace or a blank line at the end of the file, so `git diff --check` of the whole branch is not clean even though the handoff folder is.
command: git diff --check origin/integration...HEAD (run from the worktree; the output lines that start with .dev are the findings)
before: 79 findings in 17 files (all trailing whitespace except one blank line at the end of round25-fault-finder.md), the same files as F1.1
coupled sites: the staged but not yet committed files of this task (t15-commands.log, t15-pr-body.md) are checked with `git diff --check --cached`; no other path outside .dev/tasks and .dev/iterations is in the branch
