# Base Selection Report

Scoring protocol: `~/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md` (quant 0.50, qual 0.50, tiebreak A.4, position-bias A.5). The artifacts scored are the three reviewer cards. The protocol's quantitative metrics were written for requirement documents; the adaptations below are stated so the figures can be re-derived. The evaluator for both passes is the orchestrator, one agent running the two orders in sequence, not two independent evaluators; the position-bias pass reduces order effects but is not independent.

## Quantitative Scoring (50% weight)

Settled finding set used as the "source requirements" for RC (16 items, from `refactor-plan.md`): B-1, B-2, B-3; M-1, M-2, M-3, M-4; N-1 to N-8 (N-1 stale rationale 367/406, N-2 test file naming and FR-021 test, N-3 untracked requirements file, N-4 `OSError` wording, N-5 matrix completeness, N-6 Task 5 dependency, N-7 docstring already false, N-8 clause deletion). RC counts an item as raised when the card names it, at any grade. Note: unweighted RC does not reward finding Blocking items; severity enters through the qualitative Correctness and Invariant dimensions.

| Metric | Weight | Card 1 (V1) | Card 2 (V2) | Card 3 (V3) | How computed |
|--------|--------|-------------|-------------|-------------|--------------|
| RC | 0.30 | 0.4375 (7/16) | 0.25 (4/16) | 0.50 (8/16) | V1 raised B-1 (as Medium), B-3, M-1, N-1, N-2, N-3, N-4. V2 raised B-1, B-2, B-3, N-5. V3 raised M-2, M-3, M-4, N-1, N-2 (file naming and FR-021 test, counted once), N-6, N-7, N-8 |
| IC | 0.25 | 0.714 | 0.80 | 0.556 | 1 - defective claims / scorable claims, where scorable = findings + verdict. V1: 7 claims, 2 defective (F2 under-graded, F3 half false); V2: 5 claims, 1 defective (F4 over-graded); V3: 9 claims, 4 defective (PASS verdict and "plan claims correct", F3 over-graded, F5 over-graded, verdict sentence contradicted by F4). Wrong line numbers are not counted here (a Note by the rule) |
| SR | 0.15 | 0.833 (5/6) | 1.00 (4/4) | 1.00 (8/8) | findings with at least one citation into the audited plan, spec, code or doc that resolves at the stated line. V1 F5 cites only a brief |
| DC | 0.15 | 0.80 | 0.95 | 0.90 | estimate, not mechanical: share of cross-references that resolve. V1 gives wrong plan lines for Task 1 bullets and E15 (calibrator note); V3 cites brief lines for plan content (calibrator note); V2 resolves |
| SC | 0.15 | 1.00 (6/6) | 1.00 (6/6) | 1.00 (6/6) | top-level sections: Verdict, Findings, Coverage audit, What I checked, Self-reported confidence, Calibration; max 6 |

Arithmetic (quant = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC):
- V1: 0.1313 + 0.1786 + 0.1250 + 0.1200 + 0.1500 = **0.7049**
- V2: 0.0750 + 0.2000 + 0.1500 + 0.1425 + 0.1500 = **0.7175**
- V3: 0.1500 + 0.1389 + 0.1500 + 0.1350 + 0.1500 = **0.7239**

SR and DC are estimates, and SC cannot discriminate (all 1.0). The quant spread (0.019) is inside any reasonable error, so the quant layer does not separate the cards.

## Qualitative Scoring (50% weight) - Additive Binary Rubric

Criteria are read for a reviewer card as the artifact (what it covers of the audit, whether its claims hold). Each is MET or NOT MET with a cited basis; no partial credit. The 30 criteria are 6 dimensions of 5. Cells are V1 / V2 / V3 after the position-bias resolution below.

