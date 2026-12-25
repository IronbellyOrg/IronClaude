#!/usr/bin/env bash
# The second review of Task 6 graded attempt 2 (the fix pass), so its saved
# prompt, brief copy and tree pin carry the names 2-1, not 1-2.
set -u -o pipefail
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root" || exit 1
slug=TASK-WF-plan03PinnedPlug-20261225-195735
art=.dev/tasks/to-do/$slug/artifacts
base=refs/superclaude/implement/$slug/retry/T6
tree=$(git rev-parse --verify "$base/r1-2") || exit 1
mv "$art/retries/T6/prompt-1-2.md" "$art/retries/T6/prompt-2-1.md" || exit 1
mv "$art/review-briefs/T6-r1-2.md" "$art/review-briefs/T6-r2-1.md" || exit 1
git update-ref "$base/r2-1" "$tree" || exit 1
git update-ref -d "$base/r1-2" || exit 1
echo "r2-1 -> $tree"
git for-each-ref --format='%(refname) %(objectname)' "$base/"
echo "probe before-output:"
grep -n -E -e "before an|before any|[Oo]ne (pinned )?difference|where the original returns|beside an" -- src/superclaude/cli/issue_watch/launch.py tests/issue_watch/test_find_orca_parity.py src/superclaude/cli/install_user_setup.py
