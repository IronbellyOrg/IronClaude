#!/usr/bin/env bash
# Task 4 by-hand check (issue 1766, part 05): the server list, twice, with a throwaway home.
# Writes only to one mktemp folder and to this package's artifacts folder. Installs nothing.
# Run as: bash <absolute path of this file>   (no redirect; the script opens its own log)
set -u -o pipefail; umask 077
ROOT=/home/coder/workspaces/worktrees/IronClaude/issue-1766
A="$ROOT/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts"
UV=$(command -v uv) || exit 1
T=$(mktemp -d /tmp/sc-byhand.XXXXXXXX) || exit 1
export HOME="$T" CLAUDE_CONFIG_DIR="$T"
export PYTHONDONTWRITEBYTECODE=1
exec >"$A/t4-byhand-run.log" 2>&1
cd "$ROOT" || exit 1
echo "start: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "throwaway home: $T"
mkdir -p "$T/.claude/skills" "$T/.claude/hooks" "$T/bin"
echo '{"keep": 1}' > "$T/.claude/settings.json"; echo mine > "$T/.claude/hooks/mine.sh"
ln -s "$UV" "$T/bin/uv"
git status --porcelain --untracked-files=all > "$T/git-before.txt"
echo "=== run 1: claude on the PATH"
echo "claude found at: $(command -v claude || echo none)"
echo "cmd: HOME=$T CLAUDE_CONFIG_DIR=$T uv run --no-sync superclaude mcp --list"
timeout 300 uv run --no-sync superclaude mcp --list
echo "exit: $?"
echo "=== run 2: a PATH that holds uv and no claude"
echo "cmd: PATH=$T/bin HOME=$T CLAUDE_CONFIG_DIR=$T uv run --no-sync superclaude mcp --list"
PATH="$T/bin" "$T/bin/uv" run --no-sync python -c 'import shutil; print("claude found at:", shutil.which("claude") or "none")'
PATH="$T/bin" /usr/bin/timeout 300 "$T/bin/uv" run --no-sync superclaude mcp --list
echo "exit: $?"
echo "=== settings file of the throwaway home after both runs"
cat "$T/.claude/settings.json"
echo "=== before and after: git status with untracked files (names only)"
git status --porcelain --untracked-files=all > "$T/git-after.txt"
if cmp -s "$T/git-before.txt" "$T/git-after.txt"; then echo "same before and after"; else diff "$T/git-before.txt" "$T/git-after.txt"; fi
echo "end: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
