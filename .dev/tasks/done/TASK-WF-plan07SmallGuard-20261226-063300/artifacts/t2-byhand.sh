#!/usr/bin/env bash
# By-hand check of Task 2: init-lite --scaffold against a scratch project whose
# project-guidance folder is a link into its .claude folder, with a seeded throwaway home.
# Writes artifacts/t2-byhand.md (the captured command, then the listings before and after).
set -u -o pipefail
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
slug=TASK-WF-plan07SmallGuard-20261226-063300
out=".dev/tasks/to-do/$slug/artifacts/t2-byhand.md"
[ -e "$out" ] && { echo "summary exists: $out"; exit 1; }

T=$(mktemp -d); mkdir -p "$T/.claude/skills" "$T/.claude/hooks"
echo '{"keep": 1}' > "$T/.claude/settings.json"; echo mine > "$T/.claude/hooks/mine.sh"

P=$(mktemp -d)
mkdir -p "$P/.claude/skills" "$P/.dev/superclaude"
echo "# my skill" > "$P/.claude/skills/mine.md"
ln -s "$P/.claude/skills" "$P/.dev/superclaude/project-guidance"

listing() {
  echo "scratch project .claude/:"; (cd "$P" && find .claude | sort)
  echo "scratch project .dev/superclaude/:"; (cd "$P" && find .dev/superclaude | sort)
  echo "seeded home:"; (cd "$T" && find . | sort)
}
before=$(listing)

PYTHONDONTWRITEBYTECODE=1 uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$T" \
  superclaude evidence capture --kind command --out "$out" --owner "$slug" -- \
  superclaude init-lite --context-optimized --scaffold --project-root "$P"
rc=$?
after=$(listing)
{
  echo
  echo "## Listings (added by t2-byhand.sh; the scratch project is $P, the seeded home is $T)"
  echo
  echo "exit code of the captured command: $rc"
  echo
  echo "Before the run:"
  echo '```'
  echo "$before"
  echo '```'
  echo "After the run:"
  echo '```'
  echo "$after"
  echo '```'
  if [ "$before" = "$after" ]; then echo "The listings before and after are the same."; else echo "The listings before and after DIFFER."; fi
} >> "$out"
rm -rf "$T" "$P"
find src tests -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null
cat "$out"
