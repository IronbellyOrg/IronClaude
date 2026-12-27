# Paid J4 reruns after the job text change (issue 1667, part 07)

Start each in `/home/coder/workspaces/worktrees/IronClaude/issue-1667` (commit a5f20cfa9b2e3eea62193bbb1f7ca0b9214cf0b5), one after the other. 73.97 USD is counted under the 150 USD cap.

1. `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J4 --arm C1 --live --cap-usd 150 --workflow-commit c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7`
2. `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J4 --arm B --patch .dev/eval-workspaces/exp-autonomy-suite/faults/F3/fault.patch --live --cap-usd 150 --workflow-commit c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7`
