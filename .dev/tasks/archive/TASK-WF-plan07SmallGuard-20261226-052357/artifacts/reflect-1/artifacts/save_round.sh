#!/usr/bin/env bash
# Save a debate helper's final reply from its session record into the debate folder.
# usage: bash save_round.sh <helper name, e.g. p07-adv-r1-v2> <output file name, e.g. round1-variant-2.md>
set -u -o pipefail
S="$HOME/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1766/9b74d46e-2b90-4ed9-b02b-b11d4678ea2f/subagents"
O=.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/artifacts/reflect-1
D=$O/adversarial/adversarial
record=$(ls "$S"/agent-a"$1"-*.jsonl | head -1)
uv run python "$O/artifacts/extract_card.py" "$record" - > "$D/$2.tmp"
head -1 "$D/$2.tmp"
tail -n +2 "$D/$2.tmp" > "$D/$2"
rm "$D/$2.tmp"
wc -l "$D/$2"
