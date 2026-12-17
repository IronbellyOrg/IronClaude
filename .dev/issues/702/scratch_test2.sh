#!/bin/bash
# Variant B: same ruleset with NO bypass actors, to tell "owner is author" from "owner is a bypasser".
set -u
S=IronbellyOrg/ruleset-scratch-test
cd /tmp/ruleset-scratch.LDwHZ32T/repo || exit 1
BR=main
RID=28038342
sed 's/"bypass_actors": \[[^]]*\]/"bypass_actors": []/' /tmp/ruleset.json > /tmp/ruleset-nobypass.json
echo "== update ruleset: bypass_actors = []"
gh api -X PUT repos/$S/rulesets/$RID --input /tmp/ruleset-nobypass.json --jq '"enforcement=\(.enforcement) bypass=\(.bypass_actors|length)"' 2>&1 | head -2
git checkout -q $BR && git pull -q origin $BR
git checkout -q -b t4-gated-nobypass; echo e >> gated/file.txt; git commit -qam "t4 gated change"; git push -q origin t4-gated-nobypass 2>/dev/null
P=$(gh pr create --repo $S --base $BR --head t4-gated-nobypass --title "T4 gated, no bypass" --body throwaway 2>&1 | tail -1); echo "$P"
sleep 5
gh pr view "$P" --repo $S --json mergeable,mergeStateStatus,reviewDecision --jq '"mergeable=\(.mergeable) state=\(.mergeStateStatus) review=\(.reviewDecision)"'
echo "-- plain merge attempt:"
gh pr merge "$P" --repo $S --merge 2>&1 | head -3
gh pr view "$P" --repo $S --json state --jq .state
git checkout -q $BR; git checkout -q -b t5-open-nobypass; echo f >> open/file.txt; git commit -qam "t5 open change"; git push -q origin t5-open-nobypass 2>/dev/null
P5=$(gh pr create --repo $S --base $BR --head t5-open-nobypass --title "T5 open, no bypass" --body throwaway 2>&1 | tail -1); echo "$P5"
sleep 5
gh pr view "$P5" --repo $S --json mergeable,mergeStateStatus --jq '"mergeable=\(.mergeable) state=\(.mergeStateStatus)"'
