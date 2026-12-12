# Base Selection

Scoring was done inline by the orchestrator (class sonnet; the debaters ran as opus and the card authors as opus and haiku). The two-pass position-bias check was done as two orderings in one context, not by independent evaluators, so `fallback_mode` is true for this step. Requirements for the requirement-coverage metric (RC) are the eight duties both briefs share: confirm or reject candidate F1, F2 and F3 (3); dispose of candidates F4 and F5 (2); look for further defects (1); grade by the stated rule (1); give a verdict with confidence (1).

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 8/8 = 1.00 | 5/8 = 0.625 (F4 and F5 not disposed of, no further defects, Blocking-only labels counted once) |
| Internal consistency (IC) | 0.25 | 1.00 | 1.00 |
| Specificity ratio (SR) | 0.15 | 0.97 | 0.95 |
| Dependency completeness (DC) | 0.15 | 1.00 | 1.00 |
| Section coverage (SC) | 0.15 | 8/9 = 0.89 (no identity_note key) | 9/9 = 1.00 |
| quant_score | | 0.979 | 0.880 |

## Qualitative Scoring (50% weight): additive binary rubric (30 criteria, CEV)

| Dimension (5 criteria each) | Variant 1 | Variant 2 | Evidence |
|---|---|---|---|
| Completeness | 4 | 3 | V1 covers F1 to F5 and finds four more; V2 raises three findings; neither lists out-of-scope items |
| Correctness | 5 | 3 | V2 cites test line 1611, which holds no `entry` and no `issue-open` (X-001) and misses 2223; V1 hit sets verified by both advocates |
| Structure | 4 | 4 | both follow the card format; neither has navigation aids |
| Clarity | 4 | 4 | both concrete; V1 carries an orchestrator annotation in one grade |
| Risk coverage | 3 | 2 | V1 gives consequences per finding; V2 gives them but no blast radius |
| Invariant and edge-case coverage | 4 | 2 | V1 checks count pins (3835), interim states, boundary of the hit set; both missed the test_worker_contract pin and the `-k` selector (INV-001, INV-002) |
| Subtotal | 24/30 = 0.80 | 18/30 = 0.60 | |

### Edge Case Floor Check

Both variants score at least 1/5 on invariant and edge-case coverage (4 and 2): both eligible as base.

## Position-Bias Mitigation

Pass 1 (order V1, V2) and pass 2 (order V2, V1) gave the same verdict on every criterion; disagreements found: 0; verdicts changed: 0. This was done by one evaluator, so it is a weaker check than two independent passes.

## Combined Scoring

| Variant | 0.5 x quant | 0.5 x qual | Final |
|---|---|---|---|
| Variant 1 | 0.490 | 0.400 | 0.890 |
| Variant 2 | 0.440 | 0.300 | 0.740 |

Margin 15.0 points (above the 5% tiebreaker band): no tiebreaker applied.

## Selected Base: Variant 1 (reviewer 1 card, requested class opus, persona analyzer)

- Selection rationale: highest combined score (0.890 vs 0.740); won the disputed facts X-001, C-003, C-004 and C-005 on file evidence that both advocates re-Read; both advocates named it the better base.
- Strengths to preserve: the three grades Blocking, Medium and Note; the verified hit sets; the count-pin finding at line 3835; the rejection of candidate F5 with evidence.
- Strengths to incorporate from Variant 2: the plugin-twin note on PROVENANCE.md:84 (C-002); the explicit coverage confirmation of REQ-1088001 to 005 (C-009); the identity note on the reviewer self-report (S-002).
- Not incorporated from Variant 2: the citation of line 1611 (wrong); the Blocking-only grading; confidence 0.97 (overstated).