| Dimension | Criterion | V1 | V2 | V3 | Evidence |
|-----------|-----------|----|----|----|----------|
| Completeness | 1 covers all explicit requirements | 0 | 0 | 0 | no card covers Task 2 acceptance, Task 1 acceptance, Task 7 acceptance and the docs together; V1 misses B-2, V2 has no doc findings, V3 misses B-1, B-2, B-3 |
| | 2 edge cases and failure scenarios | 1 | 1 | 1 | V1 rotation race and `exhausted`; V2 empty logs, torn lines, exit 75; V3 clause-deletion trap F8 |
| | 3 dependencies and prerequisites | 1 | 0 | 1 | V1 F5 untracked file; V3 F5 Task 5 dependency; V2 none |
| | 4 success criteria | 1 | 1 | 1 | all state a verdict and grades |
| | 5 out of scope | 1 | 1 | 0 | V1 treats R-1 as a cross-reference; V2 "I ran nothing, runtime behavior unverified"; V3 none |
| Correctness | 1 no factual errors | 0 | 1 | 0 | V1 F3 half false, wrong plan lines; V3 PASS and "plan's claims about the code are correct" fail on Tasks 1, 2, 7 |
| | 2 feasible approach | 1 | 1 | 1 | proposed repairs are feasible |
| | 3 terminology | 1 | 0 | 1 | V2 tags a pre-execution audit "Drift" (S-006) |
| | 4 no internal contradiction | 0 | 1 | 0 | V1 grades F2 Medium and F1 Blocking on the same logic; V3 verdict vs F4 (X-007) |
| | 5 claims supported | 1 | 1 | 1 | each finding carries evidence |
| Structure | 1 ordering | 1 | 1 | 1 | Verdict, Findings, Coverage, Checked, Confidence, Calibration |
| | 2 hierarchy | 1 | 1 | 1 | |
| | 3 separation | 1 | 1 | 1 | |
| | 4 navigation | 1 | 1 | 1 | F-ids |
| | 5 conventions | 1 | 1 | 1 | brief's card format |
| Clarity | 1 unambiguous | 0 | 1 | 0 | V1 "may also not hold", "not harmful by itself"; V3 F8 "probably" |
| | 2 concrete | 1 | 1 | 1 | |
| | 3 purpose per section | 1 | 1 | 1 | |
| | 4 terms defined | 0 | 0 | 0 | W6, E15, FR-021 used undefined by all |
| | 5 actionable | 0 | 1 | 1 | V1 F1 gives no fix text; V2 names the test case; V3 names the lines to add |
| Risk coverage | 1 three risks with probability and impact | 0 | 0 | 0 | impact stated, probability stated by none |
| | 2 mitigation per risk | 0 | 1 | 1 | V1 F1 and F4 no repair |
| | 3 failure modes | 1 | 1 | 1 | |
| | 4 external dependencies | 1 | 0 | 1 | V1 untracked file; V3 module-boundary rules, `launch-prompts.json` |
| | 5 validation mechanism | 1 | 1 | 1 | tests and Grep checks proposed |
| Invariant and edge | 1 collection boundaries | 1 | 1 | 0 | V1 `exhausted`, budget; V2 empty log, torn line |
| | 2 state interactions across boundaries | 1 | 1 | 1 | V1 rotation between opens; V2 combined handles; V3 Task 3 / Task 4 split |
| | 3 guard-condition gaps | 1 | 1 | 0 | V1 `exhausted` always false; V2 `unknown_reason` and `complete` default |
| | 4 count divergence | 0 | 0 | 0 | none |
| | 5 interaction effects | 1 | 1 | 1 | |

Totals: V1 = 4 + 3 + 5 + 2 + 3 + 4 = **21/30 = 0.700**; V2 = 3 + 4 + 5 + 4 + 3 + 4 = **23/30 = 0.767**; V3 = 3 + 3 + 5 + 3 + 4 + 2 = **20/30 = 0.667**.

Edge-case floor (Invariant and edge dimension, floor 1/5): V1 4/5, V2 4/5, V3 2/5. All eligible.

