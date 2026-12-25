# Base Selection: reviewer card comparison (plan review for sub-issue 1801)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

| Metric (weight) | reviewer-1-card | reviewer-2-card | How it was computed |
|---|---|---|---|
| Requirement coverage (0.30) | 0.8333 | 0.6667 | Share of the 6 distinct real findings of the two cards the card raises (broken opt-out test, test filter, fresh-install check, recorded commit, isolation rule, stale documents): 5 and 4 |
| Internal consistency (0.25) | 0.9167 | 0.9167 | One label conflict in about twelve claims in each card (Medium against LOW; Drift and MEDIUM against Blocking and MAJOR) |
| Specificity ratio (0.15) | 1.0000 | 1.0000 | Concrete number references against vague words, counted by build_scoring_record.py |
| Dependency completeness (0.15) | 1.0000 | 1.0000 | No unresolved internal reference in either card |
| Section coverage (0.15) | 1.0000 | 1.0000 | H2 sections: 4 and 4 |
| **Quantitative score** | **0.9292** | **0.8792** | |

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card | The card made no pass from the source clauses to the plan: it misses the second half of the isolation rule (source line 83), conceded in round1-variant-1 (Concessions) and round2-variant-1 (Response to criticisms, item 2). | MET | COMP-1 is met in reviewer-2-card | 'Spec units audited: 45, comprising the 42 supplied inferred rows and three omitted ordering requirements'; it alone found the dropped half of source line 83. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | Row 1: the opt-out fixture with both older pinned plugins switched off; row 4: a recorded commit that differs from the pin makes every run update again. | MET | COMP-2 is met in reviewer-2-card | F3: the opt-out fixture that disables only two catalogue plugins before asserting that no catalogue exists. |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | 'The nine-plus-one split of odd Orca replies against launch.py' and row 5 (two documents that depend on the Orca behaviour). | MET | COMP-3 is met in reviewer-2-card | F5: the safe-settings prerequisite and the two ordering rules; 'Not independently verified: 1, completion of the prerequisite safe-settings work'. |
| COMP-4 | Defines success/completion criteria | NOT MET | COMP-4 is not met in reviewer-1-card | No evidence found - the header says '5 (2 blocking)' but the card has no verdict line or pass rule. | MET | COMP-4 is met in reviewer-2-card | 'Verdict: FAIL' and 'Total deviations: 5, comprising 4 blocking findings and 1 minor coverage-record finding'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | 'Not checked: I ran no tests or code' and 'I did not verify the upstream plugin, its commit, or how Claude Code treats a subfolder source.' | MET | COMP-5 is met in reviewer-2-card | 'I ran no commands, tests, installer steps or network requests' and 'Upstream contents and actual plugin loading remain unchecked.' |
| Subtotal |  | 3/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 is met in reviewer-1-card | All five findings held in both rounds; that the filter selects the opt-out test was confirmed by run output (diff of the debate, observation O1). | MET | CORR-1 is met in reviewer-2-card | The statements of fact held in both rounds; what was wrong is the grade of F1 and F4, which is counted under CORR-3. |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | CORR-2 is not met in reviewer-1-card | The first-named fix of a blocking finding would leave the check unpassable; conceded by the card's own advocate in both rounds. The alternative it names (a second expected failure) works, but an implementer would take the first. | NOT MET | CORR-2 is not met in reviewer-2-card | No evidence found - the card states no fix or approach for any finding (conceded in round1-variant-2 and round2-variant-2). |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | CORR-3 is not met in reviewer-1-card | Rows 4 and 5 say 'Medium' in the text and LOW in the severity column; row 1 is labelled Regression while the summary counts 'Regression: 0'. | NOT MET | CORR-3 is not met in reviewer-2-card | Every row is labelled Drift and MEDIUM in the table while the text of four says 'Blocking' and the block says MAJOR. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | The two statements are reconciled inside the card; the confusing label is already counted under CORR-3. | MET | CORR-4 is met in reviewer-2-card | The verdict line (4 blocking, 1 minor) matches the blocking flags of the block; the table label mismatch is counted under CORR-3. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Every row has an 'Evidence (file:line)' cell, for example tests/cli/test_install_user_setup.py:304-323 and src/superclaude/cli/install_user_setup.py:474-478. | MET | CORR-5 is met in reviewer-2-card | Every row has an 'Evidence (file:line)' cell with full paths and line numbers. |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | Header, Deviations, Adherence summary, Notes (Fixes, checked, not checked), Findings block. | MET | STR-1 is met in reviewer-2-card | Header with verdict, Deviations, Adherence summary, Notes, Findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | Four H2 sections, bold sub-heads only inside Notes, no orphaned subsection. | MET | STR-2 is met in reviewer-2-card | Four H2 sections, no orphaned subsection. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-card | Deviations hold the defects, Fixes the changes, 'What I checked and found sound' the method, 'Not checked' the limits. | NOT MET | STR-3 is not met in reviewer-2-card | A finding on a review input sits in the same table as the plan's defects, so the debate had to set it apart (conceded in round2-variant-2). |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in reviewer-1-card | The Fixes and the summary refer to the table by row number ('Row 1', 'Rows 3 and 4'). | MET | STR-4 is met in reviewer-2-card | The ids F1 to F5 link the table rows to the findings block. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in reviewer-1-card | Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line. | MET | STR-5 is met in reviewer-2-card | Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card | Direct wording: 'so Task 3's acceptance check cannot pass', 'The new pinned Understand-Anything stays on, so the folder is written'. | MET | CLR-1 is met in reviewer-2-card | Direct wording: 'The completion check cannot pass after only the prescribed changes.' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete references: test lines 307-311, plan lines 73, 105 and 129, install_user_setup.py:594. | MET | CLR-2 is met in reviewer-2-card | Concrete references: source.md:66, plan lines 73, 135 and 139-140, test lines 307-323. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Each section has one job (see STR-3). | MET | CLR-3 is met in reviewer-2-card | Each row has one subject and one consequence. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | CLR-4 is met in reviewer-1-card | Plain words throughout; no undefined code or shorthand in the text. | NOT MET | CLR-4 is not met in reviewer-2-card | 'Drift', 'INF-022' and 'Authorized expansion: 2' are used without definition or itemisation. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-card | 'Fixes' gives a change for rows 1 to 4. | NOT MET | CLR-5 is not met in reviewer-2-card | No evidence found - no finding states a change or a next step. |
| Subtotal |  | 5/5 |  |  | 3/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in reviewer-1-card | No evidence found - a severity per row, but no likelihood for any risk. | NOT MET | RISK-1 is not met in reviewer-2-card | No evidence found - no likelihood for any risk. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in reviewer-1-card | Row 5 (two documents) has no fix; searched the Fixes list. | NOT MET | RISK-2 is not met in reviewer-2-card | No evidence found - no mitigation for any finding. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card | Row 4: the failure mode (every run updates over the network again) with its check (run the installer twice). | MET | RISK-3 is met in reviewer-2-card | F1: 'The plugin can therefore meet every planned completion check without being shown to install or load.' |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-card | Row 4 and 'Not checked': what Claude Code records for a plugin taken from a subfolder is outside this repository and unverified. | MET | RISK-4 is met in reviewer-2-card | 'Upstream contents and actual plugin loading remain unchecked' and the unverified prerequisite work. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | Fix for rows 3 and 4: 'have them run the installer twice. The second run should report already installed'. | MET | RISK-5 is met in reviewer-2-card | F1 names the missing validation: the fresh installation and plugin-loading check on a disposable workspace. |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in reviewer-1-card | Row 1 is the empty case: no pinned plugin on must leave no catalogue folder, and the new default makes the set non-empty. | MET | INV-1 is met in reviewer-2-card | F3: with the two older catalogue plugins off the catalogue must not be written; a third enabled one changes that. |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card | Row 1: the settings written by the merge decide what the plugin step does next (test lines 304-323 against installer lines 474-478). | MET | INV-2 is met in reviewer-2-card | F4: the process's HOME and path overrides at import time against the home passed as an argument. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | NOT MET | INV-3 is not met in reviewer-1-card | No evidence found - no missing guard is named; the isolation rule of source line 83 was missed. | MET | INV-3 is met in reviewer-2-card | F4: 'Passing a temporary home argument and replacing program calls does not set the process's HOME or its other path overrides before import.' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-card | 'The settings count of 28', 'The single match for acceptance check 1', 'The nine-plus-one split of odd Orca replies'. | MET | INV-4 is met in reviewer-2-card | '45, comprising the 42 supplied inferred rows and three omitted ordering requirements'; 'finding counts and requirement counts differ'. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | Row 2: the test added in Task 2 and the filter of Task 3 combine into a check that cannot pass. | MET | INV-5 is met in reviewer-2-card | F2: the browser test added earlier and the migration task's filter combine into a check that cannot pass. |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 23 | 30 | 0.76666666666666672 | 0.9291666666666667 | 0.84791666666666665 |
| reviewer-2-card | 23 | 30 | 0.76666666666666672 | 0.87916666666666665 | 0.82291666666666674 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 4/5 | true |
| reviewer-2-card | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Disagreements between the two passes: 4. Each was re-evaluated with both passes' evidence; the re-evaluation is final (evidence in scoring-record.json).

