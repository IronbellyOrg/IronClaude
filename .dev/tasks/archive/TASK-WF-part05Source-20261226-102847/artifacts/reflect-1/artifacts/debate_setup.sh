#!/usr/bin/env bash
# Debate setup: copy the two reviewer cards as variants and record the candidate ids.
# usage: bash debate_setup.sh   (run from the checkout root)
set -u -o pipefail
P=.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847
O=$P/artifacts/reflect-1
D=$O/adversarial/adversarial
mkdir -p "$D"
for n in 1 2; do
  sed -e 's/[[:space:]]*$//' "$O/reviewer-cards/reviewer-$n-card.yaml" > "$D/variant-$n-original.md"
done
printf '["reviewer-1-card", "reviewer-2-card"]\n' > "$D/candidate-inputs.json"
wc -l "$D"/variant-*-original.md
A=.dev/tasks/archive/TASK-WF-plan07SmallGuard-20261226-052357/artifacts/reflect-1/adversarial/adversarial
cp "$A/assemble_debate.py" "$A/build_scoring_record.py" "$A/build_base_selection.py" "$D/"
ls "$D"
