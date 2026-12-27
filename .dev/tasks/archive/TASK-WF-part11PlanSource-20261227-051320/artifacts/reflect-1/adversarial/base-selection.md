# Base Selection Report

## Quantitative Scoring (50% weight)

The cards are short YAML files and the source holds no requirement ids, so requirement coverage counts nine source topics (one shared function, report order, save failure type, callers keep their own messages, fewer lines, guard tests, guards shown failing, out-of-scope files, changelog and closing). Section coverage counts top-level keys.

| Metric | Weight | variant-1 | variant-2 |
|---|---|---|---|
| requirement_coverage | 0.30 | 4/9 (one function, guard tests, out-of-scope, closing) | 2/9 (out-of-scope, closing) |
| internal_consistency | 0.25 | 1.0 | 1.0 |
| specificity_ratio | 0.15 | 1.0 (no vague wording) | 1.0 |
| dependency_completeness | 0.15 | 1.0 (line and code references resolve) | 1.0 |
| section_coverage | 0.15 | 4/5 | 5/5 |
| quant_score | | 0.8033 | 0.7667 |

## Position-Bias Mitigation

Pass 1 (input order) was done by the orchestrator, pass 2 (reverse order) by a separate agent that did not see pass 1. 13 criterion verdicts disagreed (variant-1: 5, variant-2: 8); each was decided in tie.json with both pieces of evidence, listed per row in scoring-record.json.

## Margin

0.0683, above the 0.05 tiebreak threshold. No tiebreaker applied.

## Rationale, strengths to keep and to add

