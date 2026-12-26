#!/usr/bin/env bash
# The by-text checks of Task 2 (criteria 2 and 4), saved as t2-checks.log.
set -u -o pipefail
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
f=src/superclaude/cli/main.py
{
  echo "\$ grep -c \"_run_step(\" $f"
  grep -c "_run_step(" "$f"
  echo "\$ grep -n \"= install_core_files(\\|= install_commands(\\|= install_agents(\\|= install_all_skills(\\|= wire_ccsession(\\|= install_hooks(\\|= install_templates(\\|= install_user_setup(\\|= install_skill_command(\" $f"
  grep -n "= install_core_files(\|= install_commands(\|= install_agents(\|= install_all_skills(\|= wire_ccsession(\|= install_hooks(\|= install_templates(\|= install_user_setup(\|= install_skill_command(" "$f"
  echo "exit code of that grep: $? (1 means it printed nothing)"
  echo "\$ grep -n \"_run_step(\" $f"
  grep -n "_run_step(" "$f"
  echo "\$ git diff $1 -- $f"
  git diff "$1" -- "$f"
  echo "\$ uv run ruff check $f; uv run ruff format --check $f"
  uv run ruff check "$f" 2>&1
  uv run ruff format --check "$f" 2>&1
} > .dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t2-checks.log
cat -n .dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t2-checks.log
