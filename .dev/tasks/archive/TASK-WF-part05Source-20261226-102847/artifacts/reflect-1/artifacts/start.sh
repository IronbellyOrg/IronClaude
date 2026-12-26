#!/usr/bin/env bash
# Start of this review run: adapt the helper scripts, then Wave 0 (folders, input snapshot, coverage map), then resolve the panel.
# usage: bash start.sh   (from the checkout root)
set -u -o pipefail
O=.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/artifacts/reflect-1
uv run --no-project python "$O/artifacts/setup.py" || exit 1
bash "$O/artifacts/wave0.sh" || exit 1
bash "$O/artifacts/panel_resolve.sh"
