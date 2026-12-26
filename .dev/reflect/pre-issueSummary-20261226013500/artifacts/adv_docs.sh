#!/usr/bin/env bash
# Step 3 gate: render the scoring block, assemble the two documents, validate the report.
set -u -o pipefail
cd /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/reflect/pre-issueSummary-20261226013500/adversarial/adversarial || exit 1
V=$HOME/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py
uv run --no-project python -I "$V" scoring-record.json --candidates candidate-inputs.json --render-report > scoring/rendered-block.md || { echo "render failed"; exit 1; }
uv run --no-project python -I scoring/assemble_docs.py . || exit 1
uv run --no-project python -I "$V" scoring-record.json --candidates candidate-inputs.json --report base-selection.md > validated-scoring.json
rc=$?
echo "validate rc=$rc"
head -c 400 validated-scoring.json
echo
tail -30 scoring/rendered-block.md | cut -c1-260
exit "$rc"
