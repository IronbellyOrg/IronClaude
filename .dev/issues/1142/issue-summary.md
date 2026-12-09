# Summary: #1142 [FEATURE] Relay harness prints the [ASK-RELAY] line itself so the relay suite tests delivery (follow-up of 1118)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1142
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex issue, more than one subsystem (paid test harness, sweep detection, skill text); the issue states an acceptance criterion, but Complex always goes to brainstorm

## What the issue asks for

The paid test of the worker-question relay fails five of seven cases because the model coordinator does not print the `[ASK-RELAY]` line. The owner chose that the harness or the relay script prints the line itself, so the suite proves delivery and not the model's wording. A comment adds two ask-detection gaps: skills that wait for approval without the `DECISION NEEDED:` marker are missed (the fix is to make those skills print it), and fake asks from paid-test sessions should be skipped in the sweep by terminal title. The accuracy check found the issue partly out of date: the "wait for #1118" precondition is met (PR #1145 merged), the skill phrases named in the comment were not found as literals, and none of the three requested changes exists yet.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/paid/harness.py` | Coordinator brief (lines 70-90), `wait_relay` (line 527) and `_terminal` (line 314, sets the terminal title); where the harness would print the line |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/paid/test_terminal_asks_real.py` | Cases C0 to C6; `delivered_within_limit` fails a case on a missing printed line (lines 106-125) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/paid/timing.py` | `relay_count` and `mailbox_arrival`; reads the printed line from the coordinator transcript |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/paid/test_harness.py` | Pins the current brief and the missing-line failure text (lines 583-710); changes with the harness |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/asks/relay.py` | `format_body` builds the `[ASK-RELAY]` body (line 128); `orca_send` sends it; place for a relay-script print (option B) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/asks.py` | Ask detector: only the `DECISION NEEDED:` marker, `AskUserQuestion` and Bash ask shapes (line 31) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py` | Orca probes and allow list; the only way a terminal title could reach the sweep |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md` | WC-20 and S14 text (lines 67, 139-151, 168); changes if the relay script prints |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/` | Skills that wait for approval; the list needing the marker is not known yet (launch-prompt template already prints it) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/`, `tests/asks/` | Allow-list, read-only and relay tests that pin the current behaviour |
| Issue #1118 and PR #1145 | Parent issue and the merged code and paid rerun record this issue follows up |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1142/analysis/analyze-asks.md`
