# Base Selection Report

## Quantitative Scoring (50% weight)

Counted by a script from the text of the two cards. "Claims" are the sentences of three words or more before the findings block.

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
| requirement_coverage | 0.30 | 0.60 (3 of 5: REQ-1741001 and 003 by id, 005 by three consecutive words) | 0.60 (3 of 5: REQ-1741001, 003 and 004 by id) |
| internal_consistency | 0.25 | 1.00 (0 contradictions in 43 claims; contradictions were read by hand) | 1.00 (0 in 29 claims; read by hand) |
| specificity_ratio | 0.15 | 1.00 (25 concrete, 0 vague) | 1.00 (15 concrete, 0 vague) |
| dependency_completeness | 0.15 | 1.00 (9 of 9 finding references resolve) | 1.00 (4 of 4) |
| section_coverage | 0.15 | 1.00 (4 of 4 sections) | 1.00 (4 of 4 sections) |
| **quant_score** | | **0.88** | **0.88** |

One oddity outside the scores: Variant 2's header names one model (`claude-haiku-5-5`) while its self-report names another maker's model with "exact model identifier unavailable". Which model wrote it was not established here.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input: not met | No evidence found of a check of REQ-1741004 or REQ-1741002; searched all sections. The card says only 'Requirements audited: 5. All are mapped to tasks.' | MET | Covers all explicit requirements from source input: met | 'Spec units audited: 11, counting five listed criteria and six separate body instructions'. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios: met | F1 to F5 are edge cases: 'max token: 128,000', a field list in a code span, null and None literals. | NOT MET | Addresses edge cases and failure scenarios: not met | One case does not cover the edge cases of a scanner rule; the advocate conceded a large gap. |
| COMP-3 | Includes dependencies and prerequisites | NOT MET | Includes dependencies and prerequisites: not met | No evidence found of dependencies or prerequisites; searched Deviations, Adherence summary, Notes. | MET | Includes dependencies and prerequisites: met | Notes: 'does not verify completion of the prescribed planning route, enforcement of the trial hold'. |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria: met | Each blocking row says what makes it pass: 'allow only colon or equals sign for these two name shapes, and add quiet tests'. | NOT MET | Defines success/completion criteria: not met | No evidence found of what would make F1 pass; searched Deviations and Findings block. |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | Specifies what is explicitly out of scope: not met | No evidence found of an out-of-scope statement; searched all sections. | NOT MET | Specifies what is explicitly out of scope: not met | The criterion asks for what is out of scope. |
| Subtotal |  | 2/5 |  |  | 2/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims: not met | A wrong citation is a factual error, conceded in both rebuttals, though the claim itself is true. | NOT MET | No factual errors or hallucinated claims: not met | F3 is classed 'Drift' though nothing has been carried out; conceded in both rounds. |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | Technical approaches are feasible with stated constraints: not met | Two fixes (F2, F5) conflict with REQ-1741001 or plan:64 as worded; both advocates showed it. | NOT MET | Technical approaches are feasible with stated constraints: not met | No evidence found of a technical approach; no row has a fix. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout: met | Blocking (Decision) and Medium are used as the grading rule defines them in every row. | NOT MET | Terminology used consistently and accurately throughout: not met | 'Drift' is used for plan defects, against sc-reflect-protocol SKILL.md lines 39-40. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions (cross-validated with quantitative IC metric): met | No contradiction found inside the card: 'FAIL, 3 blocking findings' matches F1 to F3 and the findings block. | MET | No internal contradictions (cross-validated with quantitative IC metric): met | No contradiction found inside the card's findings; F2's MEDIUM label and Blocking grade are allowed to differ by the grading rule. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document: met | Each row pairs a made-up example with a plan line, for example F3: plan:35. | MET | Claims supported by evidence or rationale within the document: met | Every row cites a path and line, for example source.md:21 for F2. |
| Subtotal |  | 3/5 |  |  | 2/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering (prerequisites before dependents): met | Verdict, then Deviations, Adherence summary, Notes, Findings block. | MET | Logical section ordering (prerequisites before dependents): met | Verdict, then Deviations, Adherence summary, Notes, Findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth (no orphaned subsections): met | One level of '##' headings under the title; no orphans. | MET | Consistent hierarchy depth (no orphaned subsections): met | One level of '##' headings under the title; no orphans. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections: met | Faults are in Deviations, limits of the review in Notes ('I ran no code'). | MET | Clear separation of concerns between sections: met | Findings, counts and unverified items are kept apart. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present (table of contents, cross-references, or index): met | Rows are numbered and cross-referred: 'The quiet tests at plan:45 and plan:64 cover none of F1 to F3'. | MET | Navigation aids present (table of contents, cross-references, or index): met | Numbered rows with full paths and line numbers. |
| STR-5 | Follows conventions of the artifact type | NOT MET | Follows conventions of the artifact type: not met | The Deviations table lacks the Category and Evidence columns of the reviewer format (reflect-reviewer.md:84). | MET | Follows conventions of the artifact type: met | Uses all six columns of the reviewer format (reflect-reviewer.md:84). |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language (no "should consider", "might", "as appropriate"): met | Plain statements: 'Do not run the plan as written'. No vague terms found by the text count. | MET | Unambiguous language (no "should consider", "might", "as appropriate"): met | Firm statements: 'The specification says to report only counts.' No vague terms found by the text count. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract (specific actions, not general principles): met | Concrete text in every row: 'the access_token is expired'. | NOT MET | Concrete rather than abstract (specific actions, not general principles): not met | F1 describes the shape in words and gives no literal example. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement or can be summarized in one sentence: met | Each section states one thing; Notes holds only what was not checked. | MET | Each section has a clear purpose statement or can be summarized in one sentence: met | Each section states one thing. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use: not met | 'T1 card' and 'REQ-1741001' are used without saying what they are. | NOT MET | Acronyms and domain terms defined on first use: not met | 'Coverage matrix' and 'requirement-bearing spans' are not explained. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified: met | All five rows end with 'Fix:' or an equivalent instruction. | NOT MET | Actionable next steps or decision points clearly identified: not met | No row says what to change; F2 says only that the output 'must be reconciled'. |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment: not met | No evidence found of probability for any risk; searched all sections. Impact only. | NOT MET | Identifies at least 3 risks with probability and impact assessment: not met | No evidence found of probability for any risk; searched all sections. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Provides mitigation strategy for each identified risk: met | Each of F1 to F5 carries its own fix. | NOT MET | Provides mitigation strategy for each identified risk: not met | No evidence found of a mitigation; searched F1 to F4. |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | Addresses failure modes and recovery procedures: not met | Names a failure ('the plan's checks would pass with these false alarms present') but no recovery. | NOT MET | Addresses failure modes and recovery procedures: not met | No evidence found of recovery steps; searched all sections. |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | Considers external dependencies and their failure scenarios: not met | Notes that the GitHub comment was not checked, but not what follows if it is wrong. | NOT MET | Considers external dependencies and their failure scenarios: not met | Mentions the trial hold as unverified but no failure scenario. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection: met | Asks for quiet tests and says why the 687-issue comparison cannot detect the risk. | NOT MET | Includes monitoring or validation mechanism for risk detection: not met | The criterion asks for a mechanism; none is proposed. |
| Subtotal |  | 2/5 |  |  | 0/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original.md verdict | variant-1-original.md claim | variant-1-original.md evidence | variant-2-original.md verdict | variant-2-original.md claim | variant-2-original.md evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | Addresses boundary conditions for collections (empty, single-element, maximum size): not met | No evidence found on empty, single or maximum-size collections; searched F1 to F5. | NOT MET | Addresses boundary conditions for collections (empty, single-element, maximum size): not met | No evidence found on empty, single or maximum-size collections; searched F1 to F4. |
| INV-2 | Handles state variable interactions across component boundaries | NOT MET | Handles state variable interactions across component boundaries: not met | No evidence found on state shared between components; searched all sections. | NOT MET | Handles state variable interactions across component boundaries: not met | No evidence found on state shared between components; searched all sections. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps (missing validation, unguarded type assumptions): met | F1, F2 and F5 are gaps in guards: the joiner guard, the list guard, the reference exemption. | MET | Identifies guard condition gaps (missing validation, unguarded type assumptions): met | F1 is a gap in the list guard: digits are excluded from names (plan:35). |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges): not met | Stating a threshold is not covering a count error; the probe found that gap later (INV-007). | NOT MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges): not met | No evidence found on counts or bounds; searched F1 to F4. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine: met | F5 combines the exemption with the old pattern: 'the old pattern cannot see it because of the underscore'. | NOT MET | Considers interaction effects when features or components combine: not met | No evidence found on interactions between rules; searched F1 to F4. |
| Subtotal |  | 2/5 |  |  | 1/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original.md | 17 | 30 | 0.56666666666666665 | 0.88 | 0.72333333333333338 |
| variant-2-original.md | 12 | 30 | 0.40000000000000002 | 0.88 | 0.64000000000000001 |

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

