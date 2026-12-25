#!/usr/bin/env bash
# Wait until a reviewer subagent's session record has been quiet for 75 seconds, then print its reply.
# usage: wait_review.sh <agent name>
set -u
records=/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1766/9b74d46e-2b90-4ed9-b02b-b11d4678ea2f/subagents
root=$(git rev-parse --show-toplevel) || exit 1
sleep 40
record=$(ls -t "$records"/agent-a"$1"-*.jsonl 2>/dev/null | head -1)
[ -n "$record" ] || { echo "no record for $1"; exit 1; }
idle=0
for _ in $(seq 1 52); do
  idle=$(( $(date +%s) - $(stat -c %Y "$record") ))
  [ "$idle" -ge 75 ] && break
  sleep 10
done
echo "idle=$idle"
uv run --no-project python "$root/.dev/tasks/archive/TASK-WF-plan02SafeSettin-20261225-140426/artifacts/reflect-1/artifacts/extract_card.py" "$record" -
