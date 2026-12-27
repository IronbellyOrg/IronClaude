# Base Selection: reviewer card comparison (review of the amended plan for issue 1766, part 13)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

The five metric values per card, with the counts behind them, are in scoring-record.json (built by build_scoring_record.py). In short: requirement coverage is the share of the 3 distinct points the two cards raise between them (the guide clause that plan line 111 keeps; the catalog description line; the two rows missing from the review's own table): reviewer-1-card 2 of 3, reviewer-2-card 1 of 3. Internal consistency: reviewer-1-card has one conflict in about eight claims (MAJOR in the block, "Medium" in the opening line); reviewer-2-card has two in about six (the same label conflict, and "meaningful checks" against the guide gap its own advocate conceded). Both cards have one H2 heading.

| | reviewer-1-card | reviewer-2-card |
|---|---|---|
| **Quantitative score** | **0.8688** | **0.7167** |

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card | No evidence found - the card gives no requirement-by-requirement coverage (searched the six opening lines) and did not see the loose counting recipe of plan line 119, which came up only in the debate (round2-variant-2, New evidence). | NOT MET | COMP-1 is not met in reviewer-2-card | 'Checked all source deliverables, the amended requirements, proposed tests ... guide changes and closing checks', yet the guide clause plan line 111 keeps and the catalog description were not seen; conceded in round1-variant-2 ('I missed the guide gap'). |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | F1: 'An unpinned-only user never gets that line, so both mislead.' | NOT MET | COMP-2 is not met in reviewer-2-card | No evidence found - no edge case or failure of the planned behaviour is examined (searched the one claim and the opening lines). |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | 'Removing the rename entry breaks no reader other than line 490, which the plan replaces.' | MET | COMP-3 is met in reviewer-2-card | F1 names 'the prerequisite that part 10 be merged and the ban on running alongside another part'. |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in reviewer-1-card | 'no blocking defect; one Medium guide gap and one Note.' | MET | COMP-4 is met in reviewer-2-card | 'PASS. One non-blocking coverage finding.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | 'Not checked: no test or lint was run (read-only), and what `claude plugin uninstall` does was not verified.' | MET | COMP-5 is met in reviewer-2-card | 'No files changed and no tests or commands ran. Runtime results remain unverified because this is a review before implementation.' |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in reviewer-1-card | The criterion asks that no statement be shown false. One half of the first finding was withdrawn by the card's own advocate as overstated. | NOT MET | CORR-1 is not met in reviewer-2-card | 'The product requirements have tasks and meaningful checks' does not hold for the guide's removal paragraph: no check of plan lines 117 to 121 would fail on the kept clause; conceded in round1-variant-2 (Concessions). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-card | 'The `wanted` change does what Step C says, adds no install today beyond restoring the lost default, and can be tested': confirmed by both advocates under A-001. | MET | CORR-2 is met in reviewer-2-card | F1: 'Record both as coordinator checks, not product tasks' is the handling both advocates kept. |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | CORR-3 is not met in reviewer-1-card | The opening line says 'one Medium guide gap' and the block carries 'severity':'MAJOR' for the same finding; its category is 'other'. | NOT MET | CORR-3 is not met in reviewer-2-card | F1 says 'Medium' in its claim and carries 'severity':'MAJOR' in the block; a file of the review is cited with the role 'plan'. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | The opening line (no blocking defect, one Medium, one Note) and the two 'blocking':false rows agree. | MET | CORR-4 is met in reviewer-2-card | 'PASS', 'One non-blocking coverage finding' and the one 'blocking':false row agree. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Each finding names its lines: 'guide:486', 'guide:488-490', 'user_settings_defaults.json:58'. | MET | CORR-5 is met in reviewer-2-card | The finding carries citations with line ranges: source 42 to 48, the coverage table 2 to 15 and 209 to 223. |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | What was checked, what holds, what was not checked, then the findings block with the Medium finding first. | MET | STR-1 is met in reviewer-2-card | Verdict, what was reviewed, what was checked, the result, what was not done, then the findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | One H2 heading ('Findings block') and two findings of the same shape under it. | MET | STR-2 is met in reviewer-2-card | One H2 heading ('Findings block') and one finding under it. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-card | The statements of what holds and the 'Not checked' line are kept apart from the findings. | MET | STR-3 is met in reviewer-2-card | 'Checked all source deliverables ...' and 'No files changed and no tests or commands ran' are kept apart from the finding. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | NOT MET | STR-4 is not met in reviewer-1-card | No evidence found - 'refs' is empty in both findings and nothing points to a requirement row or to the first-pass card (searched the whole card). | NOT MET | STR-4 is not met in reviewer-2-card | No evidence found - 'refs' is empty and nothing points to a requirement row by id (searched the whole card). |
| STR-5 | Follows conventions of the artifact type | NOT MET | STR-5 is not met in reviewer-1-card | No evidence found - the card has no verdict word (PASS or FAIL) and no lens or grounding line (searched the lines above 'Findings block'); round1-variant-1 concedes 'Variant 1 never writes the word PASS'. | MET | STR-5 is met in reviewer-2-card | Verdict word, the path of the plan reviewed, a statement of what was checked, a fenced findings-v2 block and a self-report line. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card | Direct wording: 'Removing the rename entry breaks no reader other than line 490, which the plan replaces.' | MET | CLR-1 is met in reviewer-2-card | Direct wording: 'The coverage matrix leaves out two execution conditions.' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete references: guide lines 486 and 488 to 490, defaults line 58, installer line 490, plan lines 111 and 15 to 20. | MET | CLR-2 is met in reviewer-2-card | The one finding the card makes is concrete. That the list of what was checked names no line is counted under COMP-1. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Each finding states one defect: the guide sentences (F1), the catalog description (F2). | MET | CLR-3 is met in reviewer-2-card | The one finding states one point and opens with its grade: 'Medium: The coverage matrix omits ...'. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in reviewer-1-card | No evidence found - '`wanted`', 'the rename entry', 'the both-copies test' and 'Step B' are used without saying what they are (searched the whole card). | NOT MET | CLR-4 is not met in reviewer-2-card | No evidence found - 'the coverage matrix', 'part 10' and 'the amended requirements' are used without saying what they are (searched the whole card). |
| CLR-5 | Actionable next steps or decision points clearly identified | NOT MET | CLR-5 is not met in reviewer-1-card | No evidence found - F1 names no replacement wording and F2 says only 'the approver should know'; the blind calibration says 'neither states a concrete replacement or plan edit'. | MET | CLR-5 is met in reviewer-2-card | F1 ends with what to do: 'Record both as coordinator checks, not product tasks.' |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in reviewer-1-card | No evidence found - two risks to the plan are given with their effect (F1, F2); a third is only named as not verified (searched both claims and the opening lines). | NOT MET | RISK-1 is not met in reviewer-2-card | No evidence found - no risk to the plan is given; F1 concerns the review's own record (searched the whole card). |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in reviewer-1-card | No evidence found - neither finding gives a repair (searched both claims). | MET | RISK-2 is met in reviewer-2-card | F1 ends with its repair: 'Record both as coordinator checks, not product tasks.' |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card | 'the both-copies test fails after Step B because the removal advice still prints at an old commit': a failure and its cause. | NOT MET | RISK-3 is not met in reviewer-2-card | No evidence found - no failure of the planned installer behaviour and no recovery from one is examined (searched the whole card). |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-card | 'what `claude plugin uninstall` does was not verified': the outside program the guide text depends on. | NOT MET | RISK-4 is not met in reviewer-2-card | No evidence found - Claude Code, the outside program the plan depends on, is not mentioned (searched the whole card). |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | 'Read against the code, the test failures the plan predicts hold' and the change 'can be tested'. | NOT MET | RISK-5 is not met in reviewer-2-card | No evidence found - 'meaningful checks' is asserted without naming one check (searched the whole card). |
| Subtotal |  | 3/5 |  |  | 1/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | INV-1 is not met in reviewer-1-card | No evidence found - no empty or odd input is examined (an empty work list, a settings value that is not true or false; searched the whole card). | NOT MET | INV-1 is not met in reviewer-2-card | No evidence found - no empty or odd input is examined (searched the whole card). |
| INV-2 | Handles state variable interactions across component boundaries | NOT MET | INV-2 is not met in reviewer-1-card | No evidence found - nothing on what one run leaves behind for the next (searched the whole card). | NOT MET | INV-2 is not met in reviewer-2-card | No evidence found - nothing on what one run leaves behind for the next (searched the whole card). |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card | F1: 'An unpinned-only user never gets that line': the condition under which the installer prints the advice. | NOT MET | INV-3 is not met in reviewer-2-card | No evidence found - no condition of the installer is examined (searched the whole card). |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | INV-4 is not met in reviewer-1-card | No evidence found - no count of the plan is recounted (eight ids, 27 entries, six and three failing tests; searched the whole card). | NOT MET | INV-4 is not met in reviewer-2-card | No evidence found - 'Its coverage total therefore excludes two source conditions' is a total of the review's own record; no count of the plan is recounted, and the one loose recipe (plan line 119) was not seen. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | 'the both-copies test fails after Step B' (Task 1's steps with a kept test) and 'Removing the rename entry breaks no reader other than line 490' (Task 2 with the installer). | NOT MET | INV-5 is not met in reviewer-2-card | No evidence found - no combination of two tasks or of a task with existing code is examined (searched the whole card). |
| Subtotal |  | 2/5 |  |  | 0/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 18 | 30 | 0.59999999999999998 | 0.86875000000000002 | 0.734375 |
| reviewer-2-card | 15 | 30 | 0.5 | 0.71666666666666667 | 0.60833333333333339 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 2/5 | true |
| reviewer-2-card | 0/5 | false |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Disagreements between the two passes: 2. Each was re-evaluated with both passes' evidence; the re-evaluation is final (evidence in scoring-record.json).

