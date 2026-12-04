1984d4a5fd7c8fd8a13b922759b416f16685966d
family: overstated-rules
defect form: documentation says that under --as the other rules still apply, or that a worktree is removed only when all eight rules hold, without saying that under a reason rule 3 is replaced by a local-commit count and rule 5 accepts tracked edits.
command: grep -n -F -e 'other rules' -e 'all eight rules' -e 'all of these hold' -- src/superclaude/commands/worktrees.md docs/user-guide/commands.md
coupled sites: the opening paragraph of src/superclaude/commands/worktrees.md (line 15), the eight rules paragraph of docs/user-guide/commands.md (around line 657), the --as option rows of both files, and the pinned tests in tests/commands/test_worktrees_command.py that quote these sentences.
