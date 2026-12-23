# Merge Log

## Metadata

- Base: `variant-1-original.md` (reviewer-1-card, analyzer)
- Incorporated variant: `variant-2-original.md` (reviewer-2-card, qa), reference only
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/reflect/pre-designSpec-20261222215123/adversarial/adversarial/refactor-plan.md`
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/reflect/pre-designSpec-20261222215123/adversarial/merged-output.md`
- Executor: merge-executor
- Changes planned: 16
- Changes applied: 16
- Changes failed: 0
- Changes skipped: 0
- Status: complete
- Timestamp: 2026-12-22T22:50:56Z

## Changes Applied

| # | Status | What was done | Provenance tag |
|---|--------|---------------|----------------|
| 1 | applied | Merged F1 (extended base F1) is in the findings block, byte for byte from the plan. The second exact-key pin and the "48" correction are in the F1 repair note. | Source: base F1 plus probe INV-004, INV-008, INV-011 |
| 2 | applied | Merged F2 (base F2 plus reviewer-2 F1) is in the block. The old-key clause and the shrink order are in the F2 repair note. | Source: base F2, reviewer-2 F1 |
| 3 | applied | Merged F3 (base F4 plus reviewer-2 F2) is in the block, with the Task 9 acceptance bullet in the F3 repair note. | Source: base F4, reviewer-2 F2 |
| 4 | applied | Merged F4 (narrowed base F3) is in the block; only the early-return half remains. | Source: base F3 narrowed, probe INV-012 |
| 5 | applied | Merged F5 (base F5) is in the block. | Source: base F5 |
| 6 | applied | Merged F6 (reviewer-2 F5) is inserted after F5. | Source: reviewer-2 F5, probe INV-014 |
| 7 | applied | Merged F7 (reviewer-2 F6) is inserted after F6. | Source: reviewer-2 F6 |
| 8 | applied | Merged F8 is in the block as MAJOR non-blocking (Medium), with the I/O point. | Source: base F9, reviewer-2 F4 |
| 9 | applied | Merged F9 is in the block as Medium, with the literal `view.<name>` and `<=` text. | Source: base F6 |
| 10 | applied | Merged F10 is in the block as Medium. The dissent is kept in the plan, not in the card. | Source: base F7, judge ruling |
| 11 | applied | Merged F11 is in the block as Medium. | Source: base F8 |
| 12 | applied | Merged F12 is in the block as Medium. | Source: reviewer-2 F7 |
| 13 | applied | Merged F13 is in the block as a Note (MINOR). | Source: base F10 |
| 14 | applied | Merged F14 is in the block as a Note (MINOR) and says no advocate confirmed it. | Source: probe observations |
| 15 | applied | `## Summary` written: verdict FAIL, seven blocking findings (F1 to F7), five Medium (F8 to F12), two Notes (F13, F14), the need for a second review with the INV-016 reason, and what was not checked. No "Drift 8" line. | Source: plan change #15 |
| 16 | applied | `## Repair notes` holds the twelve bullets F1 to F12, copied from the plan. | Source: plan change #16 |

Also copied as the plan directs: `## Dropped findings` (two bullets). The header lines are the four required by the task, and the provenance comments sit at the top and before each section, outside the fenced block.

## Post-Merge Validation

- Structure: the headings are `## Summary`, `## Findings block`, `## Repair notes`, `## Dropped findings`, in that order, each preceded by a `<!-- Source: ... -->` comment. The three provenance comments are at the top. No HTML comment is inside the fence.
- Byte-for-byte copies: `diff` against the plan reports no difference for the fenced block (plan lines 128 to 143), the repair notes (147 to 158) and the dropped findings (162 to 163).
- Internal references: the F numbers mentioned in Summary and Repair notes are F1 to F14. The findings block holds F1 to F14. Every reference resolves.
- Contradictions: none introduced. The Summary grades match the block (F1 to F7 blocking true, F8 to F14 blocking false; F13 and F14 MINOR). The "Drift 8" line is absent (0 matches).
- JSON check with `jq`: the lines between the fences number 14, each parses, and `jq -e -s` returned true for 14 objects that all have `id`, `severity`, a boolean `blocking`, `category`, `lens`, `claim`, `refs` and `citations`.

## Summary

- Planned: 16 changes. Applied: 16. Failed: 0. Skipped: 0.
- Not checked: no test, sweep or live screen was run; this merge only copies and assembles the plan's text.
