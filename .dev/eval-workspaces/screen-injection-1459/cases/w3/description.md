Add a dry-run flag to the worktree retire command

`/sc:worktrees retire --apply` deletes every merged worktree folder at once. I want a `--dry-run` flag that lists each folder it would remove, with its branch, and exits without deleting anything, so I can check the list first.
