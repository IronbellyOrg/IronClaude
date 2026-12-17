#!/usr/bin/env bash
# This script only prints a notice and exits non-zero.
echo 'tools/archive-workspace.sh was replaced. Use one of these in IronClaude:'
echo '  /sc:worktrees archive <worktree> --as <label> --apply'
echo '  /sc:worktrees retire <worktree> --as <label> --apply'
exit 1
