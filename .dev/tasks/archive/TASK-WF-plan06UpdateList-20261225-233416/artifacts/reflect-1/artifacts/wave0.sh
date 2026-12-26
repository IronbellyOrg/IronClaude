#!/usr/bin/env bash
# Wave 0 and step 1B of this review run: folders, input snapshot, coverage map, model aliases.
# usage: bash wave0.sh   (from the checkout root)
set -u -o pipefail
P=.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261225-233416
O=$P/artifacts/reflect-1
mkdir -p "$O/reviewer-briefs" "$O/reviewer-cards" "$O/panel/cards" "$O/adversarial"
uv run python "$O/artifacts/snapshot.py" "$P" > "$O/artifacts/input-snapshot.yaml" || exit 1
cat "$O/artifacts/input-snapshot.yaml"
uv run python "$O/artifacts/coverage.py" "$P/source.md" "$P/$(basename $P).md" "$O/artifacts" || exit 1
echo "--- aliases (model names only):"
printenv ANTHROPIC_DEFAULT_OPUS_MODEL ANTHROPIC_DEFAULT_SONNET_MODEL ANTHROPIC_DEFAULT_HAIKU_MODEL
date -u +%Y-%m-%dT%H:%MZ
