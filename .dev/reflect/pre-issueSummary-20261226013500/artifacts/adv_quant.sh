#!/usr/bin/env bash
# Quantitative layer: reuse run 1's deterministic scripts unchanged.
set -u -o pipefail
cd /home/coder/workspaces/worktrees/IronClaude/issue-1418 || exit 1
R1=.dev/reflect/pre-issueSummary-20261226003905/adversarial/adversarial/scoring
D=.dev/reflect/pre-issueSummary-20261226013500/adversarial/adversarial
cp "$R1/quant.py" "$R1/assemble_record.py" "$D/scoring/" || exit 1
uv run --no-project python -I "$D/scoring/quant.py" "$D" .dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md > "$D/scoring/quant.json" || exit 1
cat "$D/scoring/quant.json"
ls "$D/scoring" "$D/debate"
