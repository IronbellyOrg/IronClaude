#!/usr/bin/env bash
# Task 6 evidence: the two pytest runs and the by-hand settings run.
# Every command runs with HOME set to a new temporary folder; nothing touches the real home.
set -u -o pipefail
root=$(git rev-parse --show-toplevel)
cd "$root" || exit 1
art=.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/artifacts
export PYTHONDONTWRITEBYTECODE=1

{
  echo '$ uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest tests/cli/test_install_user_setup.py -q -p no:cacheprovider -rA'
  uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest tests/cli/test_install_user_setup.py -q -p no:cacheprovider -rA 2>&1
  echo "rc=$?"
} > "$art/t6-passing.log"

{
  echo '$ uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest tests/issue_watch/test_find_orca_parity.py tests/observe/test_adapter.py -q -p no:cacheprovider -rA'
  uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest tests/issue_watch/test_find_orca_parity.py tests/observe/test_adapter.py -q -p no:cacheprovider -rA 2>&1
  echo "rc=$?"
  echo '$ git diff -- src/superclaude/cli/issue_watch/launch.py'
  git diff -- src/superclaude/cli/issue_watch/launch.py
} > "$art/t6-parity.log"

T=$(mktemp -d)
mkdir -p "$T/.claude"
printf '%s\n' '{"enabledPlugins": {"understand-anything@understand-anything": false}}' > "$T/.claude/settings.json"
{
  echo "temporary home: $T"
  echo "settings file before the run ($T/.claude/settings.json):"
  cat "$T/.claude/settings.json"
  echo "\$ uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=\"$T\" python $art/t6_by_hand.py \"$T\""
  uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$T" python "$art/t6_by_hand.py" "$T" 2>&1
  echo "rc=$?"
} > "$art/t6-by-hand.log"

for f in t6-passing t6-parity t6-by-hand; do echo "== $f"; grep -n "passed\|failed\|error\|^rc=" "$art/$f.log" | tail -5; wc -l < "$art/$f.log"; done
cat "$art/t6-by-hand.log"
