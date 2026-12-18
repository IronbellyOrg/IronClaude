
## Position-Bias Mitigation

Pass 1 evaluated the cards in input order (reviewer-1-card, reviewer-2-card, reviewer-3-card); pass 2 in reverse order (reviewer-3-card, reviewer-2-card, reviewer-1-card). Both passes hold all 30 criterion IDs for every card. Four criteria disagreed; each was re-evaluated with both passes' evidence side by side (the reconciliation rows in scoring-record.json carry pass_1_evidence and pass_2_evidence copied exactly).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CLR-1 | reviewer-1-card | NOT MET (two grades for A1) | MET (the hedge is an explicit condition) | DISAGREE | NOT MET (a finding should state one grade; conceded by the V1 advocate, round-2-advocate-1.md:8) |
| INV-2 | reviewer-2-card | MET (v2:30 finished versus working baseline) | NOT MET (a list of plan tests only) | DISAGREE | MET (the evidence is specific) |
| CORR-1 | reviewer-3-card | MET | NOT MET (R3 and R5 overstated) | DISAGREE | MET (overstated wording of true statements; no false citation found) |
| INV-1 | reviewer-3-card | NOT MET | MET (empty worker-list at v3:10) | DISAGREE | NOT MET (incidental fixture evidence, not a boundary analysis) |

Disagreements re-evaluated: 4. Final verdicts that differ from pass 1: 0. Final verdicts that differ from pass 2: 4 of 4 (pass 2 flipped in each case). No criterion was averaged; only final verdicts are summed (by the validator).

## Margin and tiebreaker

- Eligibility: all three cards meet the edge-case floor (each invariant subtotal is at least 1 of 5; see the validated floor table), so all enter ranking.
- Margin: the top two combined scores (reviewer-1-card and reviewer-3-card) differ by about 0.006, which is below the 0.05 threshold, so the tiebreaker protocol (scoring-protocol.md A.4) applies. reviewer-2-card is about 0.10 behind and out of contention.
- Level 1, debate performance (points won in Step 2, from the scoring matrix in debate-transcript.md; merge outcomes are not counted for any card): reviewer-3-card won 7 of 20 points (S-001, S-004, C-002, C-003, C-006, X-001, X-002 = 35%); reviewer-1-card won 3 (S-002, S-003, C-008 = 15%); reviewer-2-card won 2 (C-005, C-007 = 10%). The gap between the top two is 20 percentage points, well beyond 5%, so level 1 decides.
- Tiebreaker applied: Yes (level 1). Selected base: reviewer-3-card (opus:refactorer), consistent with `selected_base` in the validated block.

## Selection Rationale

reviewer-3-card ties reviewer-1-card on the qualitative total and trails it by a hair on the quantitative layer, because it references fewer spec acceptance lines (it left out the type-check and git-status lines) while reviewer-1-card carries one self-contradiction. Level 1 of the tiebreaker goes to reviewer-3-card because the debate settled more points in its favour, mainly the grade questions on the Task 4 acceptance line (C-002, X-001) and the scan() helper (C-003, X-002), plus the narrowing of the replay-wording points (C-006). The merged verdict is a union of all three cards, so the choice of base fixes the skeleton (finding structure and grading style), not the content.

### Strengths to Preserve from Base (reviewer-3-card)
1. R2: the internal contradiction between the Task 4 acceptance line and the plan's own prescribed code (plan lines 20, 79, 85, 106), with a concrete rewording.
2. R3: the missing per-row rule argument in the Task 2 scan() helper, with a concrete fix.
3. Its verified_ok set that no other card made: dependency order 1 -> 2 -> 4, 3 -> 4, 4 -> 5 -> 6 -> 7; no test pins the wording that changes; a defaulted `cleaned` keeps keyword-built Row helpers valid; the keep-incomplete cases already pass; allowed-file scope.
4. Its honesty about the unchecked fixture route, which the debate then closed with a run.

### Strengths to Incorporate from Non-Base Variants
1. From reviewer-1-card: the A1 repair route through the classify helpers and `report.to_json` (U-008), proven by a run in this debate; the premise chain behind Part A (U-001); the interaction with changes.detect (U-002); the live-payload arithmetic (U-003); the A2 observation that an existing in-file precedent edits a row after scan().
2. From reviewer-2-card: Q1's plain statement of the Missing finding, Q3 (no requirement ids in the plan, a Note), and the type-verification gap (C-007, now Medium).
3. From the debate: INV-003 (cleaned can swallow a real change on a row whose contract was read) and INV-004 (no planned case for a repeated gone source), plus the local-ruff-versus-pinned-ruff Note.

## Scoring record validation

Recorded at the end of Step 3 in the same folder: render exit 0 (rendered-scoring-block.md, render-stderr.txt), then `--report` on this file; only that final exit 0 produced validated-scoring.json. See the section below for the exit status.
