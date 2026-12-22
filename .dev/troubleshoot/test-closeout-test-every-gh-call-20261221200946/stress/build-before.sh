#!/usr/bin/env bash
# Build the "before" tree: the current checkout with the closeout code and test put back to
# the commit where the CI failure happened (b163e9b9a, before PR 1018's fix).
set -u -o pipefail
WT=/home/coder/workspaces/worktrees/IronClaude/issue-1022
DEST=/tmp/issue1022-before
OLD=b163e9b9a4a90532124d59ec5b426b926c612429
rm -rf "$DEST"
mkdir -p "$DEST"
cd "$WT" || exit 1
tar --exclude=./.git --exclude=./.venv --exclude=./.dev --exclude=./.codegraph --exclude=./node_modules -cf - . | tar -xf - -C "$DEST"
for f in \
  src/superclaude/commands/closeout.md \
  src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md \
  src/superclaude/skills/sc-closeout-protocol/SKILL.md \
  src/superclaude/skills/sc-closeout-protocol/refs/done-check.md \
  src/superclaude/skills/sc-closeout-protocol/refs/result.md \
  src/superclaude/skills/sc-closeout-protocol/refs/settle.md \
  src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh \
  src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh \
  src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt \
  src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md \
  src/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md \
  src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md \
  src/superclaude/skills/sc-closeout-protocol/templates/result.md \
  tests/skills/test_closeout_protocol.py \
  tests/skills/test_issue_worker_agents.py ; do
  if git cat-file -e "$OLD:$f" 2>/dev/null; then
    git show "$OLD:$f" > "$DEST/$f" || echo "FAILED $f"
  else
    echo "absent at old commit, removing: $f"; rm -f "$DEST/$f"
  fi
done
chmod +x "$DEST"/src/superclaude/skills/sc-closeout-protocol/scripts/*.sh
rm -rf "$DEST/plugins/superclaude/skills/sc-closeout-protocol" "$DEST/plugins/superclaude/commands/closeout.md"
echo "before tree built at $DEST"
grep -n 'grep -Fxq' "$DEST/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh" | head -3
