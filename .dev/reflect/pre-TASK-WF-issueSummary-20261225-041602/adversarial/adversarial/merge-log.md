# Merge Log

## Metadata

- Base: Variant 1 (`variant-1-original.md`, reviewer 1, analyzer)
- Executor: merge-executor
- Changes applied: 8 of 8
- Status: success
- Timestamp: 2026-12-25T04:45:00Z
- Output path: /home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/reflect/pre-TASK-WF-issueSummary-20261225-041602/adversarial/merged-card.md
- Plan path: /home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/reflect/pre-TASK-WF-issueSummary-20261225-041602/adversarial/adversarial/refactor-plan.md

## Changes Applied

### Change 1: Renumber all findings M1 to M18 and record their origin
- Status: applied
- Provenance tag used: `<!-- Source: Base modified per Change 1 ... -->` on every finding taken from the base, on the origin table and on the findings block
- Validation: the card has 18 headlines M1 to M18 in order, an origin table with 18 rows, and a findings block that is byte for byte equal to `merged-findings-block.txt` (checked with `cmp`).

### Change 2: Merge Variant 2's finding into M5 (from Variant 2)
- Status: applied
- Provenance tag used: `<!-- Source: Base modified per Change 1 (id); Variant 2 per Change 2 (same defect, citations and repair) -->`
- Validation: M5 keeps the base's three bullets and adds one line with reviewer 2's citations (plan:139, plan:154, plan:31, plan:160, spec lines 83-84) and its repair in its own words.

### Change 3: Keep M2 at full scope and widen it (from the invariant probe, INV-003)
- Status: applied
- Provenance tag used: `<!-- Source: Base modified per Change 1 (id) and Change 3 (kept at full scope and widened, invariant probe INV-003) -->`
- Validation: M2 states the finding as the plan words it, says that both advocates narrowed it to stashes (with one quote from each, taken from `round-2.md`), gives the reason the card does not, and ends with the repair of Change 3.

### Change 4: Widen M1, M3 and M7 with what their repairs must cover (from the invariant probe)
- Status: applied
- Provenance tag used: `<!-- Source: Base modified per Change 1 (id) and Change 4 (repair, invariant probe INV-002) -->` on M1, the same with INV-001 on M3 and with INV-007 on M7
- Validation: each of M1, M3 and M7 has one sentence from the probe and a "Repair needed" line with the wording of Change 4.

### Change 5: Add M8, the move's preflight misses modified and staged files (from the invariant probe, INV-005)
- Status: applied
- Provenance tag used: `<!-- Source: invariant probe per Change 5 (INV-005; new finding, no reviewer id) -->`
- Validation: M8 follows M7 under "Blocking findings", cites plan:264, plan:26, plan:15 and plan:139, and its origin row says it comes from the probe with no reviewer id.

### Change 6: Regrade F8 and F9 as Medium (M9, M10)
- Status: applied
- Provenance tag used: `<!-- Source: Base modified per Change 1 (id) and Change 6 (regraded Medium) -->`
- Validation: M9 and M10 are under "Findings that do not block (Medium)", each gives the reason for the grade with the advocates' words, and M9 says the false sentence comes from `source.md` line 84.

### Change 7: Keep F6 blocking as M6 and record the orchestrator's decision
- Status: applied
- Provenance tag used: `<!-- Source: Base modified per Change 1 (id) and Change 7 (kept blocking, orchestrator's decision recorded) -->`
- Validation: M6 is under "Blocking findings", records the disagreement, the decision, the code location `remediate.py:1847-1873`, the quote "a close call" and the repair of Change 7.

### Change 8: Add M17 and M18 and widen M15 (from the invariant probe, Medium items)
- Status: applied
- Provenance tag used: `<!-- Source: invariant probe per Change 8 (INV-004; new finding, no reviewer id) -->` on M17, the same with INV-008 on M18, and `<!-- Source: Base modified per Change 1 (id) and Change 8 (widened, invariant probe INV-006) -->` on M15
- Validation: M17 and M18 are the last two Medium findings, and M15 has the added sentence about the template ignore rules and `*.zip`.

## Post-Merge Validation

- Structural integrity: pass. The card has one level-1 heading and six level-2 headings in the required order (grading rule, blocking findings, Medium findings, what was checked, origin, findings block), and nothing follows the findings block. Every blocking finding has at most 9 lines and a "Repair needed" line (8 such lines found); every Medium finding has at most 4 lines. No em dash or en dash is present (searched).
- Internal references: pass. The prose names M1 to M18, and the findings block holds the ids M1 to M18 in order, 18 lines; every id in the prose exists in the block and every id in the block exists in the prose and in the origin table.
- Contradiction re-scan: pass. The verdict paragraph says 18 findings, 8 blocking, 10 Medium, no note and 6 labelled CRITICAL; the block has 18 lines, 8 with `"blocking":true`, 10 with `"blocking":false`, 6 with `"severity":"CRITICAL"` (M1 to M6) and none with `MINOR`.
- Items required by the plan's section "Also required in the merged card": the verdict counts, the statement about Tasks 1 and 2, the repair lines for M4 and M5, the three limits and the two corrections are all present.
- Not done: no git command and no behaviour test was run, as instructed. The citations were copied from the inputs and were not re-read against the plan, the spec or the code.

## Summary

- Planned: 8
- Applied: 8
- Failed: 0
- Skipped: 0
