#!/usr/bin/env bash
# Pin the tree a per-task review reads, then assemble its saved prompt and brief.
# usage: review_prep.sh <task> <start sha> <brief first> <brief last> <ac first> <ac last> <k>-<j>
set -u -o pipefail
task=$1 start=$2 round=$7
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
slug=TASK-WF-plan02SafeSettin-20261225-151201
art=.dev/tasks/to-do/$slug/artifacts
find src tests -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null
idx=$(mktemp) || exit 1
GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && tree=$(GIT_INDEX_FILE="$idx" git write-tree)
rm -f "$idx"
[ -n "${tree:-}" ] || exit 1
git update-ref "refs/superclaude/implement/$slug/retry/T$task/r$round" "$tree" || exit 1
echo "reviewed tree: $tree"
mkdir -p "$art/retries/T$task" "$art/review-briefs"
uv run --no-project python "$art/build_prompt.py" "$task" "$start" "$3" "$4" "$5" "$6" \
  "$art/review-slots/T$task.txt" "$art/retries/T$task/prompt-$round.md" || exit 1
tail -n +2 "$art/retries/T$task/prompt-$round.md" > "$art/review-briefs/T$task-r$round.md"
git diff --stat "$start" -- src tests docs CHANGELOG.md Makefile
