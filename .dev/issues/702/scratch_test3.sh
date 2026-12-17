#!/bin/bash
# Variant C: fallback design, 1 required approval, bypass for admins in pull_request mode.
set -u
S=IronbellyOrg/ruleset-scratch-test
cd /tmp/ruleset-scratch.LDwHZ32T/repo || exit 1
BR=main
RID=28038342
sed -e 's/"required_approving_review_count": 0/"required_approving_review_count": 1/' /tmp/ruleset.json > /tmp/ruleset-c.json
echo "== update ruleset: 1 approval, bypass = admin role, pull_request mode"
gh api -X PUT repos/$S/rulesets/$RID --input /tmp/ruleset-c.json --jq '"enforcement=\(.enforcement) bypass=\(.bypass_actors|length) approvals=\(.rules[]|select(.type=="pull_request")|.parameters.required_approving_review_count)"' 2>&1 | head -2
git checkout -q $BR && git pull -q origin $BR
git checkout -q -b t6-gated-c; echo g >> gated/file.txt; git commit -qam "t6"; git push -q origin t6-gated-c 2>/dev/null
P=$(gh pr create --repo $S --base $BR --head t6-gated-c --title "T6 one approval, bypass" --body throwaway 2>&1 | tail -1); echo "$P"
sleep 5
gh pr view "$P" --repo $S --json mergeable,mergeStateStatus,reviewDecision --jq '"mergeable=\(.mergeable) state=\(.mergeStateStatus) review=\(.reviewDecision)"'
echo "-- plain merge attempt (expect blocked):"
gh pr merge "$P" --repo $S --merge 2>&1 | head -3
gh pr view "$P" --repo $S --json state --jq .state
echo "-- admin merge (bypass path):"
gh pr merge "$P" --repo $S --merge --admin 2>&1 | head -3
gh pr view "$P" --repo $S --json state --jq .state
echo "-- direct push still refused with bypass set to pull_request mode:"
git checkout -q $BR && git pull -q origin $BR; echo z >> open/file.txt; git commit -qam "direct"
git push origin $BR 2>&1 | grep -E "GH013|pull request|bypass" | head -2
git reset -q --hard HEAD~1
echo "== cleanup attempt: delete repo"
gh repo delete $S --yes 2>&1 | head -2
