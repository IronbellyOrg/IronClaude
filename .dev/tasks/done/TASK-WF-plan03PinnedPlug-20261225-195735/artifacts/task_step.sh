#!/usr/bin/env bash
# Ledger steps of this package.
#   task_step.sh init                      write the ledger header and the PLAN pin, then start Task 1
#   task_step.sh close <done task> "<reviews, e.g. 1-1 2-1>" <one-line file> [<next task>]
set -u -o pipefail
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
slug=TASK-WF-plan03PinnedPlug-20261225-195735
pkg=.dev/tasks/to-do/$slug
ledger=$pkg/progress.md

start_task() {
  next=$1
  find src tests -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null
  idx=$(mktemp) || exit 1
  GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && start=$(GIT_INDEX_FILE="$idx" git write-tree)
  rm -f "$idx"
  [ -n "${start:-}" ] || exit 1
  git update-ref "refs/superclaude/implement/$slug/T$next" "$start" || exit 1
  mkdir -p "$pkg/artifacts/retries/T$next"
  git rev-parse HEAD > "$pkg/artifacts/retries/T$next/q0-head"
  echo "T$next: start sha=$start" >> "$ledger"
}

case "${1:-}" in
  init)
    [ -e "$ledger" ] && { echo "ledger exists"; exit 1; }
    p=$(sha256sum "$pkg/$slug.md" | cut -d' ' -f1)
    s=$(sha256sum "$pkg/source.md" | cut -d' ' -f1)
    printf '# implement ledger — source: ./%s.md — created: %s\n' "$slug" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > "$ledger"
    echo "PLAN: sha256=$p source_sha256=$s" >> "$ledger"
    start_task 1
    cat "$ledger"
    ;;
  close)
    task=$2 reviews=$3 line=$4 next=${5:-}
    p=$(sha256sum "$pkg/$slug.md" | cut -d' ' -f1)
    grep -q "^PLAN: sha256=$p " "$ledger" || { echo "E-PLAN-CHANGED"; exit 1; }
    [ "$(wc -l < "$line")" = 1 ] || { echo "expected one line in $line"; exit 1; }
    cat "$line" >> "$ledger" || exit 1
    git update-ref -d "refs/superclaude/implement/$slug/T$task"
    for r in $reviews; do git update-ref -d "refs/superclaude/implement/$slug/retry/T$task/r$r"; done
    [ -n "$next" ] && start_task "$next"
    tail -2 "$ledger" | cut -c1-70
    ;;
  *) echo "usage: task_step.sh init | close <task> <reviews> <line file> [<next>]"; exit 1 ;;
esac
