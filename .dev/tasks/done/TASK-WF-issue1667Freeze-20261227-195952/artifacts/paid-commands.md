# Paid calibration commands (issue 1667, part 07)

Start each in `/home/coder/workspaces/worktrees/IronClaude/issue-1667` (code at commit ce6f55beacd8c26e1ac9d9b45c85915e327e3271), one after the other. Needs `ANTHROPIC_AUTH_TOKEN` and a gateway address in the launching environment, and ports 31101 and 31102 free.

1. `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py schedule --set calibration --live --cap-usd 150 --workflow-commit c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7`
2. `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py schedule --set proof --live --cap-usd 150 --workflow-commit c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7`

Exit codes: 0 all cells of the set finished; 3 a run was BROKEN, nothing more was started, a new go is needed; 4 the next job does not fit under the 150 USD cap; 2 refused.

A stand-in run of command 1 without `--live` (2026-12-27, free) exited 0: all 9 cells launched and judged, the four fault patches applied.