| Criterion | Variant | Pass 1 | Pass 2 | Reconciled | Basis |
|-----------|---------|--------|--------|-----------|-------|
| CORR-1 | reviewer-1-card | NOT MET | MET | NOT MET | The criterion asks that no statement be shown false. One half of the first finding was withdrawn by the card's own advocate as overstated. |
| CLR-2 | reviewer-2-card | NOT MET | MET | MET | The one finding the card makes is concrete. That the list of what was checked names no line is counted under COMP-1. |

## Combined Scoring

| Variant | Qualitative | Quantitative | Combined |
|---|---|---|---|
| reviewer-1-card | 0.6000 | 0.8688 | 0.7344 |
| reviewer-2-card | 0.5000 | 0.7167 | 0.6083 |

Margin: 0.1260, which is outside 0.05, so no tiebreaker was applied. reviewer-2-card meets none of the five invariant and edge-case criteria, so it is not eligible as base under the floor rule. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It raised the one defect of the plan that the debate kept as Medium (plan line 111 orders a guide clause kept that assumes a pinned copy) and the catalog description line, which the debate kept as a Note for the approver. Its own advocate conceded that the second half of the first finding (the "Run it only after" sentence) is overstated, that the card carries no verdict word and that its label MAJOR does not match its own word Medium.

**Strengths to preserve.** F1, narrowed to the clause at guide line 486, as Medium; F2 as a Note.

**Changes from the debate.** F1 gains its repair: drop the clause and write the last sentence for the case in which both copies are switched on (the wording of round2-variant-1, corrected by round2-variant-2).

**Strengths to incorporate from reviewer-2-card.** The verdict word PASS. Its F1 concerns the review's own coverage table and gives no finding on the plan; it is kept as a Note on the review record.

**Added by the debate, from neither card.** The counting recipe at plan line 119, which read literally gives 31 and not the 27 of plan line 113 (Medium: an acceptance check a checker cannot follow as worded); Notes on the missing start value with both ids on (plan line 46), on the coordinator's answer that plan line 140 records and nothing waits for, and on the new place of this plugin at the end of the install list.
