# Base Selection: reviewer card comparison (plan review for sub-issue 1799)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

| Metric | Weight | reviewer-1-card | reviewer-2-card | How computed |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 0.750 | 0.375 | Share of the 8 distinct real findings of the two cards (diff-analysis U-001 to U-007 plus the shared merge-rule finding) that the card raises: 6 of 8 and 3 of 8 |
| Internal consistency (IC) | 0.25 | 1.000 | 1.000 | No contradiction found inside either card |
| Specificity ratio (SR) | 0.15 | 1.000 | 1.000 | Numbers and line references against vague words, counted by build_scoring_record.py |
| Dependency completeness (DC) | 0.15 | 1.000 | 1.000 | No unresolved internal reference in either card |
| Section coverage (SC) | 0.15 | 1.000 | 1.000 | Two H2 sections in each card |
| quant_score | | 0.9250 | 0.8125 | Weighted sum |

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card | The card raises only source lines 123-124 of the delivery rules (F5); source lines 120, 125 and 129 are not addressed (conceded in round1-variant-1, Concessions item 2). | MET | COMP-1 is met in reviewer-2-card | Audit: 'I checked the full source against all 44 coverage rows, not just the unmatched rows.' |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | F3 (interrupt while the put-back also fails) and F4 (deleting the temp folder fails after a good swap). | NOT MET | COMP-2 is not met in reviewer-2-card | No evidence found - searched Audit and Findings block; no failure scenario of the replace steps is examined (conceded, round2-variant-2 Response item 2). |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | Audit: the list function 'does not call the lookup that will now use it, so there is no loop'; 'main.py:217 and :413 already treat a false result as a failure'. | MET | COMP-3 is met in reviewer-2-card | F3: the pre-start check of issue 1787; F1: merging origin/integration before every commit. |
| COMP-4 | Defines success/completion criteria | NOT MET | COMP-4 is not met in reviewer-1-card | No evidence found - searched Audit and Findings block; the card has no verdict line or pass rule. | MET | COMP-4 is met in reviewer-2-card | '**Verdict: FAIL.** Two required delivery steps are missing.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | 'nothing was run' plus 'I inferred this ... I did not observe it' explicitly exclude runtime checks from the audit; that is a stated scope limit. | MET | COMP-5 is met in reviewer-2-card | 'No commands or tests were run, and nothing was changed. Runtime behavior remains unverified because this is a pre-execution review.' |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 is met in reviewer-1-card | F2's claim is conditional ('with a target outside the home') and true as written; the audit says both names contain 'link', which is true, and the finding line claims early passing only for the dangling-link test. No false statement remains. | NOT MET | CORR-1 is not met in reviewer-2-card | F2 says the plan 'does not deliver ... the three evidence items', but the logs are produced at plan lines 53, 69, 98 and 117 (conceded, round1-variant-2 Concessions item 3). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-card | F1's repair, asserting 'is a link or a file, not a folder', uses the refusal text the plan already fixes at plan line 80. | MET | CORR-2 is met in reviewer-2-card | F1's remedy is one constraint line ('add explicit commit constraints'). |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in reviewer-1-card | One findings-v2 vocabulary throughout: CRITICAL, MAJOR, MINOR with unpassable-check, contradiction, missing-requirement. | MET | CORR-3 is met in reviewer-2-card | 'Blocking (Missing)' and MAJOR are used the same way in F1 and F2. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | No opposing claims between the Audit bullets and findings F1-F6. | MET | CORR-4 is met in reviewer-2-card | The verdict line (two missing delivery steps, one further omission) matches the findings block (two blocking, one not). |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Every finding carries plan or source line citations; the audit cites install_skill.py:59-60 and main.py:217, :413. | MET | CORR-5 is met in reviewer-2-card | Each audit bullet ends with 'Evidence:' and file:line ranges; each finding cites source and plan lines. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | Audit facts come before the findings they support. | MET | STR-1 is met in reviewer-2-card | Verdict, audit bullets, limits, then the findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | Two H2 sections (Audit, Findings block), no orphaned subsections. | MET | STR-2 is met in reviewer-2-card | Two H2 sections, no orphaned subsections. |
| STR-3 | Clear separation of concerns between sections | NOT MET | STR-3 is not met in reviewer-1-card | A status table and a note about a blocked message sit between the audit and the findings block. | MET | STR-3 is met in reviewer-2-card | Audit holds what is delivered; the findings block holds the defects; nothing else is on the card. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | NOT MET | STR-4 is not met in reviewer-1-card | No evidence found - the audit text does not point to finding ids and there are no cross-references. | NOT MET | STR-4 is not met in reviewer-2-card | No evidence found - the verdict's 'two required delivery steps' is not linked to F1 and F2. |
| STR-5 | Follows conventions of the artifact type | NOT MET | STR-5 is not met in reviewer-1-card | The card carries a DONE/NEXT status table and no verdict, which a review card does not hold (conceded, round1-variant-1 Concessions item 5). | MET | STR-5 is met in reviewer-2-card | Ends with '## Findings block', a fenced findings-v2 block and a self-report line; no MINOR finding is blocking. |
| Subtotal |  | 2/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card | Direct wording: 'cannot fail', 'Assert is a link or a file, not a folder', 'Require &lt;home&gt;/.claude/skills and seeded files'. | MET | CLR-1 is met in reviewer-2-card | No hedging words; 'Blocking (Missing)' is explicit. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete references: 'first 30 characters of the test name', 'File exists: &lt;target path&gt;', install_skill.py:59-60. | MET | CLR-2 is met in reviewer-2-card | Concrete references: source.md:104-115, plan lines 38-49, install_skill.py:26-37. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Audit = what holds; 'The main fault' = the blocking defect; Findings block = the defects. | MET | CLR-3 is met in reviewer-2-card | Each audit bullet has one subject: the tests, the acceptance checks, the coverage rows. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in reviewer-1-card | 'INF-030', 'INF-040' and 'tmp_path' are used without definition. | NOT MET | CLR-4 is not met in reviewer-2-card | 'INF-040', 'INF-037' and 'coverage matrix' are used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-card | F1, F2, F3 and F5 each state the change to make. | MET | CLR-5 is met in reviewer-2-card | F1: 'add explicit commit constraints'; F3: 'Add the missing coverage row and identify the check's evidence'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in reviewer-1-card | No evidence found - severities are given per finding, but no probability for any risk. | NOT MET | RISK-1 is not met in reviewer-2-card | No evidence found - no probability for any risk. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in reviewer-1-card | F4 and F6 state no mitigation; searched all findings. | NOT MET | RISK-2 is not met in reviewer-2-card | F2 states the gap with no mitigation; searched all findings. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card | F3: the failure mode (interrupt, put-back fails) with the recovery rule 'never delete the temp folder while it holds old and the target is missing'. | NOT MET | RISK-3 is not met in reviewer-2-card | No evidence found - no failure mode with a recovery procedure (searched Audit and Findings block). |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-card | Audit: pytest's folder naming and Python's copytree behaviour; F4: 'update calls the skills step with no guard (main.py:413)'. | MET | RISK-4 is met in reviewer-2-card | F3: issue 1787 'changes the same source lookup'; F1: the development branch must be merged before every commit. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | F1 and F2 name checks that cannot detect a missing fix (the 'link' assertion; the unseeded home). | MET | RISK-5 is met in reviewer-2-card | The failing-before and passing-after lines are the mechanism that shows the tests detect the defect; a finding that names their absence from the delivery addresses validation. |
| Subtotal |  | 3/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in reviewer-1-card | Audit: the planned changes for 'every skill failed' and 'no shipped skills' produce the stated results (the empty-list case). | NOT MET | INV-1 is not met in reviewer-2-card | No evidence found - no empty or single-element case discussed (searched Audit and Findings block). |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card | F4: an unguarded delete in the single-skill installer surfaces through 'update' (main.py:413). | NOT MET | INV-2 is not met in reviewer-2-card | No evidence found - no cross-component state discussed. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card | F1: the assertion guard cannot fail; F3: the keep rule lacks the 'holds old and target missing' guard. | MET | INV-3 is met in reviewer-2-card | F1: 'Task 5 being last does not enforce either required action', a missing guard on commit order. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | INV-4 is not met in reviewer-1-card | The card compares no two counts or ranges; the 30-character limit is evidence for INV-5, not a count divergence. | MET | INV-4 is met in reviewer-2-card | Audit compares counts between source and plan: 'All twelve required tests', 'The three source acceptance checks', 'all 44 coverage rows'. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | F1: the test name, pytest's folder naming and the path in the error text combine to make the assertion pass. | NOT MET | INV-5 is not met in reviewer-2-card | No evidence found - no interaction between tasks or components discussed. |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 21 | 30 | 0.69999999999999996 | 0.92500000000000004 | 0.8125 |
| reviewer-2-card | 20 | 30 | 0.66666666666666663 | 0.8125 | 0.73958333333333326 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 4/5 | true |
| reviewer-2-card | 2/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Disagreements between the two passes: 4. Each was re-evaluated with both passes' evidence; the re-evaluation is final (evidence in scoring-record.json).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| COMP-5 | reviewer-1-card | MET | NOT MET | no | MET |
| CORR-1 | reviewer-1-card | MET | NOT MET | no | MET |
| INV-4 | reviewer-1-card | MET | NOT MET | no | NOT MET |
| RISK-5 | reviewer-2-card | MET | NOT MET | no | MET |

## Combined Scoring

| Variant | quant (x0.50) | qual (x0.50) | variant_score |
|---|---|---|---|
| reviewer-1-card | 0.9250 | 0.7000 | 0.8125 |
| reviewer-2-card | 0.8125 | 0.6667 | 0.7396 |

Margin: 0.0729, which is above 0.05, so no tiebreaker was applied. Debate performance for the record: reviewer-1-card won C-001, C-002 and X-002; reviewer-2-card won S-001, S-002, C-003 and X-001.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found the one defect that makes a named acceptance check impossible to meet (the dangling-link test passes before the fix), it is the only card that examined the replace steps, and its claims were confirmed against the code by both advocates. Its lower structure score (no verdict line, off-format status table) changes nothing about the plan.

**Strengths to preserve.** F1 (the "link" assertion cannot fail) as blocking; F2, F3, F4 and F6 with their stated fixes.

**Strengths to incorporate from reviewer-2-card.** The blocking flag on the missing merge rule (its F1, the same gap as base F5); its F2 (publishing the evidence) as Medium; its F3 (pre-start check of issue 1787) as a Note; its explicit verdict line.
