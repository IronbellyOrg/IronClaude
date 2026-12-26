# Base Selection: reviewer card comparison (plan review for issue 1766, part 06)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

| Metric (weight) | reviewer-1-card | reviewer-2-card | How it was computed |
|---|---|---|---|
| Requirement coverage (0.30) | 0.8571 | 0.4286 | Share of the 7 distinct points the two cards raise between them (test filter, hidden doctor line, unreadable-file test, coordinator test reason, cross mark, stand-in name, coverage-record omission): 6 and 3 |
| Internal consistency (0.25) | 0.9286 | 1.0000 | One label conflict in about fourteen claims in reviewer-1-card (Blocking in the text, MEDIUM in the column); none in about eight claims in reviewer-2-card |
| Specificity ratio (0.15) | 1.0000 | 1.0000 | Concrete number references against vague words, counted by build_scoring_record.py |
| Dependency completeness (0.15) | 1.0000 | 1.0000 | No unresolved internal reference in either card |
| Section coverage (0.15) | 1.0000 | 0.7500 | H2 sections: 4 and 3 |
| **Quantitative score** | **0.9393** | **0.7911** | |

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card | 'Spec units audited: 12 (4 required changes, 1 special case, 2 acceptance checks, 5 listed tests)': no pass over the source's safety and process rules; conceded in round2-variant-1 (Response to criticisms, item 3). | NOT MET | COMP-1 is not met in reviewer-2-card | A pass over the rows that still misses a required behaviour of the source does not cover it; conceded in round1-variant-2 (Concessions 1) and round2-variant-2 (item 4). |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | Row 3: an unreadable file as the only problem; row 5: the failures that install_skill_command returns itself. | MET | COMP-2 is met in reviewer-2-card | F2: 'a folder containing an unreadable command and no missing skills would incorrectly pass the health check'. |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | Row 1: 'The list-target test still fails until Task 3 and the import-path test until Task 5.' | MET | COMP-3 is met in reviewer-2-card | F1: 'Task 3 explicitly depends on Task 2'; the tests 'remain failing until Tasks 3 and 5 respectively'. |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in reviewer-1-card | 'Verdict: FAIL, with 4 blocking and 2 minor findings' and 'Fix the four blocking findings in the plan, then review it again.' | MET | COMP-4 is met in reviewer-2-card | 'Verdict: FAIL' and 'Findings: 2 blocking, 1 Medium'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | 'Not run: no test, installer or command (read-only)' and 'I did not run or count its concern about how the by-hand command is put together'. | MET | COMP-5 is met in reviewer-2-card | 'No commands were run and no files were changed. Runtime results were assessed only from the supplied evidence.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in reviewer-1-card | Row 4 says the criterion 'cannot catch a problem with this change there'; the same test file loads the real command line in a new process (tests/cli/test_coordinator_standing_branch.py:621-665 through src/superclaude/cli/__init__.py). Conceded by the card's own advocate in both rounds. | MET | CORR-1 is met in reviewer-2-card | The facts of all three findings held in both rounds (round1-variant-1, Steelman: 'two blockers, both real'). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-card | Smallest fixes 1, 2, 3 and 6 were accepted as workable by both Round 2 advocates (round2-variant-2, table column 'First rebuttal's change'). | MET | CORR-2 is met in reviewer-2-card | Each 'Required correction' is workable; the one for F2 (keep the mixed case, add a file-only case) is the repair both Round 2 advocates agreed. |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | CORR-3 is not met in reviewer-1-card | Rows 3 and 4 say 'Blocking' in the text and MEDIUM in the Severity column; row 3 names the clause 'Missing' where the behaviour is in plan line 99 (conceded, round1-variant-1 Concessions 2 and 3). | NOT MET | CORR-3 is not met in reviewer-2-card | F2 is filed under category 'other' and F3, a finding on a review input, under 'Drift' (conceded, round1-variant-2 Concessions 4 and 5). |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | No two statements of the card exclude each other; the label mix is already counted under CORR-3. | MET | CORR-4 is met in reviewer-2-card | The verdict line (2 blocking, 1 Medium) matches the blocking flags of the findings block. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Every row has an Evidence cell, for example 'src/superclaude/cli/main.py:540-548; src/superclaude/cli/doctor.py:362-367'. | MET | CORR-5 is met in reviewer-2-card | Every finding cites full paths with line numbers, for example doctor.py:357-366 and source.md:42. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | Header, Deviations, smallest fixes, Adherence summary, Notes, Findings block. | MET | STR-1 is met in reviewer-2-card | Header with verdict, Findings, Coverage and verification notes, Findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | Four H2 sections, no orphaned subsection. | MET | STR-2 is met in reviewer-2-card | Three H2 sections with one H3 per finding, no orphaned subsection. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-card | Deviations hold the defects, 'Smallest fixes' the changes, Notes what was checked and what was not run. | NOT MET | STR-3 is not met in reviewer-2-card | A finding on a review input sits beside the plan's defects, so the debate had to set it apart (conceded, round2-variant-2 item 4). |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in reviewer-1-card | The fixes are numbered like the table rows (1 to 6) and the block ids F1 to F6 follow the same order. | MET | STR-4 is met in reviewer-2-card | The ids F1 to F3 link the prose findings to the findings block. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in reviewer-1-card | Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line. | MET | STR-5 is met in reviewer-2-card | Header block, findings, notes, fenced findings-v2 block and a self-report line. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card | Direct wording: 'a plain `superclaude doctor` will not name the unreadable file. Details print only with `--verbose`'. | MET | CLR-1 is met in reviewer-2-card | Direct wording: 'Task 2 cannot meet its acceptance check after completing only its assigned changes'. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete references: plan lines 69, 99, 140, 48, 126, 66, 41; main.py:540-548; '32 of 32 selected'. | MET | CLR-2 is met in reviewer-2-card | Concrete references: plan line 69, plan lines 43-44, checks.out:1-4, doctor.py:357-366. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Each section has one job (see STR-3). | MET | CLR-3 is met in reviewer-2-card | Each finding has one subject, one consequence and one correction. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | CLR-4 is met in reviewer-1-card | Plain words; the one option it uses is explained in place ('`-k` also matches the file name'). | NOT MET | CLR-4 is not met in reviewer-2-card | 'Drift', 'INF-014' and 'INF-023' are used without a definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-card | 'Smallest fixes' gives one change per finding, the first as a ready filter expression. | MET | CLR-5 is met in reviewer-2-card | Every finding ends with a 'Required correction'. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in reviewer-1-card | No evidence found - a severity per row, no likelihood for any risk. | NOT MET | RISK-1 is not met in reviewer-2-card | No evidence found - no likelihood for any risk. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | RISK-2 is met in reviewer-1-card | 'Smallest fixes' 1 to 6: one mitigation for each of the six findings. | MET | RISK-2 is met in reviewer-2-card | A 'Required correction' for each of the three findings. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card | Row 3: code that adds the new line only in the missing-skill branch 'reports "passed" when the unreadable file is the only problem'. | MET | RISK-3 is met in reviewer-2-card | F2: 'An implementation could catch unreadable files, add the required message, and still calculate success solely from missing skills.' |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | RISK-4 is not met in reviewer-1-card | No evidence found - nothing on a program outside the repository; the real codegraph program that the unstubbed list test starts was not seen (searched Deviations and Notes). | NOT MET | RISK-4 is not met in reviewer-2-card | No evidence found - nothing on a program or service outside the repository (searched Findings and notes). |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | Fix 2: 'Add one assertion on `warnings`'; fix 3: 'assert `passed is False`'; fix 5: 'assert a single mark on a "Skill not found" run'. | MET | RISK-5 is met in reviewer-2-card | F2: 'Assert that the result is unsuccessful and names the unreadable file.' |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in reviewer-1-card | Row 3 and fix 3: the commands folder where bad.md is the only problem. | MET | INV-1 is met in reviewer-2-card | F2: a commands folder that holds an unreadable command and no command with a missing skill. |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card | Row 1: which tests are still red at the end of Task 2, Task 3 and Task 5. | MET | INV-2 is met in reviewer-2-card | F1: which tests are red when Task 2 ends, against Tasks 3 and 5. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card | Row 3: 'no check shows that an unreadable file alone makes the skills check fail'; row 5: no check on returned failures. | MET | INV-3 is met in reviewer-2-card | F2: the result computed 'solely from missing skills', with no guard on the unreadable-file case. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-card | 'The step-wrapper count is 9 today and 18 after Task 2' and '32 of 32 selected'. | MET | INV-4 is met in reviewer-2-card | 'both the whole-file collection and Task 2 selection collect 32 tests'; 'The 16 automatically unmatched rows'. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | Row 1: the tests Task 1 adds combined with the filter of Task 2 give a check that cannot pass. | MET | INV-5 is met in reviewer-2-card | F1: the tests of Task 1 combined with the filter of Task 2. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 25 | 30 | 0.83333333333333337 | 0.93928571428571428 | 0.88630952380952377 |
| reviewer-2-card | 24 | 30 | 0.80000000000000004 | 0.79107142857142865 | 0.79553571428571435 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 5/5 | true |
| reviewer-2-card | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Disagreements between the two passes: 3. Each was re-evaluated with both passes' evidence; the re-evaluation is final (evidence in scoring-record.json).

