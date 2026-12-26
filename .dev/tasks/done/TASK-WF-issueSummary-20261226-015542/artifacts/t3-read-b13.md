FILE: src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
LINES: 1281
RANGES: 1-500, 501-1000, 1001-1281
PLACES:
- 704 | Choose whether to fix the problem or resume the work. | "return "Next: fix | resume""
- 705 | Choose whether to fix the problem, give a ruling or resume the work. | "return "Next: fix | ruling | resume""

FILE: src/superclaude/skills/sc-init-lite-protocol/SKILL.md
LINES: 88
RANGES: 1-88
PLACES:
- none

FILE: src/superclaude/skills/sc-issue-protocol/SKILL.md
LINES: 257
RANGES: 1-257
PLACES:
- 17 | Wait for approval after planning when the selected mode stops at the plan. | "`worktree` plans and waits for approval."
- 102 | Ask one combined question about supported contradictions, duplicate issues or overlapping work. | "The only user prompt is one combined question"
- 133 | Ask one combined question about contradictions, duplicate issues, overlapping work or proposed dependencies. | "ask one combined question only for a supported contradiction"

FILE: src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md
LINES: 54
RANGES: 1-54
PLACES:
- none

FILE: src/superclaude/skills/sc-issue-protocol/refs/chains.md
LINES: 65
RANGES: 1-65
PLACES:
- 14 | Ask whether to build the implementation plan for a simple bug. | "after the report it offers to build the `/sc:workflow` package; the user accepts"
- 15 | Ask whether to build the implementation plan for a medium bug. | "after the report it offers to build the `/sc:workflow` package; the user accepts"
- 16 | Ask whether to build the implementation plan for a complex bug. | "after the report it offers to build the `/sc:workflow` package; the user accepts"

FILE: src/superclaude/skills/sc-issue-protocol/refs/claim.md
LINES: 231
RANGES: 1-231
PLACES:
- 133 | Stop at the plan boundary until a person approves implementation. | "Level `worktree` stops there until a human approves"

FILE: src/superclaude/skills/sc-issue-protocol/refs/create.md
LINES: 154
RANGES: 1-154
PLACES:
- 92 | Ask about leaving requested secret material out of the draft. | "so the contradiction question is asked."
- 129 | Ask one combined question to settle contradictions, duplicate issues, overlapping work and whether to record each dependency. | "One or more supported contradiction items ask exactly one question (AskUserQuestion), once per run, naming every item"

FILE: src/superclaude/skills/sc-issue-protocol/refs/estimate.md
LINES: 103
RANGES: 1-103
PLACES:
- none

FILE: src/superclaude/skills/sc-issue-protocol/refs/labels.md
LINES: 91
RANGES: 1-91
PLACES:
- none

FILE: src/superclaude/skills/sc-issue-protocol/refs/prepare.md
LINES: 81
RANGES: 1-81
PLACES:
- none

FILE: src/superclaude/skills/sc-issue-protocol/refs/tiers.md
LINES: 68
RANGES: 1-68
PLACES:
- none

FILE: src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py
LINES: 168
RANGES: 1-168
PLACES:
- none

FILE: src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py
LINES: 270
RANGES: 1-270
PLACES:
- none
