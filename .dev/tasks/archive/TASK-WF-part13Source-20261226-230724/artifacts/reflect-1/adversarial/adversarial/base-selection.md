# Base Selection: reviewer card comparison (review of the plan for issue 1766, part 13)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

The five metric values per card, with the counts behind them, are in scoring-record.json (built by build_scoring_record.py). In short: requirement coverage is the share of the 6 distinct plan defects the two cards raise between them (Task 1 keeps a test that must fail; the wrong read count in Task 2's check; the start state of the Task 3 keep tests; the guide sentence that is not always true; no saved search for the removed underscore names; no test reads the installer's message): reviewer-1-card 6 of 6, reviewer-2-card 2 of 6. Internal consistency: reviewer-1-card has no contradiction in about ten claims; reviewer-2-card has two in about nine (one finding says Medium in its claim and MAJOR in the block; one says literal compliance is impossible while its own repair shows it is not). Both cards have one H2 heading.

| | reviewer-1-card | reviewer-2-card |
|---|---|---|
| **Quantitative score** | **1.0000** | **0.7444** |

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card | No evidence found - the card lists no requirement-by-requirement coverage (searched the three opening lines), and it did not raise the evidence run that leaves out the version pin test (plan line 142, source line 24) or the consequence for later pin withdrawals (plan line 21); both came up only in the debate (round2-variant-2, N-1; round1-variant-1, E-1). | NOT MET | COMP-1 is not met in reviewer-2-card | 'Checked all five deliverables, five source acceptance checks, task ordering, catalog handling, and the coverage matrix', yet the wrong read count of plan line 76, the guide sentence of plan line 115, the missing name searches and the unchecked message were not seen; conceded in round1-variant-2 ('it missed a second blocker that variant 1 found'). |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | F4: 'Untrue if Ponytail and TypeSafe are both off or claude is absent: the catalog is not rewritten.' | NOT MET | COMP-2 is not met in reviewer-2-card | No evidence found - no edge case or failure of the planned behaviour is examined; F2 concerns the starting setup of two tests (searched all four claims). |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | F3: 'The quiet second run needs install records.' | MET | COMP-3 is met in reviewer-2-card | F1: 'Move the dependent test removal into Task 1 or combine the tasks'; F3 names 'the prerequisite that part 10 has merged'. |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in reviewer-1-card | 'Verdict: FAIL, because two acceptance checks cannot pass as written (F1, F2).' | MET | COMP-4 is met in reviewer-2-card | 'Verdict: FAIL. The first task cannot pass its required test run in the order the plan specifies.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | 'Not checked: nothing was run, and the Claude Code documentation claim behind Task 3 is unverified.' | MET | COMP-5 is met in reviewer-2-card | 'Nothing was changed or run ... Actual plugin loading was not checked.' |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 is met in reviewer-1-card | No statement of the card was shown false in the debate: both advocates confirmed F1 to F6 against the code (round1-variant-2, C-001 to C-006), and blind calibration gave 0.90 or more to F1 to F5. | MET | CORR-1 is met in reviewer-2-card | No stated fact is false. What was withdrawn is the weight of F3 and F4 (they are not defects of the plan), which is counted under COMP-1 and the quantitative coverage. |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | CORR-2 is not met in reviewer-1-card | The criterion asks that the approaches work as stated. One of the two repairs the card gives does not work as written, and its own advocate conceded it. | MET | CORR-2 is met in reviewer-2-card | F1 'Move the dependent test removal into Task 1' and F2 'Specify a fixture that forces a catalog rewrite' are the repairs both advocates kept. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in reviewer-1-card | Within the card each word is used one way: 'blocking':true goes with 'unpassable-check' for F1 and F2, and 'MINOR' with 'blocking':false for F3 to F6. That MINOR hides the difference between Medium and Note is a grading weakness (X-001), not a change of terms. | NOT MET | CORR-3 is not met in reviewer-2-card | F2 says 'Medium' in its claim and carries 'severity':'MAJOR' in the block; the test file and the installer are cited with the role 'spec'. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | The verdict line ('two acceptance checks cannot pass as written (F1, F2)') and the two 'blocking':true rows of the findings block agree. | MET | CORR-4 is met in reviewer-2-card | 'Verdict: FAIL', one claim that starts 'Blocking (Decision)' and one 'blocking':true row agree. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Each finding names its lines: 'test line 944 fails', 'Only installer line 274 reads it (276 reads current.get)', 'installer line 509'. | MET | CORR-5 is met in reviewer-2-card | Each finding carries citations with line ranges: plan 41-45 and 53-54, test file 941-956, installer 509-513, source 16, 23 and 31-33. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | Verdict line, relation to the first-pass card, what was not checked, then the findings block with the two blocking findings first. | MET | STR-1 is met in reviewer-2-card | Verdict, lens, grounding root, what was checked, what was not, then the findings block with the blocking finding first. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | One H2 heading ('Findings block') and six findings of the same shape under it. | MET | STR-2 is met in reviewer-2-card | One H2 heading ('Findings block') and four findings of the same shape under it. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-card | The verdict, the comparison with the first-pass card and the 'Not checked' line are kept apart from the findings. | MET | STR-3 is met in reviewer-2-card | 'Checked all five deliverables ...' and 'Nothing was changed or run ...' are kept apart from the findings. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in reviewer-1-card | 'its F1-F4 hold in the code (my F1, F5, F3, F6)' cross-references the first-pass card by finding id. | MET | STR-4 is met in reviewer-2-card | Each finding lists the requirement rows it belongs to: 'refs':['INF-005','INF-011']. |
| STR-5 | Follows conventions of the artifact type | NOT MET | STR-5 is not met in reviewer-1-card | No evidence found - the card has no line for lens or grounding root, no list of what was checked and no write-up per finding (searched the lines above 'Findings block'); round1-variant-2 names this as a weakness and round2-variant-1 accepts it. | MET | STR-5 is met in reviewer-2-card | Verdict line, lens line, grounding root, a statement of what was checked, fenced findings-v2 block and a self-report line; each claim starts with its grade word. |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card | Direct wording: 'so the saved search cannot show two.' | MET | CLR-1 is met in reviewer-2-card | Direct wording: 'The required whole-file pass cannot occur before Task 2.' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete references: test line 944, installer lines 274, 276 and 509, plan lines 37, 53, 76, 91-95 and 115, source line 22. | MET | CLR-2 is met in reviewer-2-card | Concrete references: plan lines 41-45, 53-54, 91-100 and 137-140, installer lines 509-513, test file lines 941-956. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Each finding states one defect in its first sentence, for example 'Task 1 keeps the both-copies test but needs all tests green.' | MET | CLR-3 is met in reviewer-2-card | Each claim opens with its grade and one defect, for example 'Medium: Task 3's keep tests do not specify an enabled shipped catalog plugin.' |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in reviewer-1-card | No evidence found - '_RENAMED_PLUGINS', 'legacy-tool', 'the both-copies test' and 'the keep tests' are used without saying what they are (searched the whole card). | NOT MET | CLR-4 is not met in reviewer-2-card | No evidence found - 'the shared SHA constant', 'the coverage matrix', 'the current writer' and the INF ids are used without saying what they are (searched the whole card). |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-card | 'Verdict: FAIL, because two acceptance checks cannot pass as written (F1, F2)' names what must be repaired; F1 ends 'Remove that test in Task 1.' | MET | CLR-5 is met in reviewer-2-card | Every finding ends with what to do: 'Clarify that the new Unreleased entry is an allowed search result; do not remove the required entry.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | RISK-1 is met in reviewer-1-card | F1: 'test line 944 fails'; F3: 'With only legacy-tool on, the keep tests pass before the edit'; F4: 'Untrue if Ponytail and TypeSafe are both off or claude is absent'. | NOT MET | RISK-1 is not met in reviewer-2-card | No evidence found - two risks to the plan are given with their effect (F1 and F2); F3 concerns the review's own record and F4 the source's wording (searched all four claims). |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in reviewer-1-card | No evidence found - F2, F3, F4 and F6 give no repair (searched the four claims); the blind calibration says 'only F1 and F5 name a clear fix'. | MET | RISK-2 is met in reviewer-2-card | F1: 'Move the dependent test removal into Task 1 or combine the tasks'; F2: 'Specify a fixture that forces a catalog rewrite'; F3 and F4 also end with a repair. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card | F4 names the failure case and what then happens: 'the catalog is not rewritten'. | NOT MET | RISK-3 is not met in reviewer-2-card | No evidence found - no failure of the planned installer behaviour and no recovery from one is examined (searched all four claims). |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-card | 'claude is absent' (F4) and 'the Claude Code documentation claim behind Task 3 is unverified': the outside program the plan depends on. | NOT MET | RISK-4 is not met in reviewer-2-card | No evidence found - Claude Code, the outside program the plan depends on, appears only in 'Actual plugin loading was not checked'. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | F6: 'The new tests check commands only, never the returned message'; F5: 'Its hyphen search misses UNDERSTAND_ANYTHING_SHA and the test names.' | MET | RISK-5 is met in reviewer-2-card | F2 is about the check itself: 'so the tests exercise preservation and produce the required failing run'. |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | INV-1 is not met in reviewer-1-card | No evidence found - no empty or odd input of the planned catalog handling is examined (a missing catalog file, an entry without a name; searched all six claims). | NOT MET | INV-1 is not met in reviewer-2-card | No evidence found - no empty or odd input of the planned catalog handling is examined (searched all four claims). |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card | F3: 'The quiet second run needs install records': what the first run must leave behind for the second. | NOT MET | INV-2 is not met in reviewer-2-card | No evidence found - nothing on what one run leaves behind for the next (the install records a quiet second run needs). |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card | F3: 'Task 3 tests omit that a shipped pinned plugin must be on (installer line 509)'. | MET | INV-3 is met in reviewer-2-card | F2: 'With only the stated legacy key, the current writer is skipped and both keep tests already pass.' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-card | F2: 'Only installer line 274 reads it (276 reads current.get), so the saved search cannot show two.' | NOT MET | INV-4 is not met in reviewer-2-card | Twelve spans is a coverage total of the review's own record. No count of the plan that could be off by one is examined, and the one that is off was missed. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | F1: the test kept for Task 2 combined with the defaults edit of Task 1: 'With the plugin out of the defaults the advice still prints'. | MET | INV-5 is met in reviewer-2-card | F1: the constant removed in Task 1 combined with the test kept for Task 2: 'Task 1 removes the shared SHA constant but explicitly retains a test that reads it.' |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 24 | 30 | 0.80000000000000004 | 1 | 0.90000000000000002 |
| reviewer-2-card | 20 | 30 | 0.66666666666666663 | 0.74444444444444446 | 0.70555555555555549 |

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

