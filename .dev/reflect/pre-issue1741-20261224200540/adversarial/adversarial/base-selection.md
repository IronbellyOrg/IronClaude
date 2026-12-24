# Base Selection

## Quantitative Scoring (metric detail)
| Metric (weight) | Variant 1 | Variant 2 |
|---|---|---|
| Requirement ids named (0.30) | 3/5 = 0.60 | 1/5 = 0.20 |
| Internal consistency (0.25), estimated | 0.95 (claim in findings block wider than its own fix) | 0.93 ("1 spec unit" against two rows) |
| Specificity (0.15) | 1.0 | 1.0 |
| References resolve (0.15) | 1.0 | 1.0 |
| Section coverage (0.15) | 4/4 | 4/4 |

## Position-Bias Mitigation
Both passes were done by the orchestrator in one context and the second repeats the first verdicts, so this is not an independent check of position bias. 0 disagreements recorded.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | COMP-1 is met in variant-1-original.md | Adherence: '5 numbered, plus faults M1 to M8 and M10' | MET | COMP-1 is met in variant-2-original.md | Adherence: 'Spec units audited: 25' |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in variant-1-original.md | Findings 3 and 4: unclosed quote; single ungrouped number | NOT MET | COMP-2 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| COMP-3 | Includes dependencies and prerequisites | NOT MET | COMP-3 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | MET | COMP-3 is met in variant-2-original.md | 'Unverified: 2 units, the brainstorm/design prerequisite' |
| COMP-4 | Defines success/completion criteria | NOT MET | COMP-4 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | COMP-4 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in variant-1-original.md | Notes: 'I did not open the saved issue list' | MET | COMP-5 is met in variant-2-original.md | Notes: 'No tests were run, no saved issues were opened' |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | MET | CORR-1 is met in variant-2-original.md | No false claim found by either round; empty literals confirmed flagged |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in variant-1-original.md | Fix under Finding 1: move the checks to Task 2 (probe INV-005 traced the widened form as meetable) | NOT MET | CORR-2 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in variant-1-original.md | 'added check' and 'old pattern' used the same way throughout | MET | CORR-3 is met in variant-2-original.md | 'unchanged pattern' used consistently |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | CORR-4 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | CORR-4 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in variant-1-original.md | Deviations table has an Evidence column with plan lines | MET | CORR-5 is met in variant-2-original.md | F1 cites plan and scanner lines |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in variant-1-original.md | Deviations, summary, notes, findings block in that order | MET | STR-1 is met in variant-2-original.md | Header, deviations, summary, notes, findings block |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in variant-1-original.md | Flat H2 sections | MET | STR-2 is met in variant-2-original.md | Flat H2 sections |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in variant-1-original.md | Table, detail, summary and notes are separate | MET | STR-3 is met in variant-2-original.md | Table, summary and notes are separate |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in variant-1-original.md | Numbered findings cross-referenced by 'Finding 1', 'Finding 2' | MET | STR-4 is met in variant-2-original.md | F1/F2 ids cross-referenced between table and block |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in variant-1-original.md | Ends with a findings-v2 block | MET | STR-5 is met in variant-2-original.md | Ends with a findings-v2 block |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in variant-1-original.md | Claims are stated flatly, no hedging words | MET | CLR-1 is met in variant-2-original.md | Verdict: 'FAIL. One blocking contradiction' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in variant-1-original.md | Concrete examples: 'token: null', 'ab,cd*' | MET | CLR-2 is met in variant-2-original.md | Names the five literals and the line |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in variant-1-original.md | Each section heading states its purpose | MET | CLR-3 is met in variant-2-original.md | Each section heading states its purpose |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | CLR-4 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in variant-1-original.md | 'Fix.' paragraph names the plan line and the edit | NOT MET | CLR-5 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | RISK-1 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | RISK-2 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | RISK-3 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | RISK-3 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | RISK-4 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | RISK-4 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in variant-1-original.md | Fix asks for removal tests in Task 2 | NOT MET | RISK-5 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| Subtotal |  | 1/5 |  |  | 0/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | INV-1 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | INV-1 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| INV-2 | Handles state variable interactions across component boundaries | NOT MET | INV-2 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | INV-2 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in variant-1-original.md | Finding 3: no rule for a missing closing mark | NOT MET | INV-3 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | INV-4 is not met in variant-1-original.md | No evidence found in the card's table, summary or notes | NOT MET | INV-4 is not met in variant-2-original.md | No evidence found in the card's table, summary or notes |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in variant-1-original.md | Finding 1: the added check interacts with the unchanged pattern | MET | INV-5 is met in variant-2-original.md | F1: 'An added exemption cannot undo that flag' |
| Subtotal |  | 2/5 |  |  | 1/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original.md | 18 | 30 | 0.59999999999999998 | 0.86750000000000005 | 0.73375000000000001 |
| variant-2-original.md | 15 | 30 | 0.5 | 0.74250000000000005 | 0.62125000000000008 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original.md | 2/5 | true |
| variant-2-original.md | 1/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1-original.md
<!-- END VALIDATED SCORING -->

## Margin and Rationale
Margin is above 5%, so no tiebreaker. Variant 1 carries the shared blocker with a fix (too narrow, widened in round 2) and three further findings the debate upheld.
- Keep from variant 1: all four findings.
- Take from variant 2: the tie between the quiet check and the removal check; the missing coordinator confirmation (raised by its advocate in round 1); its matrix note as a Note.
