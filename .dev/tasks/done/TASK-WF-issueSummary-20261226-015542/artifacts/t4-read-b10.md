FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-recommend/SKILL.md
LINES: 417
RANGES: 1-417
PLACES:
- 35 | decisions | "Multiple prompt blocks are only for genuinely different requested outcomes or justified machinery needs, each with a one-line disambiguator."
- 61 | question | "If the objective or tasklist format genuinely remains ambiguous, ask one clarifying question and stop."
- 91 | question | "A genuinely missing required input needs clarification, not a guessed replacement."
- 148 | question | "Uncertain ownership of a same-named custom override needs clarification, never automatic deletion or rejection."
- 162 | question | "| User request is too vague to enumerate against | Ask one clarifying question. Do not emit a recommendation built on a guess. |"
- 255 | question | "a missing required input needs clarification or an explicit not-ready limitation, not an unqualified runnable promise."
- 256 | question | "If a stronger project rule conflicts with the requested authority ceiling, disclose the conflict and stop for clarification;"
- 274 | decisions | "For every candidate, return:"
- 307 | question | "the user confirms readiness before the with-resource runs."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md
LINES: 98
RANGES: 1-98
PLACES:
- 98 | decisions | "If after tie-breaking there are still two genuinely-different-approach candidates, emit both as multi-path prompts with a one-line disambiguator on each."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md
LINES: 140
RANGES: 1-140
PLACES:
- 62 | decisions | "If the search returns multiple credible candidates, list the top 3 with a one-line \"pick this if...\" disambiguator."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-recommend/refs/surface-enumeration.md
LINES: 99
RANGES: 1-99
PLACES:
- 53 | question | "Uncertain same-name custom ownership needs clarification, not blanket rejection/deletion."
- 64 | question | "| Custom override ownership is uncertain | Ask one targeted clarification; do not delete, reinstall or silently substitute |"
- 97 | decisions | "Carry at most three candidates into output construction: one primary, at most two genuinely distinct net-value alternatives."
- 99 | question | "If the complete objective remains ambiguous, ask one useful question about the desired deliverable or input format."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/__init__.py
LINES: 0
RANGES: none (empty file)
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/cost-profile.yaml
LINES: 82
RANGES: 1-82
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md
LINES: 253
RANGES: 1-253
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md
LINES: 180
RANGES: 1-180
PLACES:
- 70 | decisions | "If `--remediate`, offer Tier 3 task to either (a) backfill spec to authorize, or (b) revert the drift."

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md
LINES: 441
RANGES: 1-441
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/input-resolution.md
LINES: 96
RANGES: 1-96
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/ops-integration.md
LINES: 287
RANGES: 1-287
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md
LINES: 155
RANGES: 1-155
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md
LINES: 177
RANGES: 1-177
PLACES:
- none

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md
LINES: 188
RANGES: 1-188
PLACES:
- 30 | question | "1. Surface the opt-in prompt below (plan-route steps only). `yes` proceeds; anything else, including an ambiguous answer, is `no`."
- 69 | decisions | "Drift items need a per-item backfill-or-revert decision;"
- 85 | question | "Findings or a blocker → surface them and ask \"refactor the plan before running, or proceed as-is? [refactor / proceed]\";"
- 109 | decisions | "The user decides whether to revert, patch, or accept."
- 115 | question | "The user answers yes/no; ambiguous responses are treated as \"no\""
- 131 | decisions | "Drift items (authorize-or-revert per item):"
- 136 | question | "Proceed with sc:workflow?  [yes / no]"
- 177 | decisions | "User picks per item: (a) backfill spec to authorize, or (b) revert the drift"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/report-template.md
LINES: 243
RANGES: 1-243
PLACES:
- 49 | decisions | "What each answer does: <one line per decision the report leaves to a person, saying what each answer would do; write \"No answer needed.\" when none is open>"

FILE: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md
LINES: 120
RANGES: 1-120
PLACES:
- none
