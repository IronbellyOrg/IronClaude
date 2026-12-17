#!/usr/bin/env bash
# usage: create-child.sh <n> <prev_issue_id>; creates RP-n under #992, blocked by prev id; refuses if a title match exists
set -euo pipefail
n=$1; prev_id=$2
f=$(printf 'rp-%02d' "$n")
title=$(awk -F'\t' -v n="$n" '$1==n{print $2}' drafts/children-titles.tsv)
existing=$(gh issue list --repo IronbellyOrg/IronClaude --state all --search "in:title \"Review Panel RP-$n\"" --json number,title --jq ".[] | select(.title | startswith(\"[Review Panel RP-$n]\")) | .number")
[ -z "$existing" ] || { echo "EXISTS rp$n=$existing; not creating"; exit 3; }
sed -E 's/#PARENT\b/#992/g; s/NUM_PARENT\b/992/g' "drafts/$f-body.md" > "filed/$f.placeholder.md"
url=$(gh issue create --repo IronbellyOrg/IronClaude --title "$title" --body-file "filed/$f.placeholder.md")
num=${url##*/}
id=$(gh api "repos/IronbellyOrg/IronClaude/issues/$num" --jq .id)
echo "rp$n=$num id=$id" | tee -a filed/numbers.txt
gh api -X POST repos/IronbellyOrg/IronClaude/issues/992/sub_issues -F sub_issue_id="$id" --jq '"sub-issue linked"'
gh api -X POST "repos/IronbellyOrg/IronClaude/issues/$num/dependencies/blocked_by" -F issue_id="$prev_id" --jq '"blocked_by set"'
gh api "repos/IronbellyOrg/IronClaude/issues/$num/dependencies/blocked_by" --jq '"blocked by: \([.[].number])"'
