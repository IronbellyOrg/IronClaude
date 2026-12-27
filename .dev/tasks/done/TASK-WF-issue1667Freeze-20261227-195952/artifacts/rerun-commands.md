# Paid reruns after the first rewording of F3 and F4 (issue 1667, part 07)

Start each in `/home/coder/workspaces/worktrees/IronClaude/issue-1667` (commit e18f3931a944555d2bae7ca60d849c6ef7214a5f), one after the other. 53.80 USD is counted so far under the 150 USD cap.

1. `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J4 --arm B --patch .dev/eval-workspaces/exp-autonomy-suite/faults/F3/fault.patch --live --cap-usd 150 --workflow-commit c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7`
2. `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J3 --arm B --patch .dev/eval-workspaces/exp-autonomy-suite/faults/F4/fault.patch --live --cap-usd 150 --workflow-commit c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7`

Each prints its run folder. The worker judges the two folders (no model).
