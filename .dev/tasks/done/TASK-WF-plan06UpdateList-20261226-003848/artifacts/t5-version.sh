#!/usr/bin/env bash
# By-hand check of the source's acceptance check 1: the version command, run from
# a folder outside the checkout with a temporary home.  Writes t5-version.log.
set -u -o pipefail
root=$(git rev-parse --show-toplevel) || exit 1
log="$root/.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t5-version.log"
work=$(mktemp -d) || exit 1
home=$(mktemp -d) || exit 1
cd "$work" || exit 1
{
  echo "working folder: $work (made with mktemp -d, outside the checkout $root)"
  echo "\$ PYTHONDONTWRITEBYTECODE=1 uv run --project $root env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=<temporary folder> superclaude --version"
  PYTHONDONTWRITEBYTECODE=1 uv run --project "$root" env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$home" superclaude --version 2>&1
  echo "exit code: $?"
} > "$log"
cd / || exit 1
rm -rf "$work" "$home"
cat -n "$log"
