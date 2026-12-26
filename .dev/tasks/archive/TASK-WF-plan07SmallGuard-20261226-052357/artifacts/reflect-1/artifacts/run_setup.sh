#!/usr/bin/env bash
# Set up and run Wave 0 and step 1B of this review. Run from the checkout root.
set -u -o pipefail
O=.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/artifacts/reflect-1
uv run --no-project python "$O/artifacts/setup.py" || exit 1
grep -n "to-do\|archive" "$O/artifacts/wave0.sh" "$O/artifacts/debate_setup.sh" "$O/artifacts/save_round.sh"
bash "$O/artifacts/wave0.sh"
