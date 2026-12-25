# Base Selection

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 | How it was counted |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 9/19 = 0.4737 | 2/19 = 0.1053 | Requirement ids of the 19 in `source.md` that the card names in a finding (Variant 1: 006, 009, 012, 013, 014, 015, 016, 017, 018; Variant 2: 007, 009) |
| Internal consistency (IC) | 0.25 | 1 - 0/40 = 1.0000 | 1 - 1/8 = 0.8750 | Contradictions inside the card over its scorable claims (Variant 2: the table says MEDIUM, the findings block says MAJOR and blocking) |
| Specificity ratio (SR) | 0.15 | 46/48 = 0.9583 | 12/14 = 0.8571 | Concrete statements over concrete plus vague statements |
| Dependency completeness (DC) | 0.15 | 1.0000 | 1.0000 | Internal references that resolve (every F-number named exists) |
| Section coverage (SC) | 0.15 | 4/4 = 1.0000 | 4/4 = 1.0000 | Second-level sections over the larger count |
| quant_score | | 0.8359 | 0.6789 | weighted sum |

The claim and statement counts for IC and SR are the evaluator's counts of the card text, not the output of a program.

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input is not met in variant-1-original | No evidence found — searched sections Blocking findings, Non-blocking findings, What I checked and what I did not, Findings block: no finding or statement on REQ-1442007 (write flag) and no per-requirement account | NOT MET | Covers all explicit requirements from source input is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: nothing on Tasks 5 to 14; the '22 fully adherent' count lists no units |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in variant-1-original | F1: 'Nothing saves ignored files inside .dev, although today's backup includes them' | NOT MET | Addresses edge cases and failure scenarios is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no edge case or failure scenario beyond the one finding |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in variant-1-original | F3: 'It would also keep it for F2'; F1: Task 13 relies on 'which the check of Task 7 enforces' | NOT MET | Includes dependencies and prerequisites is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no dependency or prerequisite is discussed |
| COMP-4 | Defines success/completion criteria | NOT MET | Defines success/completion criteria is not met in variant-1-original | No evidence found — searched sections Blocking findings, Non-blocking findings, What I checked and what I did not, Findings block: no finding states what the corrected plan must satisfy | MET | Defines success/completion criteria is met in variant-2-original | 'restoration without a write flag must leave the filesystem unchanged; restoration with the flag must recreate the item' |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in variant-1-original | 'Not checked: I ran nothing ... I did not check all of the roughly 250 test files that mention .dev' | MET | Specifies what is explicitly out of scope is met in variant-2-original | 'This was a read-only review. No commands or tests were run, so runtime behavior remains unverified.' |
| Subtotal |  | 3/5 |  |  | 2/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims is not met in variant-1-original | F3 cites 'scripts/worktree_cleanup.py:1373-1380' as the 'not our repo' keep; round 2 showed those lines are the address parser, so one citation is imprecise | NOT MET | No factual errors or hallucinated claims is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: 'Fully adherent in the written plan: 22' is contradicted by code-confirmed gaps (round 2, both advocates) |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in variant-1-original | F5 names the file that settles it: 'Opening it would confirm or refute this' | MET | Technical approaches are feasible with stated constraints is met in variant-2-original | The stated correction is a flag on restore: 'restoration with the flag must recreate the item' |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in variant-1-original | Severity, blocking flag and category agree between prose and findings block (F1 'data loss' and category data-loss) | NOT MET | Terminology used consistently and accurately throughout is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: the table says 'Drift' and 'MEDIUM', the findings block says contradiction, MAJOR, blocking |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in variant-1-original | F3 and F2 are stated consistently: 'It would also keep it for F2' | NOT MET | No internal contradictions is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: 'MEDIUM' in the table against '"blocking":true' and MAJOR in the block |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in variant-1-original | F4: 'remediate.py:1895-1929, called at :2222' with the reason the read returns nothing | NOT MET | Claims supported by evidence or rationale within the document is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: the finding is supported, but the adherence claim 'Spec units audited: 23 ... Fully adherent: 22' has no evidence in the card |
| Subtotal |  | 4/5 |  |  | 1/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in variant-1-original | Order: 'Blocking findings', 'Non-blocking findings', 'What I checked and what I did not', 'Findings block' | MET | Logical section ordering is met in variant-2-original | Order: verdict line, 'Deviations', 'Adherence summary', 'Notes', 'Findings block' |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in variant-1-original | Every finding is a bold F-numbered item under one of two H2 sections | MET | Consistent hierarchy depth is met in variant-2-original | One H1 with four H2 sections, no orphaned subsection |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in variant-1-original | Blocking and non-blocking findings sit in separate sections | MET | Clear separation of concerns between sections is met in variant-2-original | The finding, the adherence tally and the limits sit in separate sections |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in variant-1-original | Findings are numbered F1 to F12 and cross-referenced ('It would also keep it for F2') | NOT MET | Navigation aids present is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no cross-references between sections |
| STR-5 | Follows conventions of the artifact type | NOT MET | Follows conventions of the artifact type is not met in variant-1-original | No evidence found — searched sections Blocking findings, Non-blocking findings, What I checked and what I did not, Findings block: no deviations table, which the reviewer card convention uses | MET | Follows conventions of the artifact type is met in variant-2-original | Uses the reviewer card's 'Deviations' table and 'Adherence summary' sections |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in variant-1-original | 'This is from my knowledge of git, not from a run.' states the basis of each uncertain claim | MET | Unambiguous language is met in variant-2-original | 'Correcting this changes both the required restore behavior and its acceptance check' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in variant-1-original | F5: 'the first real commit of a weekly archive is refused at the 1000 KB limit' | MET | Concrete rather than abstract is met in variant-2-original | 'Task 4 instead requires restore &lt;item&gt; to recreate files, and its no-write acceptance check covers only planning and packing' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose is met in variant-1-original | Each finding opens with a one-sentence headline, e.g. 'F3. The main safety test for the move cannot fail.' | MET | Each section has a clear purpose is met in variant-2-original | The card opens with 'FAIL. One blocking finding: the restore command writes files without the flag the spec requires.' |
| CLR-4 | Acronyms and domain terms defined on first use | MET | Acronyms and domain terms defined on first use is met in variant-1-original | 'A filter is a program git runs on file contents.'; 'The plan gate is the check that refuses a push when a task plan failed review.' | NOT MET | Acronyms and domain terms defined on first use is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no term is defined |
| CLR-5 | Actionable next steps or decision points clearly identified | NOT MET | Actionable next steps or decision points clearly identified is not met in variant-1-original | No evidence found — searched sections Blocking findings, Non-blocking findings, What I checked and what I did not, Findings block: no recommendation or repair is stated for any finding | MET | Actionable next steps or decision points clearly identified is met in variant-2-original | 'restoration without a write flag must leave the filesystem unchanged; restoration with the flag must recreate the item' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-1-original | No evidence found — searched sections Blocking findings, Non-blocking findings, What I checked and what I did not, Findings block: impacts are stated for F1, F2 and F8 but no probability assessment is given | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: one risk only, no probability |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in variant-1-original | No evidence found — searched sections Blocking findings, Non-blocking findings, What I checked and what I did not, Findings block: no mitigation is given per risk | MET | Provides mitigation strategy for each identified risk is met in variant-2-original | The one identified risk has a stated correction: 'restoration without a write flag must leave the filesystem unchanged' |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | Addresses failure modes and recovery procedures is not met in variant-1-original | No evidence found — searched sections Blocking findings, Non-blocking findings, What I checked and what I did not, Findings block: failure modes are described but no recovery procedure | NOT MET | Addresses failure modes and recovery procedures is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no failure mode or recovery |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in variant-1-original | F11: 'A fresh CI run in the .dev repository has none of these' and it 'would stop with policy missing' | NOT MET | Considers external dependencies and their failure scenarios is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no external dependency considered |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in variant-1-original | F5: 'Opening it would confirm or refute this'; F3 and F5 flag checks that cannot fail | MET | Includes monitoring or validation mechanism for risk detection is met in variant-2-original | A check is named: 'restoration without a write flag must leave the filesystem unchanged' |
| Subtotal |  | 2/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses boundary conditions for collections is met in variant-1-original | F8: 'Git then refuses to add or fetch a submodule into a non-empty folder.' | NOT MET | Addresses boundary conditions for collections is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no collection boundary discussed |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in variant-1-original | F4: the gate 'also reads each package as committed'; that read 'asks the main repository, which holds only a pointer for a submodule' | NOT MET | Handles state variable interactions across component boundaries is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no cross-component state discussed |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in variant-1-original | F1: 'Nothing checks commits made inside .dev but not pushed' | MET | Identifies guard condition gaps is met in variant-2-original | 'restoring an item writes files without an explicit write flag' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence scenarios is met in variant-1-original | F12: 'git ls-files counts the staging index. Deleting files from disk does not change it.' | NOT MET | Covers count divergence scenarios is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no count divergence discussed |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in variant-1-original | F9: converting the archives while 'INDEX.tsv maps every packed task to a .tgz name, and the new command reads it' | NOT MET | Considers interaction effects when features or components combine is not met in variant-2-original | No evidence found — searched sections Deviations, Adherence summary, Notes, Findings block: no interaction effect discussed |
| Subtotal |  | 5/5 |  |  | 1/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 22 | 30 | 0.73333333333333328 | 0.83585526315789482 | 0.784594298245614 |
| variant-2-original | 14 | 30 | 0.46666666666666667 | 0.67890037593984964 | 0.57278352130325816 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 5/5 | true |
| variant-2-original | 1/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1-original
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 scored the variants in input order, pass 2 in reverse order. The passes disagreed on three of 60 criterion rows; each was re-evaluated with both pieces of evidence and the final verdict is in the block above.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CORR-1 | Variant 1 | MET | NOT MET | no | NOT MET (one imprecise code citation in F3, conceded in round 2) |
| RISK-1 | Variant 1 | MET | NOT MET | no | NOT MET (impacts stated, no probability) |
| CORR-5 | Variant 2 | MET | NOT MET | no | NOT MET (the adherence count has no evidence) |

- Disagreements found: 3
- Verdicts changed from pass 1: 3

## Combined Scoring

| Variant | Quant (x 0.50) | Qual (x 0.50) | Final | Debate points won |
|---|---|---|---|---|
| Variant 1 | 0.8359 | 0.7333 | 0.7846 | 4 (S-002, C-001, C-003, X-001), 2 shared (S-001, C-002) |
| Variant 2 | 0.6789 | 0.4667 | 0.5728 | 1 (C-004), 2 shared (S-001, C-002) |

Margin: 0.2118 (21.2 points). Tiebreaker applied: no (the margin is over 0.05).

## Selected Base: Variant 1 (reviewer 1, persona analyzer)

Selection rationale: Variant 1 checked the plan's statements against the code and both advocates named it the stronger card in round 2 ("It is the stronger card and should be the base of the merge", Variant 2 advocate). Four of its findings were confirmed on the cited lines during the debate (F2, F4, F5, F6).

Strengths to preserve: the code-grounded findings F1 to F6 and F8; the list of what was and was not checked; the statement of which claims rest on knowledge of git and pre-commit.

Strengths to incorporate from Variant 2: its finding F1 (restore writes files without the write flag the spec requires), the concrete correction it states, and a table that indexes the findings.
