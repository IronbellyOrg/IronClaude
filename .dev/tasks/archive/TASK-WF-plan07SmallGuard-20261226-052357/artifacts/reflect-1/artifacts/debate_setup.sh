#!/usr/bin/env bash
# Debate setup: copy the two reviewer cards as variants and record the candidate ids.
# usage: bash debate_setup.sh   (run from the checkout root)
set -u -o pipefail
P=.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357
O=$P/artifacts/reflect-1
D=$O/adversarial/adversarial
mkdir -p "$D"
for n in 1 2; do
  sed -e 's/[[:space:]]*$//' "$O/reviewer-cards/reviewer-$n-card.yaml" > "$D/variant-$n-original.md"
done
printf '["reviewer-1-card", "reviewer-2-card"]\n' > "$D/candidate-inputs.json"
wc -l "$D"/variant-*-original.md
A=.dev/tasks/archive/TASK-WF-plan07SmallGuard-20261226-042844/artifacts/reflect-1/adversarial/adversarial
cp "$A/assemble_debate.py" "$A/build_scoring_record.py" "$A/build_base_selection.py" "$D/"
echo "--- how the three test files get their folders"
grep -n "tmp_path\|HOME\|monkeypatch.setenv" tests/cli/test_init_lite.py | head -20
grep -n "def box\|setenv\|tmp_path" tests/cli/test_install_codegraph.py | head -20
echo "--- do the agent and template installers read the home folder when a target is given"
grep -n "home()\|expanduser\|environ" src/superclaude/cli/install_agents.py src/superclaude/cli/install_templates.py src/superclaude/cli/install_core.py src/superclaude/cli/install_keep.py
echo "--- first-pass card findings"
grep -n "id:\|claim:\|grade:\|severity:" "$O/reflection-card.yaml" | head -40
