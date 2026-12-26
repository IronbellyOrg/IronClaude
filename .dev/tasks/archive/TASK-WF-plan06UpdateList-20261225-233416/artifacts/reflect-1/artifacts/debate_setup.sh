#!/usr/bin/env bash
# Debate setup: copy the two reviewer cards as variants, record the candidate ids, print the lines the debate rests on.
# usage: bash debate_setup.sh   (run from the checkout root)
set -u -o pipefail
P=.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261225-233416
O=$P/artifacts/reflect-1
D=$O/adversarial/adversarial
mkdir -p "$D"
for n in 1 2; do
  sed -e 's/[[:space:]]*$//' "$O/reviewer-cards/reviewer-$n-card.yaml" > "$D/variant-$n-original.md"
done
printf '["reviewer-1-card", "reviewer-2-card"]\n' > "$D/candidate-inputs.json"
wc -l "$D"/variant-*-original.md
echo "--- plan 13-56"; sed -n 13,56p "$P/TASK-WF-plan06UpdateList-20261225-233416.md"
echo "--- plan 57-73"; sed -n 57,73p "$P/TASK-WF-plan06UpdateList-20261225-233416.md"
echo "--- plan 130-145"; sed -n 130,145p "$P/TASK-WF-plan06UpdateList-20261225-233416.md"
echo "--- source 13-16, 38-44, 66-84, 99-102"; sed -n '13,16p;38,44p;66,84p;99,102p' "$P/source.md"
echo "--- branch tests: new-process starts"; grep -n "STAND_IN\|subprocess\|sys.executable\|superclaude.cli.main" tests/cli/test_coordinator_standing_branch.py | head -40
echo "--- branch.py 190-204"; sed -n 190,204p src/superclaude/cli/coord_standing/branch.py
echo "--- precheck flagged"; grep -n -B2 -A8 '"flagged": true\|"ok": false' "$O/panel/precheck.json" | head -60
