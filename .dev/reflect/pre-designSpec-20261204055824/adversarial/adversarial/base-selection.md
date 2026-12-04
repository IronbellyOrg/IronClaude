# Base Selection

Variants: Variant 1 = reviewer 1 card (analyzer, haiku class). Variant 2 = reviewer 2 card (qa, opus class). Scoring was done by the orchestrator (sonnet class, a different class from the opus and haiku debaters, as the judge-class rule asks). The "source requirements" for the requirement-coverage metric are the ten verified plan defects and checks that the debate established as real (listed below); they are not the plan's own requirements.

## Quantitative Scoring (50% weight)

Ground-truth set G used for RC (established by Round 1 and 2 file reading): g1 Task 5 read-only test lacks the file-write patches (R2/D1); g2 Task 8 acceptance check cannot pass (R3/D4); g3 Task 4 lets a raw stage reach `adopt_show` (R1); g4 no pin for the no-`approved` property and the "authorizes nothing" clause (D2); g5 output schema not pinned (D3); g6 Task 3 duplicate-line behaviour undefined (D6); g7 Constraints misstate the scan scope (D7); g8 sort key for report rows without `issue` (D9); g9 Task 1 grep trips on test names (D8, Note); g10 Task 6 text omits an explicit `--config` path (raised in Round 2).

| Metric | Weight | Variant 1 | Variant 2 | Computation |
|--------|--------|-----------|-----------|-------------|
| Requirement coverage (RC) | 0.30 | 0.35 | 0.80 | V1 reports g1, g2, g3 and mentions g6 under "could not verify" (3.5 of 10); V2 reports g1, g2, g4, g5, g6, g7, g8, g9 (8 of 10), misses g3 and g10 |
| Internal consistency (IC) | 0.25 | 0.92 | 0.97 | V1: label column says MEDIUM beside Blocking grades (1 inconsistency in about 12 claims); V2: none found in about 30 claims |
| Specificity ratio (SR) | 0.15 | 0.90 | 0.92 | concrete file:line, quote and number statements over concrete plus vague ones |
| Dependency completeness (DC) | 0.15 | 1.00 | 1.00 | every internal reference (plan line, spec line, finding id) resolves; the advocates re-Read them |
| Section coverage (SC) | 0.15 | 0.80 | 1.00 | V1 has 4 top-level sections, V2 has 5 (the extra one is the coverage verdict) |
| **quant_score** | | **0.7400** | **0.9205** | RC x 0.30 + IC x 0.25 + SR x 0.15 + DC x 0.15 + SC x 0.15 |

## Qualitative Scoring (50% weight): additive binary rubric (30 criteria, claim-evidence-verdict)

Each verdict is MET (1) or NOT MET (0). Evidence is the card's own text or the debate transcripts; a MET without a citable item defaults to NOT MET.

### Completeness (5)
| Criterion | V1 | V2 | Evidence |
|---|---|---|---|
| 1 Covers all explicit requirements of the audit | NOT MET | MET | V1 examined 3 areas and gave no per-row coverage verdict; V2's "Coverage verdict" maps the ten unmapped rows |
| 2 Edge cases and failure scenarios | MET | MET | V1 R1 (unsupported stage, `bad-stage`); V2 D6 (duplicate lines), D9 (mixed rows) |
| 3 Dependencies and prerequisites | NOT MET | MET | V2 D5, D10 (conceded in Round 2, but the criterion is about addressing them) |
| 4 Completion criteria | MET | MET | V1 "Correct R1-R3 before execution"; V2 verdict FAIL with fixes |
| 5 Out of scope stated | MET | MET | both have "Could not verify" and say nothing was run |
Subtotal: V1 3, V2 5.

### Correctness (5)
| Criterion | V1 | V2 | Evidence |
|---|---|---|---|
| 1 No factual errors | MET | NOT MET | V2 D5 and D10 contradict `src/superclaude/skills/sc-implement-protocol/SKILL.md:97,115` (conceded in Round 2) |
| 2 Feasible technical approaches | MET | MET | fixes are implementable |
| 3 Terminology consistent | NOT MET | MET | V1's label column holds a grade word (MEDIUM) |
| 4 No internal contradictions | NOT MET | MET | same V1 label versus grade mismatch |
| 5 Claims supported by evidence | MET | MET | all cited lines were re-Read by the advocates |
Subtotal: V1 3, V2 4.

