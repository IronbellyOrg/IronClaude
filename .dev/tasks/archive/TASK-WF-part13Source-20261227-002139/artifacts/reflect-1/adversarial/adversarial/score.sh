#!/usr/bin/env bash
# Build the scoring record and run the skill's validator. usage: bash score.sh record | bash score.sh render | bash score.sh final
set -u -o pipefail
D=.dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/artifacts/reflect-1/adversarial/adversarial
V="$HOME/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py"
if [ "$1" = record ]; then
  uv run python "$D/build_scoring_record.py"
elif [ "$1" = render ]; then
  uv run python "$D/build_scoring_record.py" || exit 1
  uv run --no-project --no-sync python -I "$V" "$D/scoring-record.json" --candidates "$D/candidate-inputs.json" --render-report > "$D/scoring-block.md"
  echo "render exit $?"
  uv run python "$D/build_base_selection.py"
else
  uv run --no-project --no-sync python -I "$V" "$D/scoring-record.json" --candidates "$D/candidate-inputs.json" --report "$D/base-selection.md" > "$D/validated-scoring.json"
  echo "final exit $?"
  head -c 400 "$D/validated-scoring.json"
fi
