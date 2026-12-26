#!/usr/bin/env bash
# Save a reviewer's final reply from its session record as a reviewer card.
# usage: bash save_card.sh <helper name> <reviewer number> <persona> <class> <pinned model>
set -u -o pipefail
S="$HOME/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1766/9b74d46e-2b90-4ed9-b02b-b11d4678ea2f/subagents"
O=.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/artifacts/reflect-1
record=$(ls "$S"/agent-a"$1"-*.jsonl | head -1)
uv run python "$O/artifacts/extract_card.py" "$record" "$O/reviewer-cards/reviewer-$2-card.yaml" "$3" "$4" "$5"
wc -l "$O/reviewer-cards/reviewer-$2-card.yaml"
