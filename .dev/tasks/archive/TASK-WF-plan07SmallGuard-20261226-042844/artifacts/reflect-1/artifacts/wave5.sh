#!/usr/bin/env bash
# Wave 5 of the review: kept findings, validated stage, input re-hash, publish. Run from the checkout root.
set -u -o pipefail
P=.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844
O=$P/artifacts/reflect-1
bash "$O/artifacts/panel_cmd.sh" cluster --kept "$O/panel/kept-ids.txt" || exit 1
bash "$O/artifacts/panel_cmd.sh" advance validated || exit 1
uv run --no-project --with pyyaml python "$O/artifacts/snapshot.py" "$P" --check "$O/artifacts/input-snapshot.yaml" || exit 1
bash "$O/artifacts/panel_cmd.sh" advance published --report-draft "$O/REPORT.md.draft" || exit 1
ls "$O"