### Structure (5)
| Criterion | V1 | V2 | Evidence |
|---|---|---|---|
| 1 Logical order | MET | MET | header, table, sound, unverified |
| 2 Consistent hierarchy | MET | MET | |
| 3 Separation of concerns | MET | MET | |
| 4 Navigation aids | NOT MET | MET | V2 cross-references its rows from the coverage verdict |
| 5 Follows artifact-type conventions | MET | MET | both follow the Deviations-table card form |
Subtotal: V1 4, V2 5.

### Clarity (5)
All five criteria MET for both variants (plain language, concrete fixes, defined names). Subtotal: V1 5, V2 5.

### Risk Coverage (5)
| Criterion | V1 | V2 | Evidence |
|---|---|---|---|
| 1 At least 3 risks with probability and impact | NOT MET | NOT MET | neither states a probability |
| 2 Mitigation for each | MET | MET | the fix column |
| 3 Failure modes and recovery | MET | MET | R1 failure path; D6, D9 |
| 4 External dependencies and their failure | NOT MET | MET | V2 D7 (scan scope), executor ordering |
| 5 Validation mechanism | MET | MET | fixes name tests |
Subtotal: V1 3, V2 4.

### Invariant and Edge Case Coverage (5)
| Criterion | V1 | V2 | Evidence |
|---|---|---|---|
| 1 Collection boundaries | NOT MET | MET | V2 D9 (report rows without a sort key) |
| 2 State variable interactions across components | NOT MET | NOT MET | |
| 3 Guard condition gaps | MET | MET | V1 R1; V2 D6 |
| 4 Count divergence | NOT MET | NOT MET | |
| 5 Interaction effects | NOT MET | MET | V2 D7 and the shared-file ordering point |
Subtotal: V1 1, V2 3.
Edge-case floor (1/5): V1 meets it exactly (1/5), V2 exceeds it; both eligible as base.

### Qualitative Summary
| Dimension | V1 | V2 |
|---|---|---|
| Completeness | 3 | 5 |
| Correctness | 3 | 4 |
| Structure | 4 | 5 |
| Clarity | 5 | 5 |
| Risk Coverage | 3 | 4 |
| Invariant and Edge Case | 1 | 3 |
| **Total** | **19 / 30 = 0.6333** | **26 / 30 = 0.8667** |

## Position-Bias Mitigation

Pass 1 evaluated V1 then V2; pass 2 re-evaluated in reverse order (V2 then V1). Both passes were run by the orchestrator in one context, so their independence is limited (stated limitation). 60 criterion-variant pairs were compared; 2 were re-evaluated for a possible difference (V2 Correctness 1, V1 Risk Coverage 3); 0 verdicts changed. Disagreements found: 0. Verdicts changed: 0.

## Combined Scoring

| Variant | Quant (x 0.50) | Qual (x 0.50) | Final |
|---|---|---|---|
| Variant 1 | 0.3700 | 0.3167 | 0.6867 |
| Variant 2 | 0.4603 | 0.4333 | 0.8936 |

Margin 20.7%, above the 5% tiebreaker band. Tiebreaker applied: no.

## Selected Base: Variant 2 (reviewer 2 card, qa, opus class)

Selection rationale: V2 reports 8 of the 10 verified defects (V1: 3.5), has the only per-row coverage verdict, and its two factual errors (D5, D10) were corrected by the debate. Its card is the broader and better-structured base.

Strengths to preserve from the base: the coverage verdict for the ten unmapped rows, the Deviations table with one claim per row, the "Checked and found sound" list.

Strengths to incorporate from Variant 1: (1) finding R1 (Task 4 stage and level validation), which V2 missed and both advocates settled as Blocking (Decision); (2) V1's classification of the read-only test gap as Blocking (Missing) with the narrowed basis (the missing file-write patches); (3) V1's concise fix text for R3; (4) the "Checked and found sound" items for Tasks 1, 2, 6, 7 and 9 that V2 does not duplicate.

Weaknesses of the base to fix from the debate: D5 and D10 are not defects (executor runs tasks in source order and ignores `Depends on:`); D2 and D3 are Medium, not Blocking; D1's grade moves from Blocking (Decision) with label HIGH to Blocking (Missing); D8 and D12 drop to Note or not-a-defect; the `--config` omission found in Round 2 is added as Medium.
