## Saving a worktree

The script `scripts/worktree_cleanup.py` of IronClaude owns the save of a worktree into this repository. Run it through `/sc:worktrees`: `/sc:worktrees archive <worktree> --as <label> --apply` saves the worktree here, and `/sc:worktrees retire <worktree> --as <label> --apply` saves it and then removes it. The label after `--as` is one of `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>`. The old `tools/archive-workspace.sh` only prints this notice and exits with an error.
