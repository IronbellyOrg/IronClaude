FILE: src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
LINES: 179
RANGES: 1-179
PLACES:
- 42 | decisions | "STOP `E-COMMIT-REFUSED reason=bulky-evidence-cited` with the owner choices and append nothing."
- 58 | decisions | "Every `E-COMMIT-REFUSED` stop lists the owner choices: `abandon` always, `adopt` only when `vcs resolve-check` allows it"
- 79 | question | "The person answers in chat, the executor records the answer, and nobody edits a file by hand."
- 86 | decisions | "With `status: ok`, `abandon` is always offered; `adopt` only when `choices` holds it"
- 89 | question | "Except under `--unattended`, the STOP message waits for the person"
- 91 | question | "tell the person to check that no git or hook process is running in this worktree, and ask again afterwards."
- 96 | question | "record nothing, list the displayed keys and show the STOP again."
- 100 | question | "record nothing, redisplay the STOP and ask again."
- 105 | question | "If the reply cannot be written that way, ask for a short scoped reply; never invent a quote."
- 145 | decisions | "then STOP `E-COMMIT-REFUSED reason=<reason>` with the owner choices."
- 147 | question | "Until an owner answer is recorded, this run calls neither `stage-plan` nor reconcile again, even when every file was repaired."
- 149 | decisions | "STOP `E-COMMIT-REFUSED reason=bulky-evidence-cited` with the owner choices."
- 151 | decisions | "Append `reason=bulky-evidence` and STOP `E-COMMIT-REFUSED reason=bulky-evidence` with the owner choices."

FILE: src/superclaude/skills/sc-implement-protocol/refs/evidence.md
LINES: 49
RANGES: 1-49
PLACES:
- none

FILE: src/superclaude/skills/sc-implement-protocol/refs/ledger.md
LINES: 268
RANGES: 1-268
PLACES:
- none

FILE: src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
LINES: 96
RANGES: 1-96
PLACES:
- 86 | question | "Only after the operator confirms the original run has stopped: read the token in `<package>/.archiving/owner`"
- 86 | question | "Only after the operator confirms the original run has stopped, remove exactly that directory"

FILE: src/superclaude/skills/sc-implement-protocol/refs/qa.md
LINES: 386
RANGES: 1-386
PLACES:
- 247 | decisions | "Next: `fix` \| `ruling` \| `resume`"
- 254 | question | "Before asking, explain the task id, unmet AC/finding and current outcome, proposed acceptance, reason and cost-if-wrong"
- 254 | question | "If confirmation or scope is unclear, ask one targeted question and keep the task blocked."

FILE: src/superclaude/skills/sc-implement-protocol/refs/retry.md
LINES: 526
RANGES: 1-500, 501-526
PLACES:
- 14 | decisions | "HALT `E-HALT-QA` (existing code, existing `fix \| ruling \| resume` options)"
- 127 | decisions | "A dispute is the operator's call (Ruling path, `refs/qa.md`)."

FILE: src/superclaude/skills/sc-implement-protocol/refs/unattended.md
LINES: 160
RANGES: 1-160
PLACES:
- none

FILE: src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py
LINES: 610
RANGES: 1-500, 501-610
PLACES:
- 297 | question | "exists; never reclaimed automatically. Confirm the owner stopped, then "
