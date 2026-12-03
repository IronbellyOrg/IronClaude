# Summary: #1118 [BUG] Follow-up to PR 1117: four open review findings and unrun live relay cases C1 to C6 (issue 980)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1118
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex, and the open question of how the test coordinator prints the `[ASK-RELAY]` line must be decided before any paid rerun; no single acceptance criterion covers it.

## What the issue asks for

Fix four review findings left open when PR 1117 merged: the substring marker comparison in the sweep detector, the loose and one-time C5 `sleep 240` check, and the automation timing window that lets spend escape the budget. Then make the test coordinator print the `[ASK-RELAY]` line and run the paid cases C1 to C6 to a recorded PASS or FAIL. The issue text is out of date on one point: PR 1117 is now merged (2026-12-03T07:18Z, commit 806810a3a on origin/integration), so work starts from integration. The owner comment lifts the budget cap (unlimited budget for this issue's paid runs). All four findings are still true in today's code.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/asks.py | `is_copy` at line 346 compares marker and Bash questions by substring (finding 1). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/test_asks.py | Home of the marker-copy test (line 209); needs the "Use A" vs "Use A or B?" test. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/paid/timing.py | `outstanding_bash` (line 205) matches `needle in command` (finding 2). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/paid/test_terminal_asks_real.py | C0 to C6 cases; C5 busy check once at lines 371-381 (finding 3); `delivered_within_limit` fails on the missing `[ASK-RELAY]` line (lines 107-121). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/paid/harness.py | `net_installed_at` set after create (line 454, used at 470; finding 4); coordinator brief at lines 66-76 and relay wait at 340-356 (the `[ASK-RELAY]` problem). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/paid/test_harness.py | Unit tests for the harness, where tests for findings 2 to 4 belong without paid spend. |
| PR 1117 / issue 980 | Merged base and parent issue. |

## Analysis

- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1118/analysis/analyze-paid.md
