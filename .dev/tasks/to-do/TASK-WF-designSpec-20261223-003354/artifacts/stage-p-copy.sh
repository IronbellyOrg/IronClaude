#!/usr/bin/env bash
# Task 34 (Stage P): a throwaway copy of the study checkout whose seat lists hold one
# runnable combination. Nothing else differs: not a rule, an instruction or a limit. The
# coordinator runs it; it calls no model. Control C1 runs in the study checkout itself.
#
#   stage-p-copy.sh <arm id> <summarizer winner> <writer winner>
#
# Prints the copy's folder and keeps the changed roles file with the study results.
set -euo pipefail
[[ $# -eq 3 ]] || { echo "usage: $0 <arm id> <summarizer> <writer>" >&2; exit 2; }
arm=$1
src=/home/coder/workspaces/worktrees/IronClaude/issue-1402
study=/home/coder/.cache/handoff-eval/handoff-1402-20261224e
rel=src/superclaude/cli/review/data/handoff-roles.default.json
read -r -a r < <(jq -r --arg a "$arm" '.arms[] | select(.arm_id == $a) | .models | join(" ")' "$study/study/arms.json")
[[ ${#r[@]} -eq 3 ]] || { echo "$arm does not hold 3 reviewers" >&2; exit 2; }

# The handoff code is not committed yet, so take the working tree, not HEAD.
index=$(mktemp -u)
GIT_INDEX_FILE="$index" git -C "$src" read-tree HEAD
GIT_INDEX_FILE="$index" git -C "$src" add -A
tree=$(GIT_INDEX_FILE="$index" git -C "$src" write-tree)
rm -f "$index"

copy=$(mktemp -d "${TMPDIR:-/tmp}/handoff-stage-p.XXXXXX")/copy
# --no-hardlinks: the temporary folder can be on another device
git clone --quiet --local --no-hardlinks --no-checkout "$src" "$copy"
git -C "$copy" read-tree -u --reset "$tree"

jq --arg s "$2" --arg w "$3" --arg a "${r[0]}" --arg b "${r[1]}" --arg c "${r[2]}" \
    '.seats = {summarizer: [$s], assembler: [$w], reviewer_ra: [$a], reviewer_rb: [$b, $c]}' \
    "$copy/$rel" >"$copy/$rel.new"
mv "$copy/$rel.new" "$copy/$rel"

# only the seat lists may differ from the study checkout
[[ "$(jq -S 'del(.seats)' "$src/$rel")" == "$(jq -S 'del(.seats)' "$copy/$rel")" ]] ||
    { echo "the copy changed more than the seats" >&2; exit 1; }

# the copy's own program, skill and agents
(cd "$copy" && uv sync --quiet && make --silent sync-dev >&2)
[[ "$(git -C "$copy" diff --name-only)" == "$rel" ]] ||
    { echo "another tracked file changed in the copy" >&2; exit 1; }
# the command would refuse an unproven or unknown seat; a writer of a reviewer's family
# would leave no reviewer for that seat
(cd "$copy" && .venv/bin/python - "$rel" <<'PY')
import json, sys
from superclaude.cli.review.handoff.roles import load_roles, route_ok
roles = load_roles()
seats = roles.seats
used = [m for ids in seats.values() for m in ids]
assert all(route_ok(roles, m) for m in used), "a seat has no route proof"
family = {roles.models[m]["class"] for m in seats["assembler"]}
reviewers = seats["reviewer_ra"] + seats["reviewer_rb"]
assert not family & {roles.models[m]["class"] for m in reviewers}, "a reviewer is of the writer's family"
PY

mkdir -p -m 700 "$study/stage-p-seats"
cp "$copy/$rel" "$study/stage-p-seats/$arm.json"
echo "$copy"
