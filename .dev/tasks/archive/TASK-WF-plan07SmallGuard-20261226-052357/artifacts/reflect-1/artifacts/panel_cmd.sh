#!/usr/bin/env bash
# Run one review-panel command of the installed CLI for this review run.
# usage: panel_cmd.sh attempts <stage> <completion>   record both reviewers' attempts, then advance the stage
#        panel_cmd.sh advance <stage> [more arguments]
#        panel_cmd.sh cluster [more arguments]
#        panel_cmd.sh citations
set -u -o pipefail
P=.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357
O=$P/artifacts/reflect-1
SNAP=$O/artifacts/input-snapshot.yaml
case "$1" in
  attempts)
    for r in t5a-1 t5b-1; do
      uv run superclaude review manifest advance --out "$O" --stage "$2" --reviewer-id "$r" --attempt-id 1 --completion "$3" || exit 1
    done
    uv run superclaude review manifest advance --out "$O" --stage "$2" ;;
  advance) shift; uv run superclaude review manifest advance --out "$O" --stage "$@" ;;
  cluster) shift; uv run superclaude review cluster "$O/panel/cards" --snapshot "$SNAP" --out "$O" "$@" ;;
  citations) uv run superclaude review verify-citations --cards "$O/panel/cards" --snapshot "$SNAP" --root . --out "$O" ;;
  *) echo "unknown: $1"; exit 2 ;;
esac
