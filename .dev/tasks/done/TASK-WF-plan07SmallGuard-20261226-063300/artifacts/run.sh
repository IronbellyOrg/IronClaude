#!/usr/bin/env bash
# Run one pytest command with a temporary home, with the one left-out test deselected,
# and save a Markdown summary of it as evidence.
# usage: run.sh <summary name>.md <pytest arguments...>
set -u -o pipefail
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
slug=TASK-WF-plan07SmallGuard-20261226-063300
out=".dev/tasks/to-do/$slug/artifacts/$1"
shift
[ -e "$out" ] && { echo "summary exists: $out"; exit 1; }
home=$(mktemp -d)
PYTHONDONTWRITEBYTECODE=1 uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$home" \
  superclaude evidence capture --kind pytest --out "$out" --owner "$slug" -- \
  pytest "$@" -p no:cacheprovider \
  --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
rc=$?
rm -rf "$home"
find src tests -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null
echo "capture exit=$rc"
cat "$out"
