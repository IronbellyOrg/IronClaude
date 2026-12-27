#!/usr/bin/env bash
# Debate setup: copy the two reviewer cards as variants and record the candidate ids.
# usage: bash debate_setup.sh   (run from the checkout root)
set -u -o pipefail
P=.dev/tasks/to-do/TASK-WF-part13Source-20261227-002139
O=$P/artifacts/reflect-1
D=$O/adversarial/adversarial
mkdir -p "$D"
for n in 1 2; do
  sed -e 's/[[:space:]]*$//' "$O/reviewer-cards/reviewer-$n-card.yaml" > "$D/variant-$n-original.md"
done
printf '["reviewer-1-card", "reviewer-2-card"]\n' > "$D/candidate-inputs.json"
wc -l "$D"/variant-*-original.md
ls "$D"
