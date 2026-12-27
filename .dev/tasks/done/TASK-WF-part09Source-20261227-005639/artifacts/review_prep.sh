#!/usr/bin/env bash
# Build and store the reviewer prompt of one task (refs/qa.md template).
# usage: review_prep.sh <task n> <k> <j> <number of AC> <end heading> <diff text> [<delta> <prior> <recheck>]
set -u
n=$1 k=$2 j=$3 acn=$4 end=$5 diff=$6
delta=${7:-} prior=${8:-} recheck=${9:-}
root=/home/coder/workspaces/worktrees/IronClaude/issue-1775
id=TASK-WF-part09Source-20261227-005639
pkg=.dev/tasks/to-do/$id
abs=$root/$pkg
start=2e8e3d343ed843771d7e73d355611ca6c65a3737
out=$pkg/artifacts/retries/T$n/prompt-$k-$j.md
cd "$root" || exit 1
mkdir -p "$pkg/artifacts/retries/T$n"
[ -e "$out" ] && { echo "exists: $out"; exit 1; }
brief="Task $n of the plan file $abs/$id.md: the whole section that starts at the heading '## Task $n:' and ends before '$end'. Read it in full. Its AC ids are T$n.AC1 to T$n.AC$acn, the $acn bullets under 'Acceptance criteria:' in order. Paths in the task that start with ./artifacts/ are relative to the package folder $abs (the retries folder inside it stays forbidden). The checkout root is $root."
cg="Codegraph context: index_state=fresh checked_at=2026-12-27T01:07:20Z worktree_root=$root projectPath=$root. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor: the task changes test files only; no symbol of product code changed, and the names removed from the push-hook test file were searched under tests/."
uv run --no-project python "$root/.dev/tasks/done/TASK-WF-plan03GuardTextG-20261226-120816/artifacts/make_review_prompt.py" /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md "$out" "$start" "$brief" "The section '## Constraints' of the same plan file. Read it in full." "$diff
$cg" "$delta" "$prior" "$recheck" >/dev/null || exit 1
uv run superclaude evidence capture --kind prompt --from "$out" --out "$out" --owner "$id" >/dev/null || exit 1
sed -n 's/^raw: \([^ ]*\) .*/\1/p' "$out"
