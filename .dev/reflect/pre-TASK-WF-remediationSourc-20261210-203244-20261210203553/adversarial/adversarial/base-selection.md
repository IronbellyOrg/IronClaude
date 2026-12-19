# Base Selection

<!-- Step 3 output of sc:adversarial Mode A. Written by the debate-orchestrator agent (read-only), persisted by the parent 2026-12-10T21:18Z. Inputs: variant-1-original.md, variant-2-original.md, diff-analysis.md, debate-transcript.md, invariant-probe.md, ../../artifacts/inf-rows.yaml. Per-criterion CEV evidence is kept in full for every verdict that the two passes disagreed on; for agreed verdicts the pass-1 evidence column is the evidence. -->

## Quantitative Scoring (50% weight)

Source requirements: the 45 INF rows of inf-rows.yaml (topic matching; a row counts when the card cites it in refs or names its specific item).

| Metric | Weight | V1 | V1 basis | V2 | V2 basis |
|---|---|---|---|---|---|
| RC | 0.30 | 0.622 | 28/45 (refs: 016, 020, 027, 029-033, 036, 040, 042-044; topic: 001, 002, 004, 008-010, 012-015, 017, 023, 026, 028, 034) | 0.356 | 16/45 (refs: 002, 015, 028, 029, 043, 044; topic: 020, 027, 045, 007, 039, 024, 038, 017, 019, 040) |
| IC | 0.25 | 0.952 | 21 claims, 1 contradiction (V1:9 vs V1:35, X-002) | 0.706 | 17 claims, 5 contradictions (table MEDIUM vs block MAJOR x4, S-004; F3 "absent from matrix" vs refs INF-002) |
| SR | 0.15 | 0.952 | 20 concrete / 1 vague ("the closure may not happen", V1:36) | 0.938 | 15 concrete / 1 vague ("if appropriate", V2:21) |
| DC | 0.15 | 1.00 | 3/3 internal refs resolved | 1.00 | 6/6 resolved |
| SC | 0.15 | 0.60 | 3 sections / max 5 | 1.00 | 5 / 5 |
| **quant** | | **0.8076** | | **0.7238** | |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Pass 1 order V1, V2; pass 2 order V2, V1. 25 of 30 verdicts per variant agreed.

### Completeness
| # | Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|---|
| 1 | All source requirements | NOT MET | no accounting over the 45 rows (V1:7-39) | MET (re-evaluated, D1) | V2:26 full audit claim; 39+6+1=46 reconciles (Round 2) |
| 2 | Edge and failure cases | MET | V1:22 vacuous cases; V1:31 resumed/copied transcript | MET | V2:19 |
| 3 | Dependencies | MET | V1:13; V1:36 | MET | V2:20 |
| 4 | Success criteria | NOT MET | no review verdict | MET | V2:13, V2:37 |
| 5 | Out of scope | NOT MET | V1:9 lists files read, not exclusions | MET | V2:35, V2:29 |

### Correctness
| # | Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|---|
| 1 | No factual errors | NOT MET | V1:9 false (X-002); V1:30 Orca join overstated (U-004) | MET | facts confirmed C-001..C-004; V2:31 owner stop true for plan:111 |
| 2 | Feasible approaches | MET | V1:22 pattern test_asks.py:436-455 | NOT MET | V2:19 guard cannot be built (models.py:228-244) |
| 3 | Terminology consistent | MET (re-evaluated, D2) | findings-v2 allows only role plan/spec (reviewer-spec.md:39); labels consistent | NOT MET | "Drift" in pre-execution review (S-005) |
| 4 | No internal contradictions | NOT MET | V1:9 vs V1:35 | NOT MET | V2:19 MEDIUM vs V2:42 MAJOR blocking |
| 5 | Claims supported | MET | every block row cites file:line | MET | every row cites file:line |

### Structure
| # | Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|---|
| 1 | Logical order | MET | V1:11-25 | MET | V2:13-45 |
| 2 | Consistent hierarchy | MET | one H1, one H2 | MET | H1 + four H2 |
| 3 | Separation of concerns | MET | V1:11 vs V1:20 | MET | V2:15, :24, :33 |
| 4 | Navigation aids | MET | V1:20 links to block IDs | MET | "#" column matches the block |
| 5 | Artifact conventions | MET (re-evaluated, D3) | reviewer-spec.md:39 needs findings heading, fence, self-report: V1:25-39 has all | MET | V2:39-48 |

### Clarity
| # | Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|---|
| 1 | Unambiguous | NOT MET | V1:36 "the closure may not happen" | NOT MET | V2:21 "if appropriate" |
| 2 | Concrete | MET | V1:23 line ranges | MET | V2:20 exact fix |
| 3 | Section purpose | MET | V1:11, :20, :25 | MET | V2:15, :24, :33 |
| 4 | Terms defined | NOT MET | "T1 card", RELAY_SEND, sid undefined | NOT MET | "Drift", "Amendment points", INF-043 undefined |
| 5 | Next steps / decision points | MET (re-evaluated, D5) | V1:20 names the decision points | MET | V2:37 |

