# Base Selection: reviewer card comparison (plan review for sub-issue 1800)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

| Metric (weight) | reviewer-1-card | reviewer-2-card | How it was computed |
|---|---|---|---|
| Requirement coverage (0.30) | 0.6667 | 0.5000 | Share of the 6 distinct real findings of the two cards the card raises (search check, permission-test claim, list of unedited places, failed-save test, ordering rule, ban of source line 175): 4 and 3 |
| Internal consistency (0.25) | 1.0000 | 1.0000 | No two claims inside either card oppose each other |
| Specificity ratio (0.15) | 1.0000 | 1.0000 | Concrete number references against vague words, counted by build_scoring_record.py |
| Dependency completeness (0.15) | 1.0000 | 1.0000 | No unresolved internal reference in either card |
| Section coverage (0.15) | 0.6667 | 1.0000 | H2 sections: 2 and 3 |
| **Quantitative score** | **0.8500** | **0.8500** | |

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card | The card made no pass from the source to the plan: it misses the ordering rule (source lines 198-202) and the ban of source line 175 (conceded in round1-variant-1, Concessions, and round2-variant-1, Response to criticisms). | MET | COMP-1 is met in reviewer-2-card | 'Read the complete brief, the eight-task plan, its source specification and all 66 inferred coverage rows' and 'Checked requirements omitted from the coverage table'. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | F4 (a linked hook script whose file cannot be saved first) and F2 (the read-only folder path of test_case_6_permission_denied). | MET | COMP-2 is met in reviewer-2-card | F2: a failed backup of a live linked hook must prevent both the replacement and the permission change. |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | Checked list: 'The callers of the changed functions' and 'Other tests that replace the file copy or the atomic write'. | MET | COMP-3 is met in reviewer-2-card | F1: the order against the three deliverables that share files (source.md:198-204). |
| COMP-4 | Defines success/completion criteria | NOT MET | COMP-4 is not met in reviewer-1-card | No evidence found - searched the whole card; it has no verdict line or pass rule. | MET | COMP-4 is met in reviewer-2-card | '**Verdict: FAIL.** Two blocking findings and one non-blocking finding.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | 'Not checked: I ran nothing. I only lightly checked the changelog style and the retention test line range.' | MET | COMP-5 is met in reviewer-2-card | 'No files were changed and no tests or installer commands were run. Runtime behavior remains unverified.' |
| Subtotal |  | 3/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 is met in reviewer-1-card | F1 was confirmed by run output (the shell's grep is /usr/bin/grep and reports the stale compiled files); F2 and F3 were confirmed against install_hooks.py:195-198 and the two documentation lines by both advocates. | NOT MET | CORR-1 is not met in reviewer-2-card | 'Deviation class: Drift' is wrong on all three findings, and the card says it 'Matched ... all three acceptance checks to plan tasks' although check 3 fails on a correct change (both conceded in round1-variant-2, Concessions). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-card | F1's repair ('add -I or --exclude-dir=__pycache__') was run by the judge with -I: no line for a compiled file is printed. | MET | CORR-2 is met in reviewer-2-card | F2's proposed test (make the backup raise an operating-system error, then check bytes, permissions, link, failure and another script) was made exact in round2-variant-2, F-B, and probed in INV-006 and INV-007. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in reviewer-1-card | The category of one non-blocking finding is loose, but severity and blocking terms are used the same way in the text and in the block; no term changes meaning inside the card. | NOT MET | CORR-3 is not met in reviewer-2-card | F3 is headed 'Medium' and carries severity MAJOR in the block; 'Drift' is used for a gap in a plan that has not been built. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | No opposing claims between the Checked list and findings 1 to 4. | MET | CORR-4 is met in reviewer-2-card | That is a label mismatch already counted under CORR-3; no two claims of the card oppose each other. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Every finding has an 'Evidence' line with file paths and line numbers (for example tests/cli/test_install_hooks.py:144-148, src/superclaude/cli/install_hooks.py:195-198). | MET | CORR-5 is met in reviewer-2-card | Each finding has an 'Evidence' list of file paths with line ranges. |
| Subtotal |  | 5/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | Checked, Findings, On the earlier card, Not checked, then the findings block. | MET | STR-1 is met in reviewer-2-card | Verdict, What I checked, Findings, limits, then the findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | Two H2 sections (Reviewer 1 card, Findings block), no orphaned subsections. | MET | STR-2 is met in reviewer-2-card | Three H2 sections with H3 findings under one of them, no orphaned subsections. |
| STR-3 | Clear separation of concerns between sections | NOT MET | STR-3 is not met in reviewer-1-card | A note about a blocked message and a status table stand before the card. | NOT MET | STR-3 is not met in reviewer-2-card | The one plan point of F3 is hidden inside a finding about a review input, so the debate had to pull it out (round1-variant-1 and round1-variant-2, Concessions). |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | NOT MET | STR-4 is not met in reviewer-1-card | No evidence found - the numbered findings in the text are not linked to the ids F1 to F4 of the block, and there are no cross-references. | MET | STR-4 is met in reviewer-2-card | The finding headings F1, F2 and F3 carry the ids of the findings block. |
| STR-5 | Follows conventions of the artifact type | NOT MET | STR-5 is not met in reviewer-1-card | The card opens with a status table and has no verdict, which a review card does not hold (conceded, round1-variant-1 Concessions, last item). | MET | STR-5 is met in reviewer-2-card | Verdict line, findings, a fenced findings-v2 block and a self-report line. |
| Subtotal |  | 2/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card | Direct wording: 'It does not.', 'the check can fail on a correct change', 'never reaches the changed code'. | MET | CLR-1 is met in reviewer-2-card | Direct wording: 'acceptance can pass an implementation that catches a backup error and then overwrites the linked file anyway'. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete references: install_hooks.cpython-311.pyc, plan lines 88 and 169, source.md:148. | MET | CLR-2 is met in reviewer-2-card | Concrete references: source.md:198-204, plan lines 62-63 and 158-170. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Checked = what holds; Findings = the defects; Not checked = the limits. | MET | CLR-3 is met in reviewer-2-card | Each finding has one subject, a consequence and a change. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | CLR-4 is met in reviewer-1-card | Plain words throughout; no undefined code or shorthand in the text. | NOT MET | CLR-4 is not met in reviewer-2-card | 'Deviation class: Drift' and 'INF-027' are used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | NOT MET | CLR-5 is not met in reviewer-1-card | Three of the four findings state no fix; the debate had to write them (round2-variant-1, Agreed fixes 2, 5 and 6). | MET | CLR-5 is met in reviewer-2-card | Each finding ends with the change: 'Add the required ordering', 'Add a test that makes the linked-hook backup raise', 'Add explicit rows and mappings'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in reviewer-1-card | No evidence found - a severity is given per finding, but no likelihood for any risk. | NOT MET | RISK-1 is not met in reviewer-2-card | No evidence found - no likelihood for any risk. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in reviewer-1-card | Findings 2, 3 and 4 state no mitigation; searched all findings. | MET | RISK-2 is met in reviewer-2-card | Every finding states a mitigation (see CLR-5). |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card | F1: the failure mode (the check reports stale compiled files after a correct change) with its repair (-I). | MET | RISK-3 is met in reviewer-2-card | F2: the failure mode (the backup fails, the linked file is overwritten anyway) and the behaviour that must hold. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-card | F1: pytest's own compiled-file naming ('*-pytest-9.2.0.pyc') and what 'grep -r' does with binary files. | MET | RISK-4 is met in reviewer-2-card | F1: three other deliverables touch the same writers and tests. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | F1 names a check that gives a wrong answer and F4 a required behaviour with no check. | MET | RISK-5 is met in reviewer-2-card | F2: acceptance 'can pass' wrong code, so a check is missing. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | INV-1 is not met in reviewer-1-card | No evidence found - no empty or single-element case is discussed (searched the Checked list and the findings). | NOT MET | INV-1 is not met in reviewer-2-card | No evidence found - no empty or single-element case is discussed. |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card | F1: compiled files left by earlier runs decide the result of a later check. | NOT MET | INV-2 is not met in reviewer-2-card | No evidence found - no state shared between components is discussed; F1 is about scheduling. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card | F2: creating the hooks folder (install_hooks.py:195-198) fails before the changed code is reached. | MET | INV-3 is met in reviewer-2-card | F2: a failed backup must prevent the replacement and the permission change. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-card | F3: the plan names two unedited places; the card finds two more. | MET | INV-4 is met in reviewer-2-card | 'Matched all sixteen named tests and all three acceptance checks' and 'all 66 inferred coverage rows'. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | F1: pytest's compiled-file naming and the recursive search combine to make the check fail. | NOT MET | INV-5 is not met in reviewer-2-card | The card names no two changes or components whose combination misbehaves. |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 21 | 30 | 0.69999999999999996 | 0.84999999999999998 | 0.77499999999999991 |
| reviewer-2-card | 22 | 30 | 0.73333333333333328 | 0.85000000000000009 | 0.79166666666666674 |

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

Disagreements between the two passes: 5. Each was re-evaluated with both passes' evidence; the re-evaluation is final (evidence in scoring-record.json).

| Criterion | Variant | Pass 1 | Pass 2 | Reconciled | Basis |
|-----------|---------|--------|--------|-----------|-------|
| CORR-3 | reviewer-1-card | MET | NOT MET | MET | The category of one non-blocking finding is loose, but severity and blocking terms are used the same way in the text and in the block; no term changes meaning inside the card. |
| CLR-5 | reviewer-1-card | MET | NOT MET | NOT MET | Three of the four findings state no fix; the debate had to write them (round2-variant-1, Agreed fixes 2, 5 and 6). |
| CORR-4 | reviewer-2-card | MET | NOT MET | MET | That is a label mismatch already counted under CORR-3; no two claims of the card oppose each other. |
| STR-3 | reviewer-2-card | MET | NOT MET | NOT MET | The one plan point of F3 is hidden inside a finding about a review input, so the debate had to pull it out (round1-variant-1 and round1-variant-2, Concessions). |
| INV-5 | reviewer-2-card | MET | NOT MET | NOT MET | The card names no two changes or components whose combination misbehaves. |

## Combined Scoring

| Variant | Qualitative | Quantitative | Combined |
|---|---|---|---|
| reviewer-1-card | 0.7000 | 0.8500 | 0.7750 |
| reviewer-2-card | 0.7333 | 0.8500 | 0.7917 |

Margin: 0.0167, which is inside 0.05, so the tiebreaker was applied. Level 1 (debate points won): reviewer-1-card won X-001 and X-002, reviewer-2-card won S-001 and C-003, the other four points were qualified or tied: 2 against 2, no decision. Level 2 (correctness criteria met): reviewer-1-card 5, reviewer-2-card 3. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found the one defect that makes a named acceptance check give a wrong answer for correct work (the search for the old function name reports stale compiled files), and that finding was confirmed by running the command. Its claims held against the code in both rounds. Its lower structure score (no verdict line, a status table before the card) changes nothing about the plan.

**Strengths to preserve.** F1 (the search check) as blocking; F2 (the false claim about the permission test), F3 (the list of unedited places) and F4 (no test for a failed save of a linked hook script) as Medium.

**Strengths to incorporate from reviewer-2-card.** Its F2 test for the failed save, as made exact in Round 2 (the same gap as base F4, not blocking); its F1 (the ordering rule) as Medium; the one plan point inside its F3 (the ban of source line 175) as Medium, the rest of F3 as a Note on the review's own table; its explicit verdict line.
