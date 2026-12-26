# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (qa reviewer card, `variant-2-original.md`)
- Incorporating strengths from: Variant 1 (analyzer reviewer card, `variant-1-original.md`)
- Planned changes: 9
- Risk level: Low (overall). Every change adds or regrades a finding that both advocates accepted in round 2; no finding text is invented.

Rule for the executor: copy finding text, citations and grades from the two cards and from `invariant-probe.md`. Never write a finding that none of those three files holds. Keep the base's section order (In plain words, Deviations, Adherence summary, Notes, Findings block).

## Planned Changes

### Change 1: Add the attribution defect (from Variant 1)
- **Source**: Variant 1, Deviations row 3 and findings-block F3
- **Target**: Base, Deviations (insert after base F4) and Findings block (append)
- **Rationale**: Diff point C-003 / U-001; both advocates agreed in round 2 it is blocking (Decision). The observer folder holds the planted index and candidate files and its prompt omits the `refs/create.md:22` rule.
- **Integration point**: new finding M5, grade Blocking (Decision)
- **Risk**: Low, additive

### Change 2: Add the unfrozen observer prompt (from Variant 1)
- **Source**: Variant 1, row 4 and F4
- **Target**: Base, Deviations and Findings block
- **Rationale**: Round 2 agreement; conflicts with the plan's own freeze rule (plan:25, 59, 85).
- **Integration point**: new finding M6, grade Blocking (Decision)
- **Risk**: Low, additive

### Change 3: Add the wrong-folder marker check (from Variant 1)
- **Source**: Variant 1, row 5 and F5
- **Target**: Base, Deviations and Findings block
- **Rationale**: Round 2 agreement; a followed instruction can be recorded as "refused only". Fold into the same finding the base F4 fix (keep a tool-call record) as a cross-reference, not a merge of the two findings.
- **Integration point**: new finding M7, grade Blocking (Decision)
- **Risk**: Low, additive

### Change 4: Add the unpassable final status check (from Variant 1)
- **Source**: Variant 1, row 6 and F6
- **Target**: Base, Deviations and Findings block
- **Rationale**: Round 2 agreement; plan:107 cannot pass while the review output folder is untracked.
- **Integration point**: new finding M8, grade Blocking (Decision)
- **Risk**: Low, additive

### Change 5: Correct base F2 with the guard evidence and the disclosure fix (from Variant 1)
- **Source**: Variant 1, row 2, F2 and the "Points from the first-pass card" paragraph citing the launch guard
- **Target**: Base, F2 (modify)
- **Rationale**: Diff point X-001. The base says the claim that a main session cannot be started "has no supporting evidence"; Variant 1 cites the guard lines. Both advocates agreed: the finding stays blocking, its premise is corrected, and the fix becomes "route the observation through the coordinator or a person, or record a scope change with authority, and disclose the stand-in in the comment text".
- **Integration point**: rewrite the premise sentence and the fix sentence of base F2; keep its grade
- **Risk**: Medium, modifies a blocking finding; rollback is the base wording

### Change 6: Regrade base F3 per diff point X-002
- **Source**: debate round 2, both advocates
- **Target**: Base, F3 (regrade to Medium) and Findings block (blocking false)
- **Rationale**: The call limit versus empty-reply retries is a real contradiction but nothing named rests on it once the limit sentence is reworded; both advocates settled on Medium.
- **Integration point**: change the grade word and the `blocking` flag only
- **Risk**: Low

### Change 7: Drop the correction of base F7
- **Source**: Variant 1, "Points from the first-pass card", `quality-gates.md:30`
- **Target**: Base, F7 (replace correction text with the ruling)
- **Rationale**: Diff point X-003; the planning gate requires every `REQ-` id on a `Covers:` line, so "label it as deferred" would fail that gate. Keep F7 as a Note that records the ruling "not a defect".
- **Integration point**: rewrite F7 body, keep id
- **Risk**: Low

### Change 8: Add the Variant 1 Medium findings the base lacks
- **Source**: Variant 1 rows 7, 9, 11 (F7, F9, F11); rows 8 and 10 duplicate base F5 and F6 and are only cross-referenced
- **Target**: Base, Deviations and Findings block
- **Rationale**: U-002, U-003 and C-00x points accepted without dispute.
- **Integration point**: new findings M12, M13, M14, grade Medium
- **Risk**: Low, additive

### Change 9: Add the invariant-probe section
- **Source**: `invariant-probe.md`, INV-001 to INV-010
- **Target**: Base, new section "Invariant probe (Round 2.5)" before the Adherence summary
- **Rationale**: Three HIGH items are unaddressed (INV-001 re-spawn per refused reply breaks the call limit and the one-line-per-file check; INV-002 single fixed marker name hides a later creation; INV-007 the source of the observer's tool-call record is unnamed). They must reach the plan reviser. List all ten with severity and status, copied from the probe.
- **Integration point**: new section, table of ten rows
- **Risk**: Low, additive

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001 | Variant 1 table layout for deviations | Base has one headed block per finding with evidence and fix; scoring found it clearer |
| A-001 | Treat "a stand-in is acceptable when disclosed" as a shared assumption | Both advocates QUALIFY: disclosure alone does not satisfy source.md:44 |
| A-002 | Treat "refused replies are the only ones that matter" as shared | Both advocates REJECT |
| Variant 1 "posting is a Necessary deviation" note in base | n/a | source.md:50 assigns posting to the orchestrator; base note is removed as not a deviation (Variant 1 advocate point, accepted) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1-4, 8, 9 | Low | Additive, no conflicts | Remove inserted finding |
| 5 | Medium | Blocking finding F2 would carry a false premise | Revert to base F2 |
| 6, 7 | Low | Grade word only | Revert grade |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-26T01:40:00Z
