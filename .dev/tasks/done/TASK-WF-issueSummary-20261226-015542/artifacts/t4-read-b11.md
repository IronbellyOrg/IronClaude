FILE: src/superclaude/skills/sc-reflect-protocol/SKILL.md
LINES: 2028
RANGES: 1-500, 501-1000, 1001-1500, 1501-2000, 2001-2028
PLACES:
- 391 | Ask whether to accept remediation in an interactive run. | "Acceptance is **interactive** (the yes/no opt-in prompt in `refs/remediation-handoff.md`)"
- 691 | Ask the user when confidence in an actionable recommendation is below 70%. | "confidence ≥0.90 to proceed, 70-89% present alternatives, <70% ask."
- 1001 | Put unresolved human decisions to the user before the calling process continues. | "`needs_human_decision: true` surfaces to user before continuing."
- 1002 | Put findings needing missing evidence or a human decision to the user. | "`needs_human_decision: true` → surface Grounding Gaps to user."
- 1092 | Ask the user to authorize a change or revert it. | "Surface in report with `Authorize-or-revert decision required`."
- 1131 | Offer remediation when a regression is found and remediation was requested. | "unconditionally* triggers a Tier 3 remediation offer in Wave 6 when `--remediate` is set."
- 1159 | Present the unresolved missing-evidence findings marked as requiring human decisions. | "The REPORT.md Grounding Gaps section enumerates each row with the missing-evidence rationale."
- 1178 | Put authorization, reversal, or consolidation choices to the user for duplicated work. | "Drift-mapped → \"authorize-or-revert OR consolidate\""
- 1486 | Stop and ask the user to provide more detail for an underspecified deep review. | "STOP at Wave 0; ask user to add detail"
