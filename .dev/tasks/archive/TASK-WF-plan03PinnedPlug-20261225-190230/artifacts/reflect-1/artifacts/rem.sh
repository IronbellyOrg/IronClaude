#!/usr/bin/env bash
# Run one subcommand of the workflow skill's remediation script from the repo root.
exec uv run --no-project "$HOME/.claude/skills/sc-workflow-protocol/scripts/remediate.py" "$@"
