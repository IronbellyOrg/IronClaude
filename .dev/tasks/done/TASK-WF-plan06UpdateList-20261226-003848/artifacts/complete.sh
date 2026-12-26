#!/usr/bin/env bash
# Close one task: append its prepared ledger line, then delete its Q0 pin and
# reviewed-tree refs.  usage: complete.sh <task>
set -u -o pipefail
task=$1
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
slug=TASK-WF-plan06UpdateList-20261226-003848
pkg=.dev/tasks/to-do/$slug
line="$pkg/artifacts/ledger-lines/T$task.txt"
grep -q "^T$task: complete " "$pkg/progress.md" && { echo "complete line exists"; exit 1; }
[ "$(wc -l < "$line")" = 1 ] || { echo "ledger line file must hold one line"; exit 1; }
cat "$line" >> "$pkg/progress.md"
git update-ref -d "refs/superclaude/implement/$slug/T$task"
git for-each-ref --format='%(refname)' "refs/superclaude/implement/$slug/retry/T$task/" | while read -r ref; do
  git update-ref -d "$ref"
done
tail -2 "$pkg/progress.md" | cut -c1-200
git for-each-ref "refs/superclaude/implement/$slug/"
