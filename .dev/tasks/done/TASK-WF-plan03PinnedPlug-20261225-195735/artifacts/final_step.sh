#!/usr/bin/env bash
# Archive gate tail: append the FINAL line, print follow-up minors, safety scan, archive.
# Staging is done afterwards, by hand, so that records over 1,000 lines stay out.
set -u -o pipefail
root=$(git rev-parse --show-toplevel)
slug=TASK-WF-plan03PinnedPlug-20261225-195735
pkg="$root/.dev/tasks/to-do/$slug"
helper="$HOME/.claude/skills/sc-implement-protocol/scripts/archive_workspace.py"
want=$(sed -n 's/.* state=\([0-9a-f]\{64\}\)$/\1/p' "$pkg/artifacts/ledger-lines/FINAL.txt")
now=$(uv run --no-project python "$helper" --root "$root" --package "$pkg" --print-state | sed -n 's/.*"state": "\([0-9a-f]*\)".*/\1/p')
if [ "$want" != "$now" ]; then echo "state changed: $now"; exit 2; fi
if grep -q '^FINAL:' "$pkg/progress.md"; then echo "FINAL line already present"; else cat "$pkg/artifacts/ledger-lines/FINAL.txt" >> "$pkg/progress.md"; fi
for t in 1 2 3 4 5 6 7 8; do
  n="$pkg/artifacts/retries/T$t/notes.md"
  if [ -f "$n" ]; then
    echo "follow-up minors T$t:"; sed -n '2,$p' "$n"
    uv run superclaude review safety-scan "$n"; echo "safety-scan T$t exit=$?"
  else
    echo "no notes file for T$t"
  fi
done
uv run --no-project python "$helper" --root "$root" --package "$pkg"; rc=$?
echo "archive exit=$rc"
exit "$rc"
