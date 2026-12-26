#!/usr/bin/env bash
# Wait until a reviewer's saved transcript is quiet, then print its last reply.
# usage: wait_reply.sh <agent id> <out file>
set -u
t=/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1775/957c1dca-0bca-4da8-9ad9-329e16c91a34/subagents/agent-$1.jsonl
until [ -f "$t" ] && [ $(($(date +%s) - $(stat -c %Y "$t"))) -ge 75 ]; do sleep 10; done
cd /home/coder/workspaces/worktrees/IronClaude/issue-1775 || exit 1
uv run --no-project python .dev/reflect/pre-plan03GuardTextG-20261226112100/artifacts/extract_raw.py "$t" "$2" >/dev/null
cat "$2"
