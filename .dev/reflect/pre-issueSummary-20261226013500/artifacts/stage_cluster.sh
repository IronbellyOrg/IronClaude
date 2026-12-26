#!/usr/bin/env bash
# Wave 3C/3D: panel cards, stage calibrated, clusters, citation pre-check, stage clustered.
set -u -o pipefail
cd /home/coder/workspaces/worktrees/IronClaude/issue-1418 || exit 1
O=.dev/reflect/pre-issueSummary-20261226013500
step() { echo "== $1"; shift; "$@"; rc=$?; echo "rc=$rc"; [ "$rc" -eq 0 ] || exit "$rc"; }
step cards uv run --no-project python -I "$O/artifacts/panel_cards.py" "$O"
step calibrated superclaude review manifest advance --out "$O" --stage calibrated
step cluster superclaude review cluster "$O/panel/cards" --snapshot "$O/artifacts/input-snapshot.yaml" --out "$O"
step precheck superclaude review verify-citations --cards "$O/panel/cards" --snapshot "$O/artifacts/input-snapshot.yaml" --root . --out "$O"
step clustered superclaude review manifest advance --out "$O" --stage clustered
ls "$O/panel"
