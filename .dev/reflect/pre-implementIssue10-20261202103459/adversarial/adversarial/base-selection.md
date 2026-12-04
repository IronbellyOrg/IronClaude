# Base Selection

## Quantitative Scoring (50% weight)

Source requirements: no formal IDs; section-level topic matching against the ten content topics C-001 to C-010 of diff-analysis.md. The metrics are computed by the orchestrator from the card text (reading, not an LLM judge call).

| Metric | Weight | Variant 1 | Variant 2 | Variant 3 |
|---|---|---|---|---|
| Requirement coverage (topics raised / 10) | 0.30 | 0.60 (C-001, 002, 003, 005, 008, 009) | 0.40 (C-001, 002, 004, 010) | 0.70 (C-001, 002, 003, 004 as a Note, 006, 007, 008) |
| Internal consistency (1 - contradictions / claims) | 0.25 | 1.00 | 0.89 (one table-against-text severity mismatch, X-002) | 1.00 |
| Specificity ratio | 0.15 | 0.90 | 0.85 | 0.90 |
| Dependency completeness (resolved references / references) | 0.15 | 1.00 | 1.00 | 1.00 |
| Section coverage | 0.15 | 1.00 | 1.00 | 1.00 |
| **quant_score** | | **0.865** | **0.770** | **0.895** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Two independent passes (Pass 1 order 1, 2, 3; Pass 2 order 3, 2, 1), each scoring 30 criteria per variant with Claim-Evidence-Verdict cells. Full per-criterion tables are in the two agent replies; subtotals below.

| Dimension | V1 P1 | V1 P2 | V2 P1 | V2 P2 | V3 P1 | V3 P2 |
|---|---|---|---|---|---|---|
| Completeness | 5 | 5 | 4 | 3 | 5 | 5 |
| Correctness | 5 | 5 | 4 | 4 | 5 | 5 |
| Structure | 5 | 5 | 4 | 4 | 5 | 5 |
| Clarity | 5 | 4 | 2 | 2 | 5 | 4 |
| Risk coverage | 5 | 5 | 5 | 5 | 5 | 5 |
| Invariant and edge-case | 5 | 5 | 5 | 5 | 4 | 4 |
| Total (of 30) | 30 | 29 | 24 | 23 | 29 | 28 |

### Edge Case Floor Check

Invariant and edge-case coverage: V1 5/5, V2 5/5, V3 4/5. Floor is 1/5; all three are eligible.

## Position-Bias Mitigation

Disagreements between the passes: three criterion-variant pairs.

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| C3 (dependencies and prerequisites) | V2 | MET (R2-F2: tracking step before the diff check) | NOT MET | MET | R2-F2 names a prerequisite step that must come before the check, which is a prerequisite cited with evidence |
| L4 (terms defined on first use) | V1 | MET ("RP-1 cited by path") | NOT MET | NOT MET | citing a file by path is not defining a term; no definition cited |
| L4 (terms defined on first use) | V3 | MET (same evidence) | NOT MET | NOT MET | same reason |

disagreements_found: 3; verdicts_changed: 2 (V1 L4 and V3 L4 resolved to NOT MET against Pass 1).

Final qualitative totals: V1 29, V2 24, V3 28.

## Combined Scoring

| Variant | quant (0.50) | qual (0.50) | variant_score |
|---|---|---|---|
| Variant 1 (analyzer) | 0.865 | 29/30 = 0.9667 | 0.9158 |
| Variant 2 (qa) | 0.770 | 24/30 = 0.8000 | 0.7850 |
| Variant 3 (refactorer) | 0.895 | 28/30 = 0.9333 | 0.9142 |

Ranking: V1 0.9158, V3 0.9142, V2 0.7850. Margin between the top two: 0.0017 (0.2%), inside the 5% tiebreaker band.

### Tiebreaker

- Level 1 (debate performance, points won in the Step 2 scoring matrix, final Round 2 picks): V3 4 (C-001, C-003, C-006, C-007), V2 3 (X-001, C-004, C-005), V1 2 (X-002, C-009). V3 beats V1 by 2 points, so Level 1 decides.
- Tiebreaker applied: yes (level 1). Evidence: points won, V3 4 against V1 2.

## Selected Base: Variant 3 (reviewer 3, refactorer, opus class)

**Selection rationale.** Variant 3 won the tiebreaker on debate performance after a 0.2% score margin, and it carries the widest topic coverage (7 of 10 topics) and the only findings on stale state (C-006) and step ordering (C-007).

**Strengths to preserve.** Its two Blocking findings with the testable fixes (R3-F1, R3-F2), the Medium findings on ordering and stale state (R3-F3, R3-F4, R3-F5), and the end-to-end ban check in its coverage section.

**Strengths to incorporate from the other variants.**
1. From Variant 2: the worktree-against-branch-ref argument for line 42 (U-001) and the empty-range argument that makes R3-F6 a Medium, not a Note (U-002).
2. From Variant 1: the inventory-size point (R1-F6, raised to Medium by the invariant probe as INV-006) and the Constraints-list omission (R1-F5, merged with R3-F7).
3. From the invariant probe: compare the staged diff against HEAD, not the moving ref (INV-002); staging before the rebase (INV-001); reconcile all of Tasks 2 to 4 after a move (INV-003); the sufficiency conclusion (INV-008); the LOW items as Notes (INV-004, 005, 007, 009).
4. Rejected: R1-F4 (extra posting-ban scan in Task 7; all three advocates agreed it is low value) and R2-F4 (concerns the review brief, not the plan).
