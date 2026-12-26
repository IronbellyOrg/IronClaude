#!/usr/bin/env bash
# Save one reviewer's card from its session record.
# usage: bash save_card.sh <helper name, e.g. p05-rev1> <N> <persona> <class> <pinned model>
set -u -o pipefail
S="$HOME/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1766/9b74d46e-2b90-4ed9-b02b-b11d4678ea2f/subagents"
O=.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/artifacts/reflect-1
record=$(ls -t "$S"/agent-a"$1"-*.jsonl | head -1)
echo "record: $record"
uv run python "$O/artifacts/extract_card.py" "$record" "$O/reviewer-cards/reviewer-$2-card.yaml" "$3" "$4" "$5"
wc -l "$O/reviewer-cards/reviewer-$2-card.yaml"
