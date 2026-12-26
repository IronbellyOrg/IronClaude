FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
LINES: 91
RANGES: 1-91
PLACES:
- 32 | Approve running the step that writes to ClickUp through the tool's permission question. | "the tool asks the person before it runs"
- 39 | Choose a previous iteration's handoff folder or choose to skip its review when no previous iteration is known. | "the run stops and says to pass `--previous <dir>` or `--previous none`."
- 53 | Approve the preview, choosing whether to create new items, settle old items, and include individual hand-made actions. | "then the question (approve the preview), the approval lines the preview ends with, and what each does"
- 71 | Ask for approval again when the supplied approval is wrong or outdated. | "Nothing was written; ask the approver again with the current preview"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
LINES: 21
RANGES: 1-21
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
LINES: 20
RANGES: 1-20
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
LINES: 1322
RANGES: 1-500, 501-1000, 1001-1322, 44-72, 737-759
PLACES:
- 51 | Present the choice between supplying the previous handoff folder and skipping the previous iteration's review. | "The previous iteration is not known: pass --previous <handoff folder>, or --previous none "
- 64 | Request a fresh approval after the previous approval becomes outdated. | "The approval is for an older preview; read the new preview and approve again"
- 747 | Print the available approval choices, then return a waiting result until an approval is supplied. | "Approval lines the approver may send back, exactly:"
- 758 | Put the instruction to review the preview and supply an approval into the printed result's next step. | "read the preview, then: apply --run {run} --approved"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
LINES: 0
RANGES: none (empty file)
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
LINES: 316
RANGES: 1-316
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
LINES: 206
RANGES: 1-206
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
LINES: 136
RANGES: 1-136
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/items.py
LINES: 398
RANGES: 1-398
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py
LINES: 236
RANGES: 1-236
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py
LINES: 124
RANGES: 1-124
PLACES:
- 33 | Build the approval choices for creating new items, settling old items, or doing both. | "lines.append(f"approved {code} create settle")"
- 41 | Invite approval of individual hand-made actions by adding their action identifiers. | "Add the id of a hand-made action to any line above to approve it too"
- 58 | Present the proposed new items and their full text for approval. | "**{row['action']}**: new {row['kind']} item"
- 77 | Present unresolved stories that need the person's ruling before their old items can be settled. | "Waiting for your word (the rules cannot settle these, so the old item they sit on is left open; "
- 82 | Present the proposed actions on old items, with reasons and comment text, for approval. | "- **{a['id']}** {a['kind']} {one_line(a['name'])}: {a['reason']}"
- 97 | Present the available actions for each related hand-made task for the person to choose. | "- {one_line(h['name'])} ({h['url']}): {h['why']}. Offers: {offers}"
- 121 | Request that the person send back one of the exact approval lines. | "Send one of these lines back exactly, with the same run:"
