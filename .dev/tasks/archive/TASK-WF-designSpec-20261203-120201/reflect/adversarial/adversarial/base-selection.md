# Base Selection (Step 3)

## Quantitative Scoring (50% weight)

Computed by `/tmp/quant706.py` (deterministic; run with `uv run python -I`). Source requirements for RC are the 17 plan tasks (the scope both briefs named); a variant "covers" a task when it names it.

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| Requirement coverage (tasks named, of 17) | 0.30 | 0.5294 (Tasks 1 to 9) | 0.6471 (Tasks 4, 5, 8, 10 to 17) |
| Internal consistency (no contradictions found inside either card) | 0.25 | 1.0000 | 1.0000 |
| Specificity ratio | 0.15 | 1.0000 | 1.0000 |
| Dependency completeness (finding ids referenced are defined) | 0.15 | 1.0000 | 1.0000 |
| Section coverage (both cards are one section; normalised) | 0.15 | 1.0000 | 1.0000 |
| **quant_score** | | **0.8588** | **0.8941** |

Limit: with two single-section cards and no vague words, only RC differs; the quantitative layer here measures breadth, not truth.

## Qualitative Scoring (50% weight): additive binary rubric, 30 criteria

Scored by a separate sonnet-class scorer in two passes (pass A input order, pass B reverse order), then one re-evaluation per disagreement (orchestrator summary of the scorer's reply).

| Dimension | V1 pass A | V1 pass B | V1 final | V2 pass A | V2 pass B | V2 final |
|---|---|---|---|---|---|---|
| Completeness (5) | 5 | 5 | 5 | 5 | 5 | 5 |
| Correctness (5) | 5 | 5 | 5 | 5 | 5 | 5 |
| Structure (5) | 5 | 5 | 5 | 5 | 4 | 5 |
| Clarity (5) | 4 | 5 | 5 | 4 | 4 | 4 |
| Risk coverage (5) | 4 | 5 | 4 | 5 | 5 | 5 |
| Invariant and edge cases (5) | 4 | 4 | 4 | 4 | 5 | 4 |
| Total (30) | 27 | 29 | 28 | 28 | 28 | 28 |

Disagreements resolved: V1 R3 (failure modes and recovery) final 0 (the card restates the rule and describes no recovery or detection path); V1 L4 (terms defined) final 1; V2 S5 (review-card conventions) final 1; V2 E4 (count and off-by-one) final 0 (the equality case at the skew constant or the limit is named but not tested). Spot-checks the scorer read: plan lines 24 and 116 (R1-1 holds) and `view.py:204-205` (R2-F10 holds).

qual_score: Variant 1 = 28/30 = 0.9333; Variant 2 = 28/30 = 0.9333.

### Edge Case Floor Check

Both variants score 4 of 5 on invariant and edge-case coverage: eligible as base.

## Position-Bias Mitigation

Two passes were run by the scorer in opposite orders. Disagreements found: 4 criterion-variant pairs; verdicts changed from at least one pass: 4 (V1 R3, V1 L4, V2 S5, V2 E4), each by one re-evaluation citing both pieces of evidence.

## Combined Scoring

| Variant | 0.50 x quant | 0.50 x qual | Final |
|---|---|---|---|
| 1 (analyzer, haiku class) | 0.4294 | 0.4667 | 0.8961 |
| 2 (qa, opus class) | 0.4471 | 0.4667 | 0.9137 |

Margin 1.76 points: inside the 5% band, so the tiebreaker protocol applies.

Tiebreaker level 1 (diff points won in the debate, from the scoring matrix in the transcript): Variant 2 won C-002, C-003, C-004, C-005, C-009 (5); Variant 1 won C-006, C-007, C-008, C-011 (4); the other points were "both needed" or split. Variant 2 has more, and the margin is not within the 5% band as a point share, so level 1 decides. Level 2 (correctness criteria met) was tied 5 to 5 and not needed. Tiebreaker applied: yes, level 1.

## Selected Base: Variant 2 (qa persona, opus class)

Selection rationale: highest combined score (0.9137 against 0.8961) and more debate points won (5 against 4); its slice (Tasks 10 to 17, order and gates) holds the larger share of the missing design behaviour.

Strengths to preserve: the nine-way finding structure with a stated effect for every Blocking item; its "Checked and found correct" list with line numbers.

Strengths to incorporate from Variant 1: R1-1 (Q3 gate; merged with R2-F6), R1-2 (branch header extraction), R1-3 (null semantics, narrowed to the worktree-dependent fields as Variant 1's advocate conceded), R1-4 (reader compatibility test and the wrongly named test), and its Checked-correct list for Tasks 1 to 9.

Strengths to incorporate from the debate and the probe: Q7 gate (Blocking, narrowed from X-002 and C-010); F5 accepted as Blocking by both advocates; INV-001 (Q3 = No leaves a lifecycle word with no producer); INV-002 (Task 16 should depend on Task 14, not Task 15, because Task 15 can end as a stop report).
