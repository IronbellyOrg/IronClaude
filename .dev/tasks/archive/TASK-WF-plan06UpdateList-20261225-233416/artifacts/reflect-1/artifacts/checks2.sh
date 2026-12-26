#!/usr/bin/env bash
# Read-only checks, part 2: what loading the command line does to the import path today, and what the list mode starts.
# usage: bash checks2.sh   (from the checkout root)
set -u -o pipefail
echo "--- import path after loading the command line (temporary home):"
PYTHONDONTWRITEBYTECODE=1 uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" python -c '
import sys
before = list(sys.path)
import superclaude.cli.main
after = list(sys.path)
print("equal:", after == before)
print("added:", [p for p in after if p not in before], "len before/after:", len(before), len(after))
print("only one front insert:", after[1:] == before, "front:", after[0])
'
echo "--- sys.path writes under src/superclaude:"; grep -rn "sys\.path\.\(insert\|append\)" src/superclaude | head -20
echo "--- inspect_binary:"; grep -n "def inspect_binary" -A 30 src/superclaude/cli/install_codegraph.py | head -50
echo "--- codegraph_ready / ready_now:"; grep -n "def codegraph_ready\b\|def codegraph_ready(" -A 25 src/superclaude/cli/install_mcp.py | head -45
grep -n "def _codegraph_ready_now" -A 12 src/superclaude/cli/install_retired_mcp.py
echo "--- list tests 341-364:"; sed -n 341,364p tests/cli/test_update_command.py
echo "--- native_install fixture:"; grep -n "def native_install" -B3 -A 22 tests/cli/test_update_command.py tests/cli/conftest.py tests/conftest.py 2>/dev/null | head -50
echo "--- doctor tests 35-90:"; sed -n 35,90p tests/unit/test_cli_doctor.py
