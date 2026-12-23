# Merge Log

## Metadata

- Base: `variant-2-original.md` (reviewer-2-card, qa)
- Other variant (reference): `variant-1-original.md` (reviewer-1-card, analyzer), plus the orchestrator-checked probe findings INV-006 and INV-007
- Executor: merge-executor
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/reflect/pre-designSpecR1-20261222230433/adversarial/adversarial/refactor-plan.md`
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/reflect/pre-designSpecR1-20261222230433/adversarial/merged-output.md`
- Changes planned: 19
- Changes applied: 19
- Changes skipped: 0
- Changes failed: 0
- Status: complete
- Timestamp: 2026-12-23T00:03:00Z

## Changes Applied

| # | Finding | Status | What was done | Provenance |
|---|---------|--------|---------------|------------|
| 1 | F1 | applied | Reworded size-fit finding (blocking) copied into the findings block; repair note copied | both cards (C-001) |
| 2 | F2 | applied | Phase check finding (blocking) and repair note copied | both cards (C-002) |
| 3 | F3 | applied | Export finding (blocking) and repair note, including the carrier through Tasks 5, 11 and 13, copied | both cards plus probe INV-005 (C-004) |
| 4 | F4 | applied | Task 9 wording contradiction (blocking) and repair note copied | qa card F2 (C-008) |
| 5 | F5 | applied | Known measure finding (blocking) and repair note copied | qa card F9 (C-011) |
| 6 | F6 | applied | AST check finding (blocking) and repair note copied | probe INV-006, orchestrator-checked |
| 7 | F7 | applied | Reason carrier finding (blocking) and repair note copied | probe INV-007, orchestrator-checked |
| 8 to 18 | F8 to F18 | applied | Eleven Medium findings (non-blocking) and their repair notes copied in plan order | C-003, C-005, C-006, C-009, C-010, C-013, INV-002, INV-003, INV-015, INV-012, INV-021 |
| 19 | F19, F20 | applied | Two Notes (MINOR) and their repair note copied | C-007, C-012 |

Rulings carried as written in the plan: C-013 is Medium (F13); X-003 is carried only as a bullet of Task 15, Medium (F12). Both are inside the copied findings and repair notes.

Merged-card parts written: four header lines of the base with the persona, model_class, model and model_observed values given in the task; Summary (verdict FAIL, F1 to F7 one clause each, F8 to F18 Medium, F19 and F20 Notes, need for repairs plus another review, sufficiency item, what was not checked); findings block (byte-identical to the plan); Repair notes; Dropped findings. A `<!-- Source: ... -->` comment sits before each section, outside the fence.

## Post-Merge Validation

- Structure: the four headings `## Summary`, `## Findings block`, `## Repair notes`, `## Dropped findings` are present, in that order, at one level. The three provenance comments are at the top of the file.
- Internal references: every `F<number>` named in the Summary (F1 to F20) and in the Repair notes (F1 to F20) exists as an id in the findings block (ids F1 to F20).
- Byte copy: the lines between the fences of the merged card and of the plan compared equal with `cmp` (BLOCK_IDENTICAL).
- JSON: `jq` run on the 20 lines between the fences parsed every line; 20 of 20 carry id, severity, blocking, category, lens, claim, refs and citations.
- Contradictions: none introduced. The Summary counts (7 blocking, 11 Medium, 2 Notes) match the block (blocking true for F1 to F7, MAJOR non-blocking F8 to F18, MINOR F19 and F20).
- No em dash or en dash characters in the merged card.

## Summary

- Planned: 19
- Applied: 19
- Failed: 0
- Skipped: 0
