FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
LINES: 337
RANGES: 1-337
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/templates/close-comment.md
LINES: 3
RANGES: 1-3
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/templates/item-parent.md
LINES: 12
RANGES: 1-12
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/templates/item-subtask.md
LINES: 16
RANGES: 1-16
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/templates/parent-close-comment.md
LINES: 2
RANGES: 1-2
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/templates/preview.md
LINES: 27
RANGES: 1-27
PLACES:
- 3 | The person must choose an approval response before any outside write. | "Read this file, then decide. Nothing is written to ClickUp or GitHub until you answer with one of the approval lines at the end."
- 27 | The template inserts the approval choices for the person. | "{{APPROVAL}}"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/templates/result.md
LINES: 9
RANGES: 1-9
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
LINES: 103
RANGES: 1-103
PLACES:
- 53 | A command that needs a person's answer passes its decision request to them unchanged. | "5 when it needs a person (a wait: one last line starting `DECISION NEEDED:`, passed on unchanged)"
- 82 | An unresolved blocking finding after the review retry requires the approver's answer. | "| `E-ITER-REVIEW-BLOCKING` | A blocking review finding is open after the one re-check: wait for the approver |"
- 91 | Every pause for an answer ends with a decision request to the person. | "- Let the checker verbs decide whether a wave ended, and end each wait with one `DECISION NEEDED:` line."
- 92 | Show the proposed plan and its approval brief to the person for approval. | "- Build the approval brief from run files and show it with the plan code."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
LINES: 172
RANGES: 1-172
PLACES:
- 105 | The approver must choose whether to change the plan or leave it unapproved after unresolved review findings. | "\"effect\": \"wait for the approver (change the plan, which starts a new review, or leave it unapproved)\","

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/data/handoff-routes.json
LINES: 10
RANGES: 1-10
PLACES:
- 8 | Work on a decision issue stops after a recommendation until the issue owner decides. | "\"decision\": \"No code change: gather the facts, write a recommendation on the issue and wait for the issue owner to decide.\","

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json
LINES: 17
RANGES: 1-17
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json
LINES: 115
RANGES: 1-115
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json
LINES: 10
RANGES: 1-10
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
LINES: 548
RANGES: 1-500, 501-548
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
LINES: 433
RANGES: 1-433
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
LINES: 15
RANGES: 1-15
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
LINES: 17
RANGES: 1-17
PLACES:
- 8 | Building the approval brief stops the run and requests the person's exact approval response. | "A built brief is the approval wait: exit 5 with one `DECISION NEEDED:` line that carries the exact approval line."
- 11 | Present the approval brief and plan identifier to the approver. | "The brief is built from `templates/build/approval-brief.md`; show it to the approver with the plan code."
- 15 | An unresolved blocking finding after the review retry waits for the approver to decide. | "A blocking review finding left after the re-check is a wait for the approver."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
LINES: 9
RANGES: 1-9
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
LINES: 14
RANGES: 1-14
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md
LINES: 15
RANGES: 1-15
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md
LINES: 7
RANGES: 1-7
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md
LINES: 13
RANGES: 1-13
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
LINES: 12
RANGES: 1-12
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
LINES: 10
RANGES: 1-10
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
LINES: 33
RANGES: 1-33
PLACES:
- 3 | When a command needs an answer, print its decision request instead of the ordinary result block. | "a wait code print no block (`status --stop` of a wait code prints its `DECISION NEEDED:` line instead)."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md
LINES: 13
RANGES: 1-13
PLACES:
- 11 | A blocking finding remaining after the retry stops approval and asks the approver to decide. | "refuse with `E-ITER-REVIEW-BLOCKING` and one `DECISION NEEDED:` line: only the approver decides."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
LINES: 7
RANGES: 1-7
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/snapshot.md
LINES: 9
RANGES: 1-9
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md
LINES: 12
RANGES: 1-12
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/__init__.py
LINES: 0
RANGES: none (empty file)
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
LINES: 612
RANGES: 1-500, 501-612
PLACES:
- none
