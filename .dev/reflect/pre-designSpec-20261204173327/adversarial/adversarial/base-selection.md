# Base Selection

## Quantitative Scoring (50% weight)

Computed by `/tmp/ironclaude-quant-1183.py` (output kept in `quant-run.txt`). Source "requirements" for RC are the nine findings that survived the debate and probe (four Blocking or Medium, five Notes): table-stale window, Task 3 pre-change check, artifacts path, Task 1 pre-change check, T-26 wrapped docstring, T-24 rationale wording, Task 9 line number, coverage-evidence omissions, Task 6 grep that cannot fail.

| Metric | Weight | Variant 1 (card 1) | Variant 2 (card 2) |
|---|---|---|---|
| RC requirement coverage | 0.30 | 5/9 = 0.5556 | 3/9 = 0.3333 |
| IC internal consistency | 0.25 | 1.0 (no internal contradiction found) | 1.0 |
| SR specificity ratio | 0.15 | 1.0 (61 concrete, 0 vague) | 1.0 (38 concrete, 0 vague) |
| DC dependency completeness | 0.15 | 1.0 (the one reference to an outside document, "T1 card F2", is external and excluded) | 1.0 |
| SC section coverage | 0.15 | 1.0 (3 sections) | 1.0 (3 sections) |
| quant_score | | 0.8667 | 0.8000 |

## Qualitative Scoring (50% weight): additive binary rubric

Each criterion is MET (1) with a cited reason, or NOT MET (0). The artifact judged is the review card as a document.

| Dimension | Variant 1 | Variant 2 | Notes (evidence) |
|---|---|---|---|
| Completeness | 2/5 | 3/5 | criteria 2 and 3 met by both (edge cases, dependencies); card 2 also covers FR and T ids (QA-03, "Checked and clean"); neither states success criteria or out-of-scope |
| Correctness | 5/5 | 5/5 | every cited location confirmed by the calibrators; QA-01 flagged `[INFERRED]` yet grounded |
| Structure | 4/5 | 4/5 | both lack the closing self-report line (cut off by the harness) |
| Clarity | 4/5 | 5/5 | card 1 uses "T1 card F2", a reference the reader of the card cannot resolve |
| Risk Coverage | 2/5 | 1/5 | both give consequences but no probabilities or per-risk mitigation for every finding; card 1 covers failure modes and an external dependency (table refusal), card 2 only failure modes |
| Invariant & Edge Case Coverage | 3/5 | 3/5 | both met state interaction, guard conditions, interaction effects; neither covered collection boundaries or count divergence |
| qual_score | 20/30 = 0.6667 | 21/30 = 0.7000 | edge-case floor (at least 1/5): both pass |

## Position-Bias Mitigation

Both passes (input order, then reverse order) were run by the orchestrator itself against the rubric text. No per-criterion disagreement between the passes was found, so no re-evaluation was needed. Limitation: one evaluator ran both passes, so this mitigates ordering effects only, not evaluator bias.

## Combined Scoring

| Variant | 0.5 x quant | 0.5 x qual | Score |
|---|---|---|---|
| Variant 1 (card 1, analyzer, opus alias) | 0.4333 | 0.3333 | 0.7667 |
| Variant 2 (card 2, qa, haiku alias) | 0.4000 | 0.3500 | 0.7500 |

Margin 0.0167 (1.7 percent), inside the 5 percent tiebreak band.

Tiebreaker level 1 (debate performance, points won in the scoring matrix of `debate-transcript.md`): Variant 1 won 5 points (C-001, C-003, C-004, C-005, C-006), Variant 2 won 3 (C-002, C-007, C-008); the rest tie or are shared. Variant 1 wins at level 1; levels 2 and 3 not needed.

## Selected Base: Variant 1 (opus alias, analyzer lens; card 1)

- Rationale: more findings that survived verification (five against three), the full mechanism for the shared Blocking finding, and the only Medium finding; it lost only on the Task 3 finding, which the merge brings in.
- Strengths to preserve: R1-1 mechanism and fix options, R1-2, R1-3 to R1-5, the layout.
- Strengths to incorporate from Variant 2: QA-02 (Blocking), QA-03 (Note), the verdict that two acceptance checks fail, the coverage trace of all 28 test ids.
- Added by the probe, not by either variant: INV-001 (Blocking), INV-002 (scope of repair (a)), INV-006 note.
