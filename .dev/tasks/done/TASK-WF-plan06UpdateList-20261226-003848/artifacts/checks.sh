#!/usr/bin/env bash
# Text checks of one task, saved as artifacts/t<task>-checks.log.
# usage: checks.sh <task> <start sha> <file to lint>... ; extra greps per task below.
set -u -o pipefail
task=$1 start=$2
shift 2
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
log=.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t$task-checks.log
{
  echo "\$ git diff --stat $start -- src tests CHANGELOG.md"
  git diff --stat "$start" -- src tests CHANGELOG.md
  echo "\$ git diff $start -- src CHANGELOG.md"
  git diff "$start" -- src CHANGELOG.md
  echo "\$ git diff -- src/superclaude/cli/install_skills.py tests/unit/test_cli_install.py tests/cli/test_install_failures.py (vs HEAD)"
  git diff -- src/superclaude/cli/install_skills.py tests/unit/test_cli_install.py tests/cli/test_install_failures.py
  echo "end of that diff (nothing between the two lines means no change)"
  echo "\$ grep -n \"sys.path\" src/superclaude/cli/main.py"
  grep -n "sys.path" src/superclaude/cli/main.py
  echo "exit code of that grep: $? (1 means it printed nothing)"
  if [ "$#" -gt 0 ]; then
    echo "\$ uv run ruff check $*; uv run ruff format --check $*"
    uv run ruff check "$@"
    uv run ruff format --check "$@"
  fi
} > "$log" 2>&1
cat -n "$log"
