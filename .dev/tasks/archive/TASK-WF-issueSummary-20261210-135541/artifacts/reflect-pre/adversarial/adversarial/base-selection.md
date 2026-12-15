# Base Selection Report

Scope adaptation: the variants are YAML reviewer cards, not markdown documents. "Requirements" for RC are the 8 distinct verified defects raised by either card (after dropping R2-F5, which the debate found not real): D1 Run-ledger isolation, D2 binding-read failure, D3 default suite and lint, D4 restart-rule reconcile, D5 `orca_runner` constraint contradiction, D6 mutation evidence, D7 INF rows, D8 Task 5 form notes. "Sections" for SC are finding entries. Defects found only by the invariant probe are excluded so neither card is scored on them.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 (haiku:analyzer) | Variant 2 (sonnet:qa) |
|--------|--------|---------------------------|----------------------|
| requirement_coverage | 0.30 | 0.375 (D1, D2, D3 of 8) | 1.000 (D1-D8; D2 via R2-F4) |
| internal_consistency | 0.25 | 1.000 (no claim contradicts another in the card) | 1.000 (none; R2-F5 is a factual error, not an internal contradiction) |
| specificity_ratio | 0.15 | 1.000 (0 vague indicators) | 1.000 (0 vague indicators; "near 300" is a quote of the plan) |
| dependency_completeness | 0.15 | 1.000 (8 of 8 citations resolve) | 1.000 (17 of 17 short-form citations resolve to one file each) |
| section_coverage | 0.15 | 0.375 (3 of 8 entries) | 1.000 (8 of 8) |
| **quant_score** | | **0.719** | **1.000** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Final verdicts after the two passes (see Position-Bias Mitigation).

### Completeness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Covers all explicit requirements | NOT MET | Misses D4-D8 | MET | Covers D1-D8 |
| Addresses edge cases/failures | MET | R1-F2: "a failed binding lookup followed by a successful project lookup" | MET | R2-F3: "zero or several prefix matches" |
| Includes dependencies/prerequisites | MET | R1-F1: redirect "before the command runs, including the before-fix run" | MET | R2-F1: "the shared fixture for Task 4"; R2-F8 "no Depends on line" |
| Defines success/completion criteria | MET | `if_corrected` on every finding | MET | `if_corrected` on every finding |
| Specifies out-of-scope items | NOT MET | No searched section states scope limits | NOT MET | Only "Matrix completeness only" (R2-F7), not a scope statement |
| **Subtotal** | **3/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| No factual errors | MET | R1-F1/F2/F3 claims all verified against `commands.py:50-57`, `probes.py:472-482`, `source.md:16` | NOT MET | R2-F5 misreads plan:30 (conceded) |
| Feasible fixes | MET | All three fixes are local to the plan | MET | All fixes local to the plan |
| Terminology consistent | MET | "Run ledger", "ask ledger" used consistently | MET | Same |
| No internal contradictions | MET | None found | MET | None found |
| Claims supported by evidence/rationale | NOT MET | R1-F3's Blocking grade rests on an estimate line (`source.md:10`); R1-F2 cites `source.md:12-14`, which does not mention binding failure (both conceded) | MET | Each claim carries a resolvable citation; grade errors (R2-F4 half) are grade, not support |
| **Subtotal** | **4/5** | | **4/5** | |

### Structure (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Logical ordering | MET | Ordered by task | MET | Blocking, then Medium, then Note |
| Consistent hierarchy | MET | Flat finding list | MET | Flat finding list |
| Separation of concerns | MET | One defect per finding | NOT MET | R2-F4 bundles the constraint contradiction with the binding conflation; R2-F8 bundles three items |
| Navigation aids | MET | Finding ids | MET | Finding ids |
| Follows artifact conventions | MET | reviewer/verdict/findings schema | MET | Same schema |
| **Subtotal** | **5/5** | | **4/5** | |

