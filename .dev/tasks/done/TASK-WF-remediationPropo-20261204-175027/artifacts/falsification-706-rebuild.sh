#!/bin/bash
# Historical reconstruction for the falsification run (issue 1147, Task 16): a throwaway clone of the
# issue-706 checkout at the commit just before the live 121217 package was removed, against the commit
# just before it was added. Read-only on the issue-706 checkout (clone --shared only reads it).
set -eu
R=/home/coder/workspaces/worktrees/IronClaude/issue-706
P=TASK-WF-regenerateSource-20261203-121217
W=/tmp/sc-1147-fals
GATE=/home/coder/workspaces/worktrees/IronClaude/issue-1147/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
HEADC=$(git -C "$R" rev-parse eec3c0f4a^)
BASEC=$(git -C "$R" rev-parse cec9e5763^)
echo "head=$HEADC base=$BASEC"
rm -rf "$W"
git clone -q --shared --no-checkout "$R" "$W"
git -C "$W" checkout -q "$HEADC"
git -C "$W" update-ref refs/remotes/origin/integration "$BASEC"
git -C "$W" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/integration
ls "$W/.dev/tasks/to-do/$P"
echo "--- nested reflect-pre contracts in that tree:"
find "$W/.dev/tasks" -path '*reflect-pre*' -name return-contract.yaml | head -5
echo "--- live contract keys:"
grep -n 'review_verdict\|open_blockers\|reviewed_plan' "$W/.dev/tasks/to-do/$P/return-contract.yaml" || true
echo "--- gate:"
set +e
uv run python "$GATE" gate --root "$W" --base origin/integration
echo "exit=$?"
