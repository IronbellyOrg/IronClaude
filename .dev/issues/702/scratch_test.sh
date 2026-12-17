#!/bin/bash
# Throwaway test for IronbellyOrg/IronClaude issue 702. Touches only IronbellyOrg/ruleset-scratch-test.
set -u
S=IronbellyOrg/ruleset-scratch-test
W=$(mktemp -d /tmp/ruleset-scratch.XXXXXXXX)
cd "$W" || exit 1
git clone -q "https://github.com/$S" repo && cd repo || exit 1
git config user.name "scratch test"; git config user.email "scratch@example.invalid"
BR=$(git branch --show-current)
echo "default branch: $BR"
mkdir -p gated open
echo a > gated/file.txt; echo a > open/file.txt
printf '/gated/ @ironbelly\n' > CODEOWNERS
git add -A; git commit -qm "seed: CODEOWNERS, gated and open paths"; git push -q origin "$BR" && echo "seed pushed (no ruleset yet)"

cat > /tmp/ruleset.json <<EOF
{
  "name": "gate-scratch",
  "target": "branch",
  "enforcement": "active",
  "conditions": {"ref_name": {"include": ["refs/heads/$BR"], "exclude": []}},
  "bypass_actors": [{"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request"}],
  "rules": [
    {"type": "deletion"},
    {"type": "non_fast_forward"},
    {"type": "pull_request", "parameters": {
      "required_approving_review_count": 0,
      "dismiss_stale_reviews_on_push": true,
      "require_code_owner_review": true,
      "require_last_push_approval": false,
      "required_review_thread_resolution": false}}
  ]
}
EOF
echo "== create ruleset"
gh api -X POST repos/$S/rulesets --input /tmp/ruleset.json --jq '"id=\(.id) enforcement=\(.enforcement) bypass=\(.bypass_actors|length)"' 2>&1 | head -3
echo "== rules in force on $BR"
gh api repos/$S/rules/branches/$BR --jq '.[].type' 2>&1 | tr '\n' ' '; echo

echo "== T0: direct push to $BR (expect refused)"
echo b >> open/file.txt; git commit -qam "direct push attempt"
git push origin "$BR" 2>&1 | grep -iE "rule|protected|refused|rejected|denied|bypass|remote:" | head -4
git reset -q --hard HEAD~1

echo "== T1: PR changing a gated path, author is the code owner"
git checkout -q -b t1-gated; echo c >> gated/file.txt; git commit -qam "t1 gated change"; git push -q origin t1-gated
P1=$(gh pr create --repo $S --base "$BR" --head t1-gated --title "T1 gated path" --body "throwaway" 2>&1 | tail -1); echo "$P1"
sleep 4
gh pr view "$P1" --repo $S --json mergeable,mergeStateStatus,reviewDecision --jq '"mergeable=\(.mergeable) state=\(.mergeStateStatus) review=\(.reviewDecision)"'
echo "-- plain merge attempt (no --admin):"
gh pr merge "$P1" --repo $S --merge 2>&1 | head -3
echo "-- is it merged now?"; gh pr view "$P1" --repo $S --json state --jq .state

echo "== T3: PR changing only an open path"
git checkout -q "$BR"; git checkout -q -b t3-open; echo d >> open/file.txt; git commit -qam "t3 open change"; git push -q origin t3-open
P3=$(gh pr create --repo $S --base "$BR" --head t3-open --title "T3 open path" --body "throwaway" 2>&1 | tail -1); echo "$P3"
sleep 4
gh pr view "$P3" --repo $S --json mergeable,mergeStateStatus,reviewDecision --jq '"mergeable=\(.mergeable) state=\(.mergeStateStatus) review=\(.reviewDecision)"'
echo "-- plain merge attempt:"
gh pr merge "$P3" --repo $S --merge 2>&1 | head -3
gh pr view "$P3" --repo $S --json state --jq .state

echo "== T2: does the owner see a bypass option on T1? (only if T1 not merged)"
gh pr view "$P1" --repo $S --json state,mergeStateStatus --jq '"state=\(.state) mergeStateStatus=\(.mergeStateStatus)"'
echo "workdir: $W"