Variant-1 covers more (test file gap, missing-list case) and graded the source omissions by their effect. Keep its four findings and its grades. From variant-2: the test gate as its own item. From the debate: the moved existence check. From the probe: state the one accepted difference.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input: not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Covers all explicit requirements from source input: not met in variant-2 | No evidence found: searched every field and finding of the card |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios: met in variant-1 | F4: '_copy_tree accepts backups=None; the plan's helper appends to the caller's list' | NOT MET | Addresses edge cases and failure scenarios: not met in variant-2 | No evidence found: searched every field and finding of the card |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites: met in variant-1 | F1: 'install_hooks.py:307 also calls it and the plan forbids changing that file' | MET | Includes dependencies and prerequisites: met in variant-2 | F1: 'the excluded hook installer calls it' |
| COMP-4 | Defines success/completion criteria | NOT MET | Defines success/completion criteria: not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Defines success/completion criteria: not met in variant-2 | No evidence found: searched every field and finding of the card |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | Specifies what is explicitly out of scope: not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Specifies what is explicitly out of scope: not met in variant-2 | No evidence found: searched every field and finding of the card |
| Subtotal |  | 2/5 |  |  | 1/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | No factual errors or hallucinated claims: met in variant-1 | F1 cites src/superclaude/cli/install_hooks.py:307, confirmed by a code search | MET | No factual errors or hallucinated claims: met in variant-2 | F1 is tied to src/superclaude/cli/install_hooks.py:307; F2 and F3 match source.md line 48 |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | Technical approaches are feasible with stated constraints: not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Technical approaches are feasible with stated constraints: not met in variant-2 | No evidence found: searched every field and finding of the card |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout: met in variant-1 | all four findings use the plan's own names (backup_if_differs, _copy_tree, Task 2) | MET | Terminology used consistently and accurately throughout: met in variant-2 | uses the plan's names (backup_if_differs, make test, install_keep.py) |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions (cross-validated with quantitative IC metric): met in variant-1 | F1 to F4 make separate claims; none opposes another | MET | No internal contradictions (cross-validated with quantitative IC metric): met in variant-2 | F1 to F3 make separate claims |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document: met in variant-1 | F1 gives the reason: 'so the check cannot pass' | MET | Claims supported by evidence or rationale within the document: met in variant-2 | F1 to F3 each give a reason |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering (prerequisites before dependents): met in variant-1 | the blocking finding F1 is listed before the three minor ones | MET | Logical section ordering (prerequisites before dependents): met in variant-2 | header fields come before 'findings:', which opens with the code defect F1 |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth (no orphaned subsections): met in variant-1 | every finding row has the same id, severity, blocking, claim shape | MET | Consistent hierarchy depth (no orphaned subsections): met in variant-2 | every finding row has the same shape |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections: met in variant-1 | one finding per row (F1 to F4) | MET | Clear separation of concerns between sections: met in variant-2 | one finding per row |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present (table of contents, cross-references, or index): met in variant-1 | finding IDs F1-F4 and 'plan_line: 56' are cross-references into the plan | MET | Navigation aids present (table of contents, cross-references, or index): met in variant-2 | finding IDs F1-F3 and 'plan_line' 56, 24, 24 are cross-references into the plan |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type: met in variant-1 | YAML card with persona, model_class, model, findings | MET | Follows conventions of the artifact type: met in variant-2 | YAML card with persona, model_class, model, findings |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language (no "should consider", "might", "as appropriate"): met in variant-1 | claims are direct, for example 'the check cannot pass' | MET | Unambiguous language (no "should consider", "might", "as appropriate"): met in variant-2 | claims are direct |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract (specific actions, not general principles): met in variant-1 | F3 names tests/cli/test_install_failures.py | MET | Concrete rather than abstract (specific actions, not general principles): met in variant-2 | F1 names line 56 and install_hooks.py:307 |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement or can be summarized in one sentence: met in variant-1 | each finding is one claim | MET | Each section has a clear purpose statement or can be summarized in one sentence: met in variant-2 | each finding is one claim |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use: not met in variant-1 | No evidence found: no term is defined anywhere in the card; the absence of acronyms is not a definition | NOT MET | Acronyms and domain terms defined on first use: not met in variant-2 | No evidence found: no term is defined anywhere in the card; the absence of acronyms is not a definition |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified: met in variant-1 | 'blocking: true' on F1 against 'blocking: false' on F2-F4 marks the decision point | MET | Actionable next steps or decision points clearly identified: met in variant-2 | 'blocking: true' marks each item to resolve |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment: not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Identifies at least 3 risks with probability and impact assessment: not met in variant-2 | No evidence found: searched every field and finding of the card |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk: not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Provides mitigation strategy for each identified risk: not met in variant-2 | No evidence found: searched every field and finding of the card |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | Addresses failure modes and recovery procedures: not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Addresses failure modes and recovery procedures: not met in variant-2 | No evidence found: searched every field and finding of the card |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | Considers external dependencies and their failure scenarios: not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Considers external dependencies and their failure scenarios: not met in variant-2 | No evidence found: searched every field and finding of the card |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | NOT MET | Includes monitoring or validation mechanism for risk detection: not met in variant-1 | No evidence found: F2 and F3 report missing checks but give no monitoring or detection mechanism | NOT MET | Includes monitoring or validation mechanism for risk detection: not met in variant-2 | No evidence found: F2 asks for a test gate but gives no risk detection mechanism |
| Subtotal |  | 0/5 |  |  | 0/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | Addresses boundary conditions for collections (empty, single-element, maximum size): not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Addresses boundary conditions for collections (empty, single-element, maximum size): not met in variant-2 | No evidence found: searched every field and finding of the card |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries: met in variant-1 | F4: the helper appends to the caller's list 'without saying how None is handled' (state passed between functions) | NOT MET | Handles state variable interactions across component boundaries: not met in variant-2 | No evidence found: searched every field and finding of the card |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps (missing validation, unguarded type assumptions): met in variant-1 | F4 names a missing None guard: 'without saying how None is handled' | NOT MET | Identifies guard condition gaps (missing validation, unguarded type assumptions): not met in variant-2 | No evidence found: F2 is a missing process step, not a missing guard or validation in code |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges): not met in variant-1 | No evidence found: searched every field and finding of the card | NOT MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges): not met in variant-2 | No evidence found: searched every field and finding of the card |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine: met in variant-1 | F1 covers the effect of the hook installer on the plan's one-caller check | MET | Considers interaction effects when features or components combine: met in variant-2 | F1: the one-caller check collides with 'the excluded hook installer' (same standard as variant-1) |
| Subtotal |  | 3/5 |  |  | 1/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 18 | 30 | 0.59999999999999998 | 0.80333333333333334 | 0.70166666666666666 |
| variant-2 | 15 | 30 | 0.5 | 0.76666666666666672 | 0.6333333333333333 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 3/5 | true |
| variant-2 | 1/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1
<!-- END VALIDATED SCORING -->
