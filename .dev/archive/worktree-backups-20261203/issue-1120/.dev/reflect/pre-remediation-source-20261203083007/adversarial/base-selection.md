# Base Selection

Variants: V1 = reviewer-1 card (analyzer, sonnet class), V2 = reviewer-2 card (qa, haiku class), V3 = reviewer-3 card (refactorer, opus class).

## Quantitative Scoring (50% weight)

Requirement units for RC: the 21 coverage-matrix rows (coverage-matrix.txt:2-22) plus three source spans the matrix omits (source.md:20, :34, :49) = 24. A unit counts when the card states a verdict on it (by ID or by an explicit range such as "INF-001, 003, 004 ... 021").

| Metric | Weight | V1 | V2 | V3 | Computation |
|--------|--------|----|----|----|-------------|
| Requirement coverage (RC) | 0.30 | 0.458 | 1.000 | 0.417 | V1 11/24 (INF-001..007, 011, 014, 015, 016); V2 24/24 (all 21 rows + :20, :34, :49); V3 10/24 (INF-008, 009, 010, 012, 013, 017..021) |
| Internal consistency (IC) | 0.25 | 1.000 | 1.000 | 0.933 | V3: 1 contradiction in ~15 claims ("the only way out is ... read all identity lines" vs a second, fixture-based way in the same row and verdict) |
| Specificity ratio (SR) | 0.15 | 0.95 | 0.92 | 0.96 | Concrete (file:line, counts, named tests) vs vague markers; all three are citation-dense; V2's finding 1 repair is the vaguest sentence |
| Dependency completeness (DC) | 0.15 | 1.000 | 1.000 | 1.000 | Every "finding N" / INF cross-reference resolves inside each card |
| Section coverage (SC) | 0.15 | 0.833 | 1.000 | 0.667 | H2 sections 5 / 6 / 4 (grep '^## ') |
| **Quant score** | | **0.805** | **0.988** | **0.752** | |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

CEV verdicts below; "M" = MET, "N" = NOT MET, with the evidence that decided it.

### Completeness (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| All explicit source requirements | N: no verdict on source.md:34 | M: card:14 and coverage line 20 | N: no verdict on source.md:34 |
| Edge cases and failure scenarios | M: unchecked path, card:13 | M: card:13 | M: card:12 |
| Dependencies/prerequisites | M: helper dependency card:14 | N: missed the squash helper gap | M: card:13 |
| Success criteria defined | M: verdict card:38 | M: card:36 | M: card:37 |
| Out of scope stated | M: "nothing run" card:7 | M: card:36 | M: card:37 |

### Correctness (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| No factual errors | N: count-past-root setup claimed workable (card:13); refuted by F1 | M | N: "the only way out" (card:12); both repairs refuted |
| Feasible approaches | N: proposed setup infeasible | M: direction (reach and fail an identity read) survived | N: option 1 unsafe (D17), option 2 infeasible |
| Terminology consistent | M | M | M |
| No internal contradictions | M | M | N: see IC |
| Claims supported by evidence | M | M | M |

### Structure (5 criteria)

All three: MET on all 5 (ordered findings table with file:line, grade and evidence columns; consistent H2 depth; coverage and verdict separated; numbered cross-references; follows the reviewer-card convention). 5 / 5 / 5.

### Clarity (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| Unambiguous language | M | M | N: card:12 states one way out, then two |
| Concrete | M | N: finding 1 repair names no mechanism (card:13) | M |
| Sections purposeful | M | M | M |
| Terms defined on first use | M | M | M |
| Actionable next steps | N: verdict names no plan edit (card:38) | N: verdict names no plan edit (card:36) | M: card:37 gives plan edits |

