#!/usr/bin/env bash
# Wait until a helper's session record has been quiet for 100 seconds, then print its last reply.
# usage: wait_review.sh <helper name>
set -u -o pipefail
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
d="$HOME/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1766/9b74d46e-2b90-4ed9-b02b-b11d4678ea2f/subagents"
sleep 30
R=
for _ in $(seq 1 100); do
  R=$(ls -t "$d"/agent-a"$1"-*.jsonl 2>/dev/null | head -1)
  if [ -n "$R" ]; then
    age=$(( $(date +%s) - $(stat -c %Y "$R") ))
    [ "$age" -ge 100 ] && break
  fi
  sleep 5
done
uv run python .dev/tasks/archive/TASK-WF-plan07SmallGuard-20261226-052357/artifacts/reflect-1/artifacts/extract_card.py "$R" -
