FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/adversarial.md
LINES: 193
RANGES: 1-193
PLACES:
- 68 | question | "Pause for user input at decision points"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/agent.md
LINES: 75
RANGES: 1-75
PLACES:
- 29 | question | "Confirm success criteria, blockers, and constraints."
- 42 | question | "Escalate to the user if confidence stalls or new context is required."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/analyze.md
LINES: 139
RANGES: 1-139
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/auggie-review.md
LINES: 175
RANGES: 1-175
PLACES:
- 54 | question | "After the review completes, offer to chain"
- 68 | question | "remediation-chain prompt (if enabled)"
- 156 | question | "gated on user confirmation"
- 166 | question | "that step always requires explicit user confirmation"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/brainstorm.md
LINES: 214
RANGES: 1-214
PLACES:
- 60 | question | "Pause for user input at Socratic + adversarial decision points"
- 178 | question | "Silently downgrade on missing handoff skills (STOPs and asks user to choose)"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/business-panel.md
LINES: 142
RANGES: 1-142
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/cleanup-audit.md
LINES: 136
RANGES: 1-136
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/cleanup.md
LINES: 144
RANGES: 1-144
PLACES:
- 133 | question | "**Approval Required (prompts user first)**:"
- 142 | question | "If code has ANY usage path, prompt user"
- 143 | question | "If code affects public API, prompt user"
- 144 | question | "If unsure, prompt user"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/cli-eval.md
LINES: 110
RANGES: 1-110
PLACES:
- 26 | decisions | "The `run` pipeline is interactive: it enumerates suites via the CLI, presents a menu, confirms the"
- 27 | question | "exact invocation and safety flags with you, then monitors a live run."
- 38 | decisions | "Pre-select a suite by name; otherwise an interactive menu is shown"
- 52 | decisions | "**run**: `superclaude eval list --json` → interactive suite menu → optional `eval describe` drill →"
- 53 | question | "confirm invocation + safety flags (FR-G5 coverage gate, `--no-pty` skip behavior) → monitor a live"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/closeout.md
LINES: 100
RANGES: 1-100
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/coordinator.md
LINES: 75
RANGES: 1-75
PLACES:
- 43 | question | "Show the merge gate output and wait for the person's typed go"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/decide.md
LINES: 58
RANGES: 1-58
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/design.md
LINES: 149
RANGES: 1-149
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/document.md
LINES: 117
RANGES: 1-117
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/explain.md
LINES: 120
RANGES: 1-120
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/git.md
LINES: 117
RANGES: 1-117
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/graph.md
LINES: 81
RANGES: 1-81
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/handoff.md
LINES: 49
RANGES: 1-49
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/help.md
LINES: 135
RANGES: 1-135
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/impact.md
LINES: 77
RANGES: 1-77
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/implement.md
LINES: 130
RANGES: 1-130
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/init-lite.md
LINES: 113
RANGES: 1-113
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/issue.md
LINES: 135
RANGES: 1-135
PLACES:
- 19 | question | "it stops for exactly one question only when the draft contradicts your own description, instruction or flag"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/iteration-clickup.md
LINES: 82
RANGES: 1-82
PLACES:
- 15 | question | "When the approver sends the exact line, it creates one feature item per feature and one task item per person and feature"
- 30 | question | "Starts a run from an approved planning run and ends at the preview, which waits for the approver"
- 50 | decisions | "write a plain-English preview of every item to create, every old item to close or comment on, and every hand-made task it can see."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/iteration-plan.md
LINES: 92
RANGES: 1-92
PLACES:
- 14 | decisions | "ends with an approval brief for the person."
- 57 | question | "Let the checker verbs decide whether a wave ended, and end each wait with one `DECISION NEEDED:` line."
- 58 | decisions | "Build the approval brief from run files and show it with the plan code."