### Risk Coverage (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| >=3 risks assessed | M: R1, R2, R3 (card:16, :25) | N | M: R3, R4, R5 (card:19-21) |
| Mitigation per risk | M | N | M |
| Failure modes / recovery | M: differs escalates, writes nothing (card:16) | N | M: R5 ordering (card:21) |
| External dependencies | M: GitHub rebase preserves %at/%s (R1) | N | N |
| Monitoring/validation mechanism | M: call-count cross-check (card:21) | M: per-task acceptance assessment (card:22-24) | M: call-count check (card:25) |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| Collection boundaries | M: K versus history depth (card:13) | N | M: "runs past the root" boundary (card:12) |
| State interactions across components | M: MARK_AT read only at 387 (card:23) | N | M: doc vs script wording (card:14-17) |
| Guard condition gaps | M: identity guard (card:13) | M: card:13 | M: card:12 |
| Count divergence | M: call count 8 (card:21) | M: "exact call count" (card:24) | M: card:25 |
| Interaction effects | M: test at 2265 still passes (card:24) | M: Tasks 2/3 before 5/6 (card:20) | M: R5 (card:21) |

### Qualitative Summary

| Dimension | V1 | V2 | V3 |
|-----------|----|----|----|
| Completeness | 4 | 4 | 4 |
| Correctness | 3 | 5 | 2 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 3 | 4 |
| Risk Coverage | 5 | 1 | 4 |
| Invariant & Edge Case | 5 | 3 | 5 |
| **Total / 30** | **26 (0.867)** | **21 (0.700)** | **24 (0.800)** |

### Edge Case Floor Check

V1 5/5, V2 3/5, V3 5/5: all eligible (floor 1/5).

## Position-Bias Mitigation

Pass 1 in input order (V1, V2, V3); pass 2 in reverse order (V3, V2, V1) over the same 30 criteria. Disagreements found: 1 (Clarity "unambiguous language" for V3: MET in pass 1, NOT MET in pass 2 after reading V1 and V2 first). Re-evaluation with both pieces of evidence: NOT MET (card:12 says "The only way out is ..." and then offers a second way). Verdicts changed: 1. Limitation: both passes were run by the orchestrator in one context, not by two independent evaluators.

## Combined Scoring

| Variant | Quant (x0.5) | Qual (x0.5) | Final |
|---------|--------------|-------------|-------|
| V1 | 0.4025 | 0.4335 | 0.836 |
| V2 | 0.4940 | 0.3500 | 0.844 |
| V3 | 0.3760 | 0.4000 | 0.776 |

Top two: V2 0.844, V1 0.836; margin 0.008 (< 0.05): tiebreaker applied.
- Level 1, debate performance (sole wins in the scoring matrix): V2 7 (S-002, C-003, C-005, C-007, C-008, X-001, X-002), V3 3 (S-001, C-004, C-006), V1 0 (shared only: C-002, C-009). V2 wins by more than 5%.
- Tiebreaker applied: Yes (level 1).

## Selected Base: Variant 2 (reviewer-2 card, qa, haiku class)

**Selection rationale**: highest combined score after the level-1 tiebreaker; the only card with no factual error and no refuted repair (Correctness 5/5); full requirement coverage, including the source.md:34 gap no other card raised; its repair direction for the blocker (the fixture must reach and fail an identity read) is the one that survived the debate.

**Strengths to preserve**: finding 1's grade and INF-016 framing; the source.md:34 finding (regraded Medium); the matrix-extraction note; the per-task acceptance-check assessment; the Task 6 comment-scope note.

**Strengths to incorporate**:
- From V1: why test 5 passes today (`same_sets 100` three-dot read fails, branch-landed.sh:151, :191); R1/R2 notes; the squash helper gap (Medium); Task 8 grep has no concrete pattern.
- From V3: the wrapper cannot inject failures today (test:383-394); design-doc lines 77, 429, 617, 632 and the second phrase of 332; R3-R5 closures; concrete plan-edit style.
- From the debate and the invariant probe: the `FAKE_GIT_FAIL_REV={head}~1` repair on the 3-commit rebase setup (V2 R2, V3 R2); explicit rejection of read-every-pair-first and count-past-root; the new Blocking finding on test 4 (INV-001); the ruff format gap (V2 R2); INV-011 regrade to Medium; INV-008 date-per-commit condition; INV-005 and INV-007 notes.