| Criterion | Variant | Pass 1 | Pass 2 | Reconciled | Basis |
|-----------|---------|--------|--------|-----------|-------|
| CORR-4 | reviewer-1-card | NOT MET | MET | MET | No two statements of the card exclude each other; the label mix is already counted under CORR-3. |
| COMP-1 | reviewer-2-card | MET | NOT MET | NOT MET | A pass over the rows that still misses a required behaviour of the source does not cover it; conceded in round1-variant-2 (Concessions 1) and round2-variant-2 (item 4). |
| STR-3 | reviewer-2-card | MET | NOT MET | NOT MET | A finding on a review input sits beside the plan's defects, so the debate had to set it apart (conceded, round2-variant-2 item 4). |

## Combined Scoring

| Variant | Qualitative | Quantitative | Combined |
|---|---|---|---|
| reviewer-1-card | 0.8333 | 0.9393 | 0.8863 |
| reviewer-2-card | 0.8000 | 0.7911 | 0.7955 |

Margin: 0.0908, which is outside 0.05, so no tiebreaker was applied. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found all three defects that stay blocking after the debate, one of them alone (a plain doctor run does not name the unreadable file), each with a fix both Round 2 advocates accept. Its one overstated finding (the coordinator branch tests) and its wrong clause for the unreadable-file test were conceded by its own advocate.

**Strengths to preserve.** F1 (the test filter) and F2 (the hidden doctor line) as blocking; F5 (the cross mark) and F6 (the stand-in name) as Medium.

**Strengths to incorporate from reviewer-2-card.** Its clause and failure story for the unreadable-file test (Decision, a build that fails only on missing skills passes both cases), merged into base F3; its F3 as a Note on the review's own coverage record. Its F1 is the same defect as base F1.
