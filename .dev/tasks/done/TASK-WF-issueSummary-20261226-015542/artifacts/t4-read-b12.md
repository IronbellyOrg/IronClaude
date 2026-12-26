FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/runtime-surface.md
LINES: 110
RANGES: 1-110
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
LINES: 79
RANGES: 1-79
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md
LINES: 23
RANGES: 1-23
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
LINES: 118
RANGES: 1-118
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
LINES: 69
RANGES: 1-69
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-protocol/SKILL.md
LINES: 116
RANGES: 1-116
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-protocol/scripts/release.sh
LINES: 1165
RANGES: 1-500, 501-1000, 1001-1165
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-protocol/templates/result.md
LINES: 31
RANGES: 1-31
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-split-protocol/SKILL.md
LINES: 468
RANGES: 1-468
PLACES:
- 88 | question | "confirm with user"
- 177 | question | "If `custom`, prompt user for Release 1 scope guidance."
- 183 | question | "If `--interactive`, user has reviewed and confirmed before proceeding."
- 185 | question | "Should I proceed to adversarial validation, or would you like to adjust anything first?"
- 228 | question | "if `--interactive`, prompt user to confirm or abort."
- 260 | question | "Should I proceed to execution, or would you like to discuss the findings?"
- 374 | decisions | "5. If NOT VERIFIED and `--interactive`: prompt user with remediation options before concluding."
- 439 | question | "If interactive: prompt for remediation."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-split-protocol/__init__.py
LINES: 0
RANGES: none (empty file)
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-split-protocol/refs/adversarial-integration.md
LINES: 137
RANGES: 1-137
PLACES:
- 117 | question | "if `--interactive`, prompt user to confirm or abort."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-split-protocol/refs/phase-templates.md
LINES: 235
RANGES: 1-235
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-split-protocol/refs/verification-protocol.md
LINES: 248
RANGES: 1-248
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
LINES: 188
RANGES: 1-188
PLACES:
- 89 | decisions | "the question: post the missing evidence, waive the non-safety rows one by one, or drop the candidate"
- 89 | decisions | "the question: drop the candidate, or waive non-safety rows one by one"
- 95 | question | "It then ends that message with a last line that starts exactly `DECISION NEEDED:` and holds the question"
- 101 | decisions | "to resume it, run this command again with `--commit <X>`, or drop it (`refs/promote.md`)"
- 110 | decisions | "the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`)"
- 138 | decisions | "the owner drops the candidate (`refs/promote.md`) or detaches the stray sub-issue"
- 145 | question | "the question whether to drop the candidate or waive non-safety rows"
- 149 | question | "Ask the owner for a commit the development branch holds"