### Risk Coverage
| # | Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|---|
| 1 | ≥3 risks with probability and impact | NOT MET | no probability | NOT MET | no probability |
| 2 | Mitigation per risk | NOT MET | only F1 has a fix | MET | V2:19-21, V2:37 |
| 3 | Failure modes and recovery | MET | V1:22 | MET | V2:19 |
| 4 | External dependencies | MET | V1:32 owner's go | NOT MET | V2:31 treats the stop as covered |
| 5 | Detection mechanism | MET | V1:35 | MET | V2:22 |

### Invariant & Edge Case Coverage
| # | Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|---|
| 1 | Collection boundaries | MET | V1:22 256 KiB boundary; V1:36 single Run | MET | V2:20 `"excluded_rows": []`; V2:19 |
| 2 | State across components | MET | V1:31 sid sources | NOT MET | none (V2:17-45) |
| 3 | Guard gaps | MET | V1:36 store.py:135-145; V1:30 builders | NOT MET (re-evaluated, D4) | F4 is a review-process gap; F1 guard withdrawn |
| 4 | Count divergence | NOT MET | 147/147 is a measurement | NOT MET | none |
| 5 | Interaction effects | MET | V1:32; V1:29 | MET | V2:20 |

### Qualitative Summary
| Dimension | V1 | V2 |
|---|---|---|
| Completeness | 2 | 5 |
| Correctness | 3 | 2 |
| Structure | 5 | 5 |
| Clarity | 3 | 3 |
| Risk Coverage | 3 | 3 |
| Invariant & Edge Case | 4 | 2 |
| **Total** | **20/30 = 0.667** | **20/30 = 0.667** |

### Edge Case Floor Check
| Variant | Invariant score | Eligible |
|---|---|---|
| V1 | 4/5 | Yes |
| V2 | 2/5 | Yes |

## Position-Bias Mitigation

| ID | Variant | Criterion | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|---|
| D1 | V2 | Completeness 1 | MET | NOT MET | MET | V2:26 claims a full audit; counts reconcile (Round 2); C-006 stays unresolved (sensitivity below) |
| D2 | V1 | Correctness 3 | NOT MET | MET | MET | schema allows only role plan/spec (reviewer-spec.md:39); S-007 award to V2 rested on an unavailable value |
| D3 | V1 | Structure 5 | NOT MET | MET | MET | same schema evidence; verdict line not required |
| D4 | V2 | Invariant 3 | MET | NOT MET | NOT MET | no missing code guard identified; V2:22 "not evidence that the proposed code violates" |
| D5 | V1 | Clarity 5 | MET | NOT MET | MET | "next steps or decision points": V1:20 names the decision points |

disagreements_found: 5; verdicts_changed: 2 (D1, D4 relative to one pass each; final verdicts above are binding).

## Combined Scoring

| Variant | 0.5 x quant | 0.5 x qual | Combined |
|---|---|---|---|
| V1 | 0.4038 | 0.3333 | **0.7371** |
| V2 | 0.3619 | 0.3333 | **0.6952** |

- Margin 0.0419 (< 0.05): tiebreaker applied.
- Level 1 (debate points won): V1 9, V2 5 → V1 wins. (Removing V2's unsound S-007 point gives 9-4; outcome unchanged.) Level 2 would also favour V1 (correctness 3 vs 2).
- Sensitivity: with D1 NOT MET, V2 = 0.6785; margin 0.059; V1 wins without a tiebreaker.

## Selected Base: Variant 1 (reviewer 1, analyzer, claude-sonnet-5-5)

**Rationale.** Ahead on requirement coverage (28 vs 16 of 45) and internal consistency (0.952 vs 0.706); wins the debate tiebreaker 9-5; its two blocking findings match the code exactly; complete F1 diagnosis including the vacuous negative cases (C-001, 85%); five real gaps V2 missed (U-001, U-002, U-005, U-006, U-007; V2 conceded U-001, U-005, U-006).

**Strengths to preserve (V1):** F1 mechanism with the vacuous cases; F2 exact ranges; F5 owner's-go timing (C-005, X-003, 85%); F4 session-id mismatch; F7 docstring; F9 Run scope; the seven negative checks (S-003, 75%); consistent severity labels (S-004, 95%).

**Strengths to incorporate (V2):** padding-before layout fix for F1 (C-001); exact F2 fix with :770-774, :783-787, :797-801 (C-002); the fact that the plan has no consumer-review step (C-004, X-002); an explicit verdict line, corrected to two blocking (S-009); the scope note (pre-execution, nothing run, INF-045 not checkable; V2:29, V2:35); the F4 caveat "not evidence of a code violation" (X-004).

Orchestrator's note: did not re-read source code or the plan; code line references come from the debate files; RC and SR use stated topic-matching rules.