| Criterion | Variant | Pass 1 | Pass 2 | Reconciled | Basis |
|-----------|---------|--------|--------|-----------|-------|
| CORR-2 | reviewer-1-card | MET | NOT MET | NOT MET | The first-named fix of a blocking finding would leave the check unpassable; conceded by the card's own advocate in both rounds. The alternative it names (a second expected failure) works, but an implementer would take the first. |
| CORR-4 | reviewer-1-card | NOT MET | MET | MET | The two statements are reconciled inside the card; the confusing label is already counted under CORR-3. |
| CORR-1 | reviewer-2-card | NOT MET | MET | MET | The statements of fact held in both rounds; what was wrong is the grade of F1 and F4, which is counted under CORR-3. |
| STR-3 | reviewer-2-card | MET | NOT MET | NOT MET | A finding on a review input sits in the same table as the plan's defects, so the debate had to set it apart (conceded in round2-variant-2). |

## Combined Scoring

| Variant | Qualitative | Quantitative | Combined |
|---|---|---|---|
| reviewer-1-card | 0.7667 | 0.9292 | 0.8479 |
| reviewer-2-card | 0.7667 | 0.8792 | 0.8229 |

Margin: 0.0250, which is inside 0.05, so the tiebreaker was applied. Level 1 (debate points won): reviewer-1-card won S-002, X-001 and X-002, reviewer-2-card won S-001, the other four points were qualified or accepted by both: 3 against 1. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found both defects that make a named acceptance check unpassable (the existing opt-out test the new default plugin breaks, and the filter word that selects a test which must still fail), with the fix for the first, and its grades held in Round 2 on the two contested points. Its lower completeness score (no pass over the source clauses, no verdict line) is made up by the other card.

**Strengths to preserve.** F1 (the broken opt-out test) and F2 (the test filter) as blocking; F3 (the fresh-install check has no runner), F4 (the recorded commit) and F5 (two stale documents) as Medium.

**Strengths to incorporate from reviewer-2-card.** Its F4 (the dropped half of the isolation rule, source line 83) as Medium; its explicit verdict line; its F5 as a Note on the review's own table. Its F1, F2 and F3 are the same defects as base F3, F2 and F1.
