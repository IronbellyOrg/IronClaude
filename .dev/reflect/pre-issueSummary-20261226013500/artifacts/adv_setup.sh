#!/usr/bin/env bash
# Debate setup (Mode A): variant copies with trailing whitespace stripped, candidate manifest, folders.
set -u -o pipefail
cd /home/coder/workspaces/worktrees/IronClaude/issue-1418 || exit 1
O=.dev/reflect/pre-issueSummary-20261226013500
D=$O/adversarial/adversarial
mkdir -p "$D/debate" "$D/scoring" || exit 1
sed 's/[[:space:]]*$//' "$O/reviewer-cards/reviewer-1-card.yaml" > "$D/variant-1-original.md" || exit 1
sed 's/[[:space:]]*$//' "$O/reviewer-cards/reviewer-2-card.yaml" > "$D/variant-2-original.md" || exit 1
printf '["variant-1-original", "variant-2-original"]\n' > "$D/candidate-inputs.json"
wc -l "$D"/variant-*.md
sed -n '545,565p;644,652p' src/superclaude/skills/sc-release-protocol/scripts/release.sh
sed -n '70,74p' .dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md
cat .github/branch-roles.conf