## Position-Bias Mitigation
Pass 1 ran in input order (V1, V2, V3), pass 2 in reverse. Five criteria disagreed and were re-evaluated with both passes' evidence side by side; the re-evaluation verdict is final and is the one in the table.

| Criterion | Pass 1 | Pass 2 | Re-evaluation |
|-----------|--------|--------|---------------|
| Completeness 2, V3 | MET | NOT MET | MET: F7 and F8 are edge traps in a test and a document edit |
| Correctness 1, V3 | MET | NOT MET | NOT MET: the PASS claim fails on Tasks 1, 2, 7 (plan 36-43, 51/58, 124-131) |
| Clarity 1, V1 | MET | NOT MET | NOT MET: "may also not hold" is a hedge |
| Clarity 5, V1 | MET | NOT MET | NOT MET: F1 names gaps and no repair |
| Risk 4, V2 | MET | NOT MET | NOT MET: no external dependency named |

The five flips: three move V1 down, one V3 down, one V2 down; no flip changes the order of the cards by more than one criterion.

## Combined Scoring
variant_score = 0.50 x quant + 0.50 x qual.

| Variant | Quant | Qual | Combined |
|---------|-------|------|----------|
| V1 (card 1) | 0.7049 | 0.7000 | 0.5 x 0.7049 + 0.5 x 0.7000 = **0.7025** |
| V2 (card 2) | 0.7175 | 0.7667 | 0.5 x 0.7175 + 0.5 x 0.7667 = **0.7421** |
| V3 (card 3) | 0.7239 | 0.6667 | 0.5 x 0.7239 + 0.5 x 0.6667 = **0.6953** |

Gap, top two: V2 - V1 = 0.0396, under 0.05, so the tiebreaker applies. (V2 - V3 = 0.0468, also under 0.05.)

## Tiebreaker (A.4)
1. Debate performance: diff points won in Step 2 (round-2 tables, 17 points): card 2 won 12 (X-001, X-006 on the count, C-002, C-007, C-008, C-009, C-020, C-021, S-001, S-002, U-005, U-006), card 1 won 2 (C-001, U-001), card 3 won 0, hybrid 3 (X-002, C-019, S-003). Card 2 wins by a margin far over 5%.
2. Correctness count: not needed (step 1 decided). For the record, V2 has 4 of 5, V1 3, V3 3.

## Selected Base: Variant 2 (card 2, qa, "haiku" class)

### Selection rationale
Card 2 has the highest combined score (0.7421 against 0.7025 for card 1 and 0.6953 for card 3), the best Correctness (no false claim among F1 to F3, three Blocking findings that all stand), and it won 12 of 17 debated points. The selection rests on the tiebreaker as much as the score, since the margin to the runner-up is 0.040.

Caveat the reader must keep: card 2 reports a non-Claude model ("ChatGPT") and carries `identity_mismatch_suspected: true`, so its pinned class is unverified. Every claim taken from it was re-checked against the plan, spec and code in `diff-analysis.md` (C-007, C-008, C-009 TRUE) and re-read by all three advocates in round 2; none of its content rests on provenance. Its F4 was over-graded and is demoted to a Note.

### Strengths to preserve from base
- The three Blocking findings with their exact repairs (`unknown_reason` wording, `complete` derivation, the small-current-file-plus-large-`.1` case).
- Absolute-path citations whose plan and spec lines were all correct (S-005).

### Strengths to incorporate from non-base variants
- Card 1: the reader-level `exhausted` gap and the false E15 claim at plan 56 (M-1); its recognition that the missing `complete` derivation is a plan defect (graded Medium by card 1, raised to Blocking by the debate).
- Card 3: the documentation findings M-2, M-3, M-4 and the Notes N-6, N-7, N-8; the per-requirement coverage table (U-014).
- Not carried: card 3's PASS verdict and its sentence "Nothing the plan names rests on any of them"; card 1's F3 second half (false).