Disagreements between the two passes: 3. Each was re-evaluated with both passes' evidence; the re-evaluation is final (evidence in scoring-record.json).

| Criterion | Variant | Pass 1 | Pass 2 | Reconciled | Basis |
|-----------|---------|--------|--------|-----------|-------|
| CORR-2 | reviewer-1-card | NOT MET | MET | NOT MET | The criterion asks that the approaches work as stated. One of the two repairs the card gives does not work as written, and its own advocate conceded it. |
| CORR-1 | reviewer-2-card | NOT MET | MET | MET | No stated fact is false. What was withdrawn is the weight of F3 and F4 (they are not defects of the plan), which is counted under COMP-1 and the quantitative coverage. |
| INV-4 | reviewer-2-card | NOT MET | MET | NOT MET | Twelve spans is a coverage total of the review's own record. No count of the plan that could be off by one is examined, and the one that is off was missed. |

## Combined Scoring

| Variant | Qualitative | Quantitative | Combined |
|---|---|---|---|
| reviewer-1-card | 0.8000 | 1.0000 | 0.9000 |
| reviewer-2-card | 0.6667 | 0.7444 | 0.7056 |

Margin: 0.1944, which is outside 0.05, so no tiebreaker was applied. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It raised all six defects the debate kept from the two cards, four of them alone, among them one of the two blocking defects (the wrong read count in Task 2's acceptance check). Its own advocate conceded one repair that does not work as written (the search pattern of F5) and that its flat MINOR label hides the difference between Medium and Note.

**Strengths to preserve.** F1 (Task 1 keeps a test that must fail) and F2 (the read count) as Blocking (Decision); F3 (start state of the Task 3 tests), F4 (the guide sentence), F5 (the name searches) and F6 (the message) as Medium.

**Changes from the debate.** F5's repair becomes one saved search per removed name. F1's repair also moves the name search of plan line 65 into Task 1 and changes plan lines 45, 71 and 76. F3 gains the install record, the registered marketplace and one test case for an unreadable catalog file.

**Strengths to incorporate from reviewer-2-card.** The second half of F1's cause (the removed constant is read at test file line 956) and the three-step labelling (Blocking, Medium, Note). Its F3 concerns the review's own coverage record and gives no finding on the plan; its F4 is kept as a Note for the pull request text.

**Added by the debate, from neither card.** The consequence of Task 3 for later pin withdrawals (Medium), the version pin test left out of the evidence filter (Medium), and Notes on the limits of the kept entry, the fail-first wording, the counting recipe and the installer's description.
