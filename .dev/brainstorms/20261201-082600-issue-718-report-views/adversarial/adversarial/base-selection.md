# Base Selection (hybrid scoring: 50% quantitative, 50% qualitative)

Blind labels: A = architect variant, B = analyzer variant, C = backend variant. Raw scoring: `scoring/pass1-forward.md` (order A, B, C) and `scoring/pass2-reverse.md` (order C, B, A), written by two independent scorers.

## Quantitative Scoring (50% weight)

Weights: RC 0.30, IC 0.25, SR 0.15, DC 0.15, SC 0.15. The final value is the mean of the two passes.

| Metric | A pass1 / pass2 | B pass1 / pass2 | C pass1 / pass2 |
|---|---|---|---|
| RC (seed success criteria and constraints addressed, of 10) | 0.850 / 0.850 | 0.850 / 0.850 | 0.900 / 0.900 |
| IC (1 - contradictions / claims) | 0.963 / 0.963 | 1.000 / 0.955 | 1.000 / 1.000 |
| SR (concrete / concrete + vague) | 0.959 / 0.986 | 0.964 / 0.989 | 0.869 / 0.984 |
| DC (resolved internal references) | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| SC (H2 headings / max) | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| quant_score per pass | 0.940 / 0.944 | 0.950 / 0.942 | 0.950 / 0.968 |
| **quant_score (mean)** | **0.942** | **0.946** | **0.959** |

Note: the two passes counted SR differently (pass 1 grep of citations and tokens; pass 2 digit runs). SR barely separates the variants in pass 2; the mean is kept as is. The seed's constraint about installed-primitive paths (no `src/superclaude` paths in installed primitives) was addressed by none of the variants, so RC cannot reach 1.0 for any of them.

## Qualitative Scoring (50% weight): 30-criterion binary rubric with evidence

Both passes agreed on 84 of 90 criterion-variant verdicts. The six disagreements were re-evaluated by the orchestrator against the variant text; the re-evaluation verdict is final.

### Position-bias disagreement log

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| C1 all explicit requirements | B | 1 | 0 | 1 | B gives a trigger for D3 (R-D3-2, "if the owner ever changes scope") and for D4 (R-D4-2, "touching it needs an owner go"); thin, but present |
| K4 no internal contradictions | A | 0 | 1 | 1 | G7 is missing from R-D2-12 and the AT rows, but A states the relaxation rule in Gates ("decision 2 may relax G7"); an omission, not opposing claims |
| K4 no internal contradictions | B | 1 | 0 | 1 | R-D2-9 "can be written earlier" and Decision 1 "recommend No" are a capability and a recommendation, not opposing claims |
| L1 unambiguous | A | 1 | 0 | 0 | R-D2-6 "no live session: unknown" merges absent, unproven and unreadable; the debate settled this unanimously (X-001) |
| E4 count divergence | A | 0 | 1 | 0 | A has no inclusive or exclusive boundary case (no exact-at-cap test); `closed/` and `info/` excluding nothing is not a count case |
| E4 count divergence | C | 0 | 1 | 0 | C's same-number-in-two-repositories case is a collision case, not an off-by-one case; no exact-at-cap test |

Disagreements found: 6. Verdicts changed from at least one pass: 6.

### Final subtotals

| Dimension | A | B | C |
|---|---|---|---|
| Completeness (5) | 5 | 5 | 5 |
| Correctness (5) | 5 | 5 | 5 |
| Structure (5) | 5 | 5 | 5 |
| Clarity (5) | 4 | 3 | 5 |
| Risk Coverage (5) | 5 | 1 | 4 |
| Invariant and Edge Case Coverage (5) | 4 | 3 | 4 |
| **criteria met (30)** | **28** | **22** | **28** |
| **qual_score** | **0.933** | **0.733** | **0.933** |

Weak criteria: A lost L1 (ambiguous session text) and E4; B lost L1, L4 (bare FR and stage codes), R1 to R3 and R5 (no likelihood, mitigation or recovery), E3 and E4; C lost R1 (no likelihood or impact) and E4.

### Edge Case Floor Check

Floor: at least 1 of 5. A 4, B 3, C 4. All eligible.

## Combined Scoring

| Variant | quant (x0.5) | qual (x0.5) | Combined |
|---|---|---|---|
| A | 0.942 | 0.933 | 0.938 |
| B | 0.946 | 0.733 | 0.840 |
| C | 0.959 | 0.933 | 0.946 |

C leads A by 0.008 (0.8 points of 100), under the 5% tiebreaker threshold. B is clearly last.

### Tiebreaker protocol (top two within 5%)

- Level 1, debate performance (points won in the Step 2 scoring matrix, `debate/consensus-and-tally.md`): C 10 (S-005, C-002, C-003, C-004, C-005, C-006, C-009, C-010, X-001, X-003); A 9 (S-001, S-002, S-004, C-001, C-011, C-012, C-013, X-002, A-004); B 3. The difference is 1 point of 28 (3.6%), inside 5%, so the next level applies.
- Level 2, correctness criteria met: A 5, C 5. Equal.
- Level 3, input order: A first. **A is the base.**

Honesty note: the margin between A and C is inside scorer noise, and the tiebreaker is a deterministic rule, not a finding that A is better on content. The debate showed the two are complementary (A: structure; C: state contract), so the merge takes C's content into A's structure (see `refactor-plan.md`).

## Selected Base: Variant A (architect)

### Selection rationale

A has the structure that every advocate asked to keep: contract layer and wiring layer, a gate table mapped to each item, a test table with a "runnable today" column, a ranked risk table, `tests/observe/` placement and a shared fixture. Its content flaws (session text, writer detection, D1 key, D3 and D4 questions) were each conceded in the debate and each has a drop-in fix from C or B.

### Strengths to preserve (from A)

Gate table G1 to G8 with per-item mapping; contract and wiring layers; test table with readiness and kind; risk table; shared fixture; one view builder plus one render function; decision blocks with answer lines; narrow-or-split decision; restore left with issue 720.

### Strengths to incorporate (from B and C)

From C: repository-qualified issue key; unreadable-input rule; decision-continuity requirement and test; four session displays; exact session-id match; link validation apart from text cleaning; interrupted-publication check; D4 compare, approve, apply, compare again with a separate write go; "ask only the next applicable question"; no D3 or D4 question now. From B: root-cause opening and build order; `human_assignee` named and never inferred from `assignees`; `session_id`-only record; cap value left to the owner; the sentence on what D3 adds beyond FR-46 and issue 719. From the invariant probe: the two HIGH items (INV-001, INV-002) and the MEDIUM items that name a concrete wrong outcome.
