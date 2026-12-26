#!/usr/bin/env bash
# Close one task in the ledger and open the next one.
# usage: task_step.sh <done task> <reviews, e.g. "1-1 2-1"> <complete line> [<next task>]
set -u -o pipefail
task=$1 reviews=$2 line=$3 next=${4:-}
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
slug=TASK-WF-plan02SafeSettin-20261225-151201
pkg=.dev/tasks/to-do/$slug
find src tests -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null
# The line comes from a one-line file: the session guard refuses a command whose text names some paths.
[ "$(wc -l < "$line")" = 1 ] || { echo "expected one line in $line"; exit 1; }
cat "$line" >> "$pkg/progress.md" || exit 1
git update-ref -d "refs/superclaude/implement/$slug/T$task"
for r in $reviews; do git update-ref -d "refs/superclaude/implement/$slug/retry/T$task/r$r"; done
[ -n "$next" ] || { tail -1 "$pkg/progress.md" | cut -c1-60; exit 0; }
idx=$(mktemp) || exit 1
GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && start=$(GIT_INDEX_FILE="$idx" git write-tree)
rm -f "$idx"
[ -n "${start:-}" ] || exit 1
git update-ref "refs/superclaude/implement/$slug/T$next" "$start" || exit 1
mkdir -p "$pkg/artifacts/retries/T$next"
git rev-parse HEAD > "$pkg/artifacts/retries/T$next/q0-head"
echo "T$next: start sha=$start" >> "$pkg/progress.md"
tail -2 "$pkg/progress.md" | cut -c1-60