## Position-Bias Mitigation

Both passes were made by the orchestrator in one session, forward (Variant 1 then 2) and then reverse. They are two readings by the same evaluator, not two independent evaluators. Six criterion and variant pairs differed and were read again with both pieces of evidence:

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CORR-1 | 1 | MET | NOT MET | DISAGREE | NOT MET |
| CORR-2 | 1 | MET | NOT MET | DISAGREE | NOT MET |
| INV-4 | 1 | MET | NOT MET | DISAGREE | NOT MET |
| COMP-2 | 2 | MET | NOT MET | DISAGREE | NOT MET |
| COMP-5 | 2 | MET | NOT MET | DISAGREE | NOT MET |
| RISK-5 | 2 | MET | NOT MET | DISAGREE | NOT MET |

Disagreements re-evaluated: 6. Final verdicts changed from pass 1: 6. All other pairs agreed.

## Margin and Tiebreaker

- Margin: 8.3 points, above the 5-point line. Tiebreaker applied: No.
- For information, debate points won outright: Variant 1 six, Variant 2 two, merge both seven.

## Selection Rationale

Variant 1 (reviewer-1, analyzer) is the base. The text measures tie, so the rubric decides: Variant 1 gives a worked example and a fix for every finding and covers more gaps in the rule. Variant 2's own advocate called it "stronger as a base". The blind-calibrated confidence points the same way for its blocking findings (0.87 to 0.88 against 0.80 and 0.50), but was not an input to the score.

### Strengths to Preserve from Base

1. F1 to F5, each with an example that behaves as claimed.
2. The point that the plan's quiet tests (plan:45, plan:64) cover none of F1 to F3, and that the saved-issue count cannot stand in for them.

### Strengths to Incorporate from Non-Base Variants

1. From Variant 2, F1: digit-bearing field lists, same plan line as Variant 1 F3.
2. From Variant 2, F2: issue numbers in the comparison output, lowered to Medium.
3. From Variant 2, F3 and F4: the coverage-matrix gap and the scope record, both Notes.
4. From Variant 2: full paths and evidence for each finding.

### Not from either card

The invariant probe found faults that neither card has. They enter the merged list with the probe named as their source, never credited to a reviewer.
