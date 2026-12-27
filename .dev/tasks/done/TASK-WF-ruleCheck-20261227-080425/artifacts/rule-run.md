# The rule run on the three explored sessions (2026-12-27T08:24Z)

Command: the script behind `./t3-run.md` runs `uv run python -m expcost.recorderrule` on the main file of each of the three sessions listed below, all under `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-cleanupaudit-fable/`. No file was refused. F equals R for every model and token kind in all three.

| Session | Result | Reasons | Refused file | sha256 of the main file |
|---|---|---|---|---|
| A 490ea005-9034-453d-84fb-c6c4b633cade | pass | none | none | 9d0ad26bf55cf9f8689b4ab93e4095e50f34e5d171eddfdef96270e503a1859c |
| B 33970e3d-5db9-4f0d-8c8f-839fea6f16d9 | pass | none | none | 11815f7469faf64d5fd8d7aede7841af856728da0a777a1c8ce5f3794a504420 |
| C 34b1a79e-ad16-48d6-8cf3-6a1ea441fdb4 | pass | none | none | 28aae009be5a3c093e6478989926e65e8875398e72c468dcba231ca7f7866245 |

Since the exploration: B and C are unchanged (same hash). **A has changed**: the one resume call of the exploration added to it.

## Both sums and the largest shortfall

| Session, model | Sum | New input | Cached read | Cache write | Output |
|---|---|---|---|---|---|
| A, glm-5.4 | F = R | 438,756 | 47,851,200 | 0 | 103,986 |
| A, glm-5.4 | T | 438,756 | 47,851,200 | 0 | 103,986 |
| A, claude-sonnet-5-6 | F = R | 2 | 0 | 621,885 | 4 |
| A, claude-sonnet-5-6 | T | 2 | 0 | 621,885 | 4 |
| B, glm-5.4 | F = R | 260,007 | 17,813,632 | 0 | 58,121 |
| B, glm-5.4 | T | 260,998 | 18,071,680 | 0 | 58,166 |
| C, claude-fable-5-2 | F = R | 3,318 | 196,071,389 | 18,529,617 | 3,115,399 |
| C, claude-fable-5-2 | T | 3,380 | 200,157,949 | 18,543,135 | 3,126,918 |

| Largest shortfall of T, per session | New input | Cached read | Cache write | Output |
|---|---|---|---|---|
| A | 0% | 0% | 0% | 0% |
| B | 0.38% | 1.43% | 0% | 0.08% |
| C | 1.83% | 2.04% | 0.07% | 0.37% |
