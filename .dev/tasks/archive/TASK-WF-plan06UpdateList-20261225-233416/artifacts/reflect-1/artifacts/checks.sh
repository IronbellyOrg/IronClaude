#!/usr/bin/env bash
# Read-only checks of the plan's test filters and cited places (collection only, temporary home).
# usage: bash checks.sh   (from the checkout root)
set -u -o pipefail
T=tests/cli/test_update_command.py
co() { PYTHONDONTWRITEBYTECODE=1 uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest "$@" --collect-only -q -p no:cacheprovider 2>&1; }
echo "--- whole file:"; co $T | tail -1
echo "--- Task 2 filter:"; co $T -k "update or install_skill or wire" | tail -1
echo "--- Task 3 filter (list):"; co $T -k "list" | tail -6
echo "--- Task 4 filter (doctor or codegraph):"; co $T -k "doctor or codegraph" | tail -4
echo "--- Task 1 filter:"; co $T -k "list_does_not_wire" | tail -2
echo "--- unit install filter:"; co tests/unit/test_cli_install.py -k "list_installed_commands" | tail -3
echo "--- step wrapper count:"; grep -c "_run_step(" src/superclaude/cli/main.py
echo "--- direct calls:"; grep -n "= install_core_files(\|= install_commands(\|= install_agents(\|= install_all_skills(\|= wire_ccsession(\|= install_hooks(\|= install_templates(\|= install_user_setup(\|= install_skill_command(" src/superclaude/cli/main.py
echo "--- sys.path and __main__:"; grep -n "sys.path\|__main__\|sys\.\|Path(" src/superclaude/cli/main.py | head -30
echo "--- changelog head:"; sed -n 1,10p CHANGELOG.md | cut -c1-170
echo "--- cited files:"; ls tests/cli/test_coordinator_standing_branch.py
grep -n "superclaude.cli.main\|cli.main import\|cli import main" src/superclaude/cli/review/decide/eval/decide_arm.py src/superclaude/cli/coord_standing/branch.py src/superclaude/cli/review/handoff/engine.py src/superclaude/cli/swarm/commands.py | head
echo "--- main.py run by path:"; grep -rn "cli/main\.py" Makefile scripts src pyproject.toml 2>/dev/null | head
echo "--- click:"; uv run python -c "import click; print(click.__version__)"
echo "--- pyproject 60-68:"; sed -n 60,68p pyproject.toml
echo "--- test_install_failures 150-170:"; sed -n 150,170p tests/cli/test_install_failures.py
echo "--- test_cli_doctor 14-34, 225-240:"; sed -n 14,34p tests/unit/test_cli_doctor.py; sed -n 225,240p tests/unit/test_cli_doctor.py
echo "--- unit install 540-552:"; sed -n 540,552p tests/unit/test_cli_install.py
echo "--- install_skills 28-40, 52-62:"; sed -n 28,40p src/superclaude/cli/install_skills.py; sed -n 52,62p src/superclaude/cli/install_skills.py
echo "--- update test 480-545:"; sed -n 480,545p $T
