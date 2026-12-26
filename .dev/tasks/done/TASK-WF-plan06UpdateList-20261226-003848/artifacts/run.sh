#!/usr/bin/env bash
# Run one pytest command with a temporary home and save its output as evidence.
# usage: run.sh <log name> <pytest arguments...>   (append with LOG_APPEND=1)
set -u -o pipefail
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
log=".dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/$1"
shift
home=$(mktemp -d)
{
  echo "\$ uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=<temporary folder> pytest $* -p no:cacheprovider"
  PYTHONDONTWRITEBYTECODE=1 uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$home" pytest "$@" -p no:cacheprovider 2>&1
  echo "rc=$?"
} > "$log.tmp"
if [ "${LOG_APPEND:-0}" = 1 ]; then cat "$log.tmp" >> "$log"; else cat "$log.tmp" > "$log"; fi
rm -f "$log.tmp"
rm -rf "$home"
tail -25 "$log"
