FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
LINES: 583
RANGES: 1-500, 501-583
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/buckets.md
LINES: 16
RANGES: 1-16
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/approval-brief.md
LINES: 24
RANGES: 1-24
PLACES:
- 15 | Presents the decisions in the user-facing approval brief. | "{{DECISIONS}}"
- 24 | Presents the requested answer to approve or reject the proposed writes. | "{{YOUR_ANSWER}}"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/overview.md
LINES: 11
RANGES: 1-11
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/plan-record.md
LINES: 53
RANGES: 1-53
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/result.md
LINES: 12
RANGES: 1-12
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/card-file.md
LINES: 40
RANGES: 1-40
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/handoff/feature.md
LINES: 13
RANGES: 1-13
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/handoff/owner.md
LINES: 21
RANGES: 1-21
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/handoff/story.md
LINES: 33
RANGES: 1-33
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/links-report.md
LINES: 26
RANGES: 1-26
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/prompt-card.md
LINES: 52
RANGES: 1-52
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/prompt-links.md
LINES: 47
RANGES: 1-47
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/prompt-merge.md
LINES: 65
RANGES: 1-65
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/prompt-qa.md
LINES: 60
RANGES: 1-60
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/qa-checks/plan.txt
LINES: 10
RANGES: 1-10
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/qa-report.md
LINES: 23
RANGES: 1-23
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/record.md
LINES: 10
RANGES: 1-10
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/templates/team.example.json
LINES: 19
RANGES: 1-19
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-pm-protocol/SKILL.md
LINES: 199
RANGES: 1-199
PLACES:
- 60 | Asks the user questions to clarify a vague feature request before delegating the work. | "1. Activate Brainstorming Mode → Socratic questioning"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-post-release-protocol/SKILL.md
LINES: 463
RANGES: 1-463
PLACES:
- 23 | Requires confirmation before outward-facing or hard-to-reverse actions. | "actions are confirmed first (see Boundaries + Guardrails)."
- 100 | Stops and puts the conflicting local and published commits to the owner to decide which is right. | "which commit is right is the owner's decision."
- 117 | Requests confirmation of the output directory when the repository convention is unclear. | "confirm, else use the default and state where artifacts landed."
- 310 | Requests confirmation of the exact output directory when its convention is ambiguous. | "Confirm the exact output directory with the user if the repo's convention is ambiguous"
- 405 | Stops on conflicting tag commits and leaves the choice of the correct commit to the owner. | "the owner decides which commit is right"
- 410 | Asks the user to confirm an unclear output directory. | "WARN and ask the user to confirm; otherwise use the default and say where the artifacts landed"
- 428 | Offers committing the changes and opening a pull request as next steps for the person to authorize, except before tagging. | "Offer the commit/PR as a next step (see guardrails)"
- 444 | Requires confirmation before committing, pushing, opening a pull request, provisioning a virtual machine, or installing on a shared or real target. | "without confirmation (or standing authorization)."
- 456 | Asks the user which target branch to use when the branch information came from an offline fallback. | "a value that came from the offline fallback is never used as a PR base: ask the user"
- 461 | Requires confirmation before outward-facing or hard-to-reverse actions and specifies the question that ends the waiting message. | "provisioning a VM, running install scripts against a real target, committing, and opening a PR all get confirmed first"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
LINES: 75
RANGES: 1-75
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
LINES: 43
RANGES: 1-43
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md
LINES: 35
RANGES: 1-35
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
LINES: 111
RANGES: 1-111
PLACES:
- none
