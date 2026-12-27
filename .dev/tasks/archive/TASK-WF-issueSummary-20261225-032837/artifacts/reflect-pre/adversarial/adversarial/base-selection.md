# Base Selection Report

Variant 1 is the analyzer card (sonnet:analyzer). Variant 2 is the qa card (haiku:qa). fallback_mode: true.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| requirement_coverage (of 52 matrix ids) | 0.30 | 2/52 (REQ-716005, 012) | 2/52 (INF-015, 022) |
| internal_consistency | 0.25 | 1.0 | 1.0 |
| specificity_ratio (no vague term found in either) | 0.15 | 1.0 | 1.0 |
| dependency_completeness | 0.15 | 1.0 | 1.0 |
| section_coverage (one H2 each) | 0.15 | 1.0 | 1.0 |

The quantitative scores tie at 0.7115, so the rubric decides. These metrics say little about two short review cards.

## Position-Bias Mitigation

Both passes were made by the same agent, the second in reverse order, and no verdict changed. This is not an independent second judgement.

## Combined Scoring

Margin: 0.6558 against 0.5391 (0.117). No tiebreaker. Variant 2 also fails the edge-case floor (0 of 5).

## Selected Base: Variant 1 (sonnet:analyzer)

It holds both blocking findings, each confirmed in the files. Variant 2 contributes one MINOR finding about the review's own coverage matrix.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | COMP-1 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in variant-1. | Line 8 (F1) names a failure: 'Task 4's required pass of that file cannot happen.' | NOT MET | COMP-2 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in variant-1. | Line 8 traces the dependency between Task 2's table edit and Task 4's test run. | NOT MET | COMP-3 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| COMP-4 | Defines success/completion criteria | NOT MET | COMP-4 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | COMP-4 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | COMP-5 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | COMP-5 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| Subtotal |  | 2/5 |  |  | 0/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 is met in variant-1. | Lines 8 to 13 were checked against the files; all six facts held. | MET | CORR-1 is met in variant-2. | Line 8's two labels were checked against coverage-union.json lines 150 and 213. |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | CORR-2 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | CORR-2 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in variant-1. | One severity scale and one blocking flag across lines 8 to 13. | NOT MET | CORR-3 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in variant-1. | No two of the findings on lines 8 to 13 oppose each other. | MET | CORR-4 is met in variant-2. | Line 8 holds one finding with no opposing claim. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in variant-1. | Every finding on lines 8 to 13 carries line citations. | MET | CORR-5 is met in variant-2. | Line 8 carries six citations. |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in variant-1. | Lines 8 to 13 run from most to least severe. | MET | STR-1 is met in variant-2. | Line 8 then calibration (lines 11 to 15). |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in variant-1. | One heading level (line 6); no orphaned subsection. | MET | STR-2 is met in variant-2. | One heading level (line 6); no orphaned subsection. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in variant-1. | Findings (lines 7 to 14) and confidence figures (lines 16 to 25) are separate. | MET | STR-3 is met in variant-2. | Findings and confidence figures are separate blocks. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in variant-1. | Citations and requirement ids on lines 8 to 13 cross-reference the plan. | MET | STR-4 is met in variant-2. | Line 8 cites requirement ids INF-015 and INF-022. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in variant-1. | Line 7 uses the findings-v2 block the review expects. | MET | STR-5 is met in variant-2. | Line 7 uses the findings-v2 block the review expects. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in variant-1. | Claims on lines 8 to 13 are stated without hedging words. | MET | CLR-1 is met in variant-2. | Line 8 states its claim without hedging words. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in variant-1. | Line 8 names the file, line and row counts. | MET | CLR-2 is met in variant-2. | Line 8 names the two rows and tasks. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in variant-1. | Each finding on lines 8 to 13 is one sentence with one point. | MET | CLR-3 is met in variant-2. | Line 8 ends with its purpose: 'a mapping-only error'. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | CLR-4 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| CLR-5 | Actionable next steps or decision points clearly identified | NOT MET | CLR-5 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | CLR-5 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | RISK-1 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | RISK-2 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | RISK-3 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | RISK-3 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | RISK-4 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | RISK-4 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | NOT MET | RISK-5 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | RISK-5 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| Subtotal |  | 0/5 |  |  | 0/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | INV-1 is not met in variant-1. | No evidence found: searched the findings block and the calibration block. | NOT MET | INV-1 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in variant-1. | Line 8 links a skill table edit to an assertion in a test file. | NOT MET | INV-2 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in variant-1. | Line 12: 'no way given to tell the two apart'. | NOT MET | INV-3 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in variant-1. | Line 8: six rows against an assertion of three. | NOT MET | INV-4 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in variant-1. | Line 8: the Task 2 change breaks a Task 4 check. | NOT MET | INV-5 is not met in variant-2. | No evidence found: searched the findings block and the calibration block. |
| Subtotal |  | 4/5 |  |  | 0/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 18 | 30 | 0.59999999999999998 | 0.71153846153800004 | 0.65576923076899996 |
| variant-2 | 11 | 30 | 0.36666666666666664 | 0.71153846153800004 | 0.53910256410233337 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 4/5 | true |
| variant-2 | 0/5 | false |

Floor suspended: false
Floor warning: None

### Selected base

variant-1
<!-- END VALIDATED SCORING -->
