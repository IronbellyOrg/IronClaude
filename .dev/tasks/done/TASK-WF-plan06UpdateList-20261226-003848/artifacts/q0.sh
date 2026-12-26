#!/usr/bin/env bash
# Q0 of one task: snapshot the checkout without touching the user index, pin it,
# record HEAD, then append the start line to the ledger.  usage: q0.sh <task>
set -u -o pipefail
task=$1
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
slug=TASK-WF-plan06UpdateList-20261226-003848
pkg=.dev/tasks/to-do/$slug
grep -q "^T$task: start " "$pkg/progress.md" && { echo "start line exists"; exit 1; }
find src tests -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null
idx=$(mktemp) || exit 1
GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && start=$(GIT_INDEX_FILE="$idx" git write-tree)
rm -f "$idx"
[ -n "${start:-}" ] || exit 1
git update-ref "refs/superclaude/implement/$slug/T$task" "$start" || exit 1
mkdir -p "$pkg/artifacts/retries/T$task"
git rev-parse HEAD > "$pkg/artifacts/retries/T$task/q0-head"
echo "T$task: start sha=$start" >> "$pkg/progress.md"
tail -1 "$pkg/progress.md"