### Clarity (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Unambiguous language | MET | No hedges | MET | No hedges |
| Concrete | MET | Names files, functions, exit codes | MET | Names env vars, files, tests |
| Each item has a clear purpose | MET | Claim + if_corrected | MET | Claim + if_corrected |
| Terms defined on first use | NOT MET | "BindingError", "Run ledger" undefined | NOT MET | "INF row", "Run ledger" undefined |
| Actionable next steps | MET | `if_corrected` | MET | `if_corrected` |
| **Subtotal** | **4/5** | | **4/5** | |

### Risk Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| ≥3 risks with probability and impact | NOT MET | No probability stated | NOT MET | No probability stated |
| Mitigation per risk | MET | `if_corrected` per finding | MET | `if_corrected` per finding |
| Failure modes and recovery | MET | R1-F2: "no sweep and no send, exit 1 for --send, fail-open for --check" | MET | R2-F3: "stop and report" on zero or several matches |
| External dependency failures | MET | R1-F2: "send after an Orca read error" | MET | R2-F4: "'Orca unavailable'" |
| Monitoring/validation mechanism | MET | R1-F2 "Add the mocked case"; R1-F3 final checks | MET | R2-F1 acceptance line "the real ledger is untouched"; R2-F6 saved log |
| **Subtotal** | **4/5** | | **4/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Collection boundaries | NOT MET | None | MET | R2-F3 zero or several matches |
| State interactions across components | MET | R1-F1: command-level Run ledger vs ask ledger | MET | R2-F1: `last_scan_at` read by net-status |
| Guard condition gaps | MET | R1-F2 `BindingError` conflation | MET | R2-F4 same conflation |
| Count divergence | NOT MET | None | NOT MET | None |
| Interaction effects | MET (re-evaluated) | R1-F2: binding read failure combined with a successful project lookup | MET | R2-F3: restart lookup combined with the existing stop rule |
| **Subtotal** | **3/5** | | **4/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness | 3/5 | 4/5 |
| Correctness | 4/5 | 4/5 |
| Structure | 5/5 | 4/5 |
| Clarity | 4/5 | 4/5 |
| Risk Coverage | 4/5 | 4/5 |
| Invariant & Edge Case | 3/5 | 4/5 |
| **qual_score** | **23/30 = 0.767** | **24/30 = 0.800** |

### Edge Case Floor Check

| Variant | Invariant & Edge Case | Eligible as base |
|---------|----------------------|------------------|
| 1 | 3/5 | Yes |
| 2 | 4/5 | Yes |

## Position-Bias Mitigation

Pass 1 (input order V1, V2) and Pass 2 (reverse order V2, V1) were run by the orchestrator.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Interaction effects | 1 | NOT MET | MET | DISAGREE | MET: R1-F2 explicitly names two separately specified steps combining (binding read, then project lookup) |
| All other 59 criterion-variant pairs | 1, 2 | — | — | AGREE | as tabled |

Disagreements re-evaluated: 1
Final verdicts changed: 1 (from Pass 1)

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| 1 (haiku:analyzer) | 0.359 | 0.383 | **0.743** | not needed (won 3 of 7 points) |
| 2 (sonnet:qa) | 0.500 | 0.400 | **0.900** | not needed (won 3 of 7 points; 1 agreed) |

**Margin**: 15.7 points (above the 5% threshold)
**Tiebreaker applied**: No

## Selected Base: Variant 2 (sonnet:qa)

### Selection Rationale
Variant 2 covers all 8 verified defects; Variant 1 covers 3. Variant 2's one factual error (R2-F5) is dropped in the merge, and its under-grade on the binding half of R2-F4 is corrected from Variant 1. Variant 1's strengths are narrower but decisive on two points (C-002/X-001 grade, S-002 citation form).

### Strengths to Preserve from Base
1. Full coverage of D1-D8, with graded spread that the debate largely upheld.
2. R2-F1's consequence (net-status reads `last_scan_at`) and its Task 4 scope.
3. R2-F3 restart-rule reconcile and R2-F4 constraint contradiction.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 1 R1-F2: Blocking grade, the exit behaviour (no sweep, no send, exit 1 for `--send`, fail-open for `--check`) and the mocked matrix case.
2. From Variant 1 R1-F1: isolation of the before-fix (red) run.
3. From Variant 1 R1-F3: "record skips and unrelated failures".
4. From Variant 1 S-002: full repo-relative citations.
