# Base Selection: reviewer card comparison (review of the plan for issue 1766, part 05)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

The five metric values per card, with the counts behind them, are in scoring-record.json (built by build_scoring_record.py). In short: requirement coverage is the share of the 6 distinct plan defects the two cards raise between them (the search check that cannot pass, the proof that can pass on leftover files, the replaced-key message without a test or read order, the message that can be false, the proof that covers one location only, the folder-wide test run without an owner): reviewer-1-card 5 of 6, reviewer-2-card 2 of 6. Internal consistency: reviewer-1-card has no contradiction in about twelve claims; reviewer-2-card has two label conflicts in about nine (two findings headed Medium carry MAJOR in the findings block). Section coverage counts H2 headings, which lowers reviewer-1-card (one H2 heading; its findings are bold paragraphs).

| | reviewer-1-card | reviewer-2-card |
|---|---|---|
| **Quantitative score** | **0.8375** | **0.7444** |

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card | 'What I checked and found right' lists the gateway step, the command runner, the installed-server checks and the key-handling block, yet the folder-wide acceptance run without an owner (source line 128), the dry-run cases and the unverified stored shape of a gateway entry were not raised; conceded in round2-variant-1 (Response to criticisms, items 4 and 5). | NOT MET | COMP-1 is not met in reviewer-2-card | 'All 18 source-listed tests have corresponding task instructions', yet the proof that can pass on leftover files and both defects of the replaced-key message (source line 68) were not seen; conceded in round2-variant-2 (Response to criticisms, items 1 and 2). |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | F4: 'An old entry may never have held a key, because today a user can decline it (`src/superclaude/cli/install_mcp.py` lines 702-706).' | NOT MET | COMP-2 is not met in reviewer-2-card | No evidence found - no edge case or failure of the planned code or of the proof is examined (searched 'Evidence and consequences' and 'Checks completed and limits'). |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | F2: 'This result decides whether Task 5 gets built (lines 46 and 49).' | MET | COMP-3 is met in reviewer-2-card | F2: 'The plan sends that command to the coordinator, but no task requires examining its returned result or saving its passing evidence.' |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in reviewer-1-card | 'Reviewer 1 (analyzer) card: FAIL, with 3 blocking and 2 medium findings.' | MET | COMP-4 is met in reviewer-2-card | 'verdict: FAIL'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | 'I ran no tests or commands. I did not check Claude Code's real output or how it stores entries, or `tests/cli/test_install_hooks.py`.' | MET | COMP-5 is met in reviewer-2-card | 'No commands or tests were run, and no files were changed ... Runtime behaviour remains unverified.' |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in reviewer-1-card | F3: 'Read after the add, it finds the new reference and always suppresses the message' holds only for the default user scope; partly conceded in round2-variant-1 (Response to criticisms, item 2). | MET | CORR-1 is met in reviewer-2-card | No statement of the card was shown false in the debate: F1 and F2 were kept, and for F3 the card itself says 'The plan does deliver both obligations. This is a coverage-record defect, not missing implementation work'. What its advocate conceded are omissions and one loose fix. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-card | F1 'Fix: search only `src/`' and F2 'Fix: delete or rename both files before the second run' are the repairs both Round 2 advocates accepted. | MET | CORR-2 is met in reviewer-2-card | The fix can be carried out as written and the agreed command is one form of it; 'too loose' concerns how exact it is, not whether it works. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in reviewer-1-card | Within the card each word is used one way throughout. The grade of F3 that the debate lowered is a grading error, not a change of terms, and MINOR is the block's own two-step scale for a finding that does not block. | NOT MET | CORR-3 is not met in reviewer-2-card | F2 and F3 are headed 'Medium' and carry `"severity":"MAJOR"` in the findings block; F3 cites the review's own `inferred-requirements.md` with the role `plan`. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | The header ('FAIL, with 3 blocking and 2 medium findings'), the three 'Blocking' headings and the three `"blocking":true` rows of the findings block agree. | MET | CORR-4 is met in reviewer-2-card | 'verdict: FAIL', one heading that says 'Blocking (Decision)' and one `"blocking":true` row agree. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Each finding names its lines: 'Line 166 requires `grep -n "prompt_for_api_key" src/ tests/ -r` to print nothing', '`source.md` line 68', '`src/superclaude/cli/install_mcp.py` lines 702-706'. | MET | CORR-5 is met in reviewer-2-card | Each finding ends with an 'Evidence:' line with full paths and line numbers, for example plan ':137 and :166'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | Verdict line, findings F1 to F5 with the blocking ones first, 'What I checked and found right', limits, findings block. | MET | STR-1 is met in reviewer-2-card | Header lines, 'In plain words', 'Evidence and consequences', 'Checks completed and limits', 'Findings block'. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | The five findings are bold paragraphs with one level of bullets; the one H2 heading is 'Findings block'. | MET | STR-2 is met in reviewer-2-card | Four H2 sections; the three H3 write-ups all sit under 'Evidence and consequences'. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-card | Findings, 'What I checked and found right' and the closing limits paragraph are kept apart. | MET | STR-3 is met in reviewer-2-card | The findings sit in 'Evidence and consequences'; what was checked and what was not sits in 'Checks completed and limits'. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in reviewer-1-card | The ids F1 to F5 in the bold headings match the ids of the findings block. | MET | STR-4 is met in reviewer-2-card | The ids F1 to F3 in the H3 headings match the ids of the findings block. |
| STR-5 | Follows conventions of the artifact type | NOT MET | STR-5 is not met in reviewer-1-card | No evidence found - the card has no header lines for mode, tier, verdict and confidence and no 'In plain words' section; it opens with 'I tried to send this card to the team lead, but the launch-level guard hook blocked the message' (searched the whole card). | MET | STR-5 is met in reviewer-2-card | Header lines (mode, tier, reviewer, persona, verdict, confidence), 'In plain words' with its three labelled lines, fenced findings-v2 block and a self-report line. |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card | Direct wording: 'In the second run, a leftover file makes the second server look started even if it never started.' | MET | CLR-1 is met in reviewer-2-card | Direct wording: 'A direct absence assertion necessarily contains the searched name.' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete references: lines 166, 137, 42, 46, 49, 135-142 and 152 of the plan, `source.md` line 68, `src/superclaude/cli/recommend/plugin_eval.py` line 49. | MET | CLR-2 is met in reviewer-2-card | Full paths with line numbers for the plan (':137', ':166', ':28', ':182') and the source (':128', ':38', ':137'). |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Each finding's heading states the defect in one sentence, for example 'F2, Blocking (Decision): the proof can pass on leftover files.' | MET | CLR-3 is met in reviewer-2-card | One subject per H3 heading, for example 'The broader acceptance run has no task-owned result check (F2)'. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | CLR-4 is met in reviewer-1-card | Terms are explained in place: '`prompt_for_api_key` (the function that asks for a key)'. | MET | CLR-4 is met in reviewer-2-card | 'the attribute named `prompt_for_api_key`, the old key-prompting function'. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-card | F1 to F3 each end with a line that starts 'Fix:'; the table says 'Fix the three blocking findings in the plan before any code is written.' | MET | CLR-5 is met in reviewer-2-card | Each finding ends with what to do: 'Give an existing task responsibility for checking and recording it.' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | RISK-1 is met in reviewer-1-card | F2: 'a leftover file makes the second server look started even if it never started'; F4: 'Line 152 would still say a stored key was replaced'; F5: 'the server gets the literal text while the installer reports success'. | NOT MET | RISK-1 is not met in reviewer-2-card | No evidence found - two risks to the plan are given with their effect (F1 and F2); F3 concerns the review's own record (searched 'In plain words' and 'Evidence and consequences'). |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in reviewer-1-card | No evidence found - F4 and F5 give no fix (searched both paragraphs); conceded in round2-variant-1 (Response to criticisms, item 3). | MET | RISK-2 is met in reviewer-2-card | F1: 'Narrow the search ...'; F2: 'Give an existing task responsibility ...'; F3: 'Add the omitted obligations and map them to the existing tasks.' |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card | F5: 'If Claude Code does not fill in the variable there, the server gets the literal text while the installer reports success.' | NOT MET | RISK-3 is not met in reviewer-2-card | No evidence found - no failure of the planned code or of the proof and no recovery from one is examined (searched 'Evidence and consequences'). |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-card | F5 rests on how Claude Code, a program outside the repository, fills in a variable; the limits say 'I did not check Claude Code's real output or how it stores entries'. | NOT MET | RISK-4 is not met in reviewer-2-card | No evidence found - Claude Code, the outside program the plan depends on, appears only in 'Runtime behaviour remains unverified'. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | F3: 'Fix: say to read the old entry before removal, and test both success messages.' | MET | RISK-5 is met in reviewer-2-card | F2 is about the check itself: 'no task requires examining its returned result or saving its passing evidence'. |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in reviewer-1-card | F4: 'An old entry may never have held a key' (an entry with no value). | NOT MET | INV-1 is not met in reviewer-2-card | No evidence found - no boundary input of the planned code is examined (searched 'Evidence and consequences'). |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card | F2: files written in the first run are read as the result of the second run: 'nothing clears the files between runs'. | NOT MET | INV-2 is not met in reviewer-2-card | No evidence found - nothing on what one step leaves behind for the next (the proof files, the old entry before its removal). |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card | F3: 'Line 152 puts the lookup under "After a successful add" and never says to read the old entry before removing it.' | MET | INV-3 is met in reviewer-2-card | F1: 'The search therefore rejects a correct regression test, even after the implementation and its old callers have been removed': a check that is wider than what it guards. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-card | The card does work through a count that can diverge (one test or two cases against plan line 164), and its reading is the one the debate kept in the repair of that line. That it missed a second such case is counted under COMP-1. | NOT MET | INV-4 is not met in reviewer-2-card | The 18 and the six are coverage totals. No count that could be off by one or differ by how cases are split is examined. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | F5: 'The proof uses the user's own settings (lines 43-49), but Task 5 writes the reference for every `--scope`, including `local`.' | MET | INV-5 is met in reviewer-2-card | F1: the test required at plan ':137' combined with the search of ':166': 'A direct absence assertion necessarily contains the searched name.' |
| Subtotal |  | 5/5 |  |  | 2/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 26 | 30 | 0.8666666666666667 | 0.83750000000000002 | 0.8520833333333333 |
| reviewer-2-card | 21 | 30 | 0.69999999999999996 | 0.74444444444444446 | 0.72222222222222221 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 5/5 | true |
| reviewer-2-card | 2/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Disagreements between the two passes: 4. Each was re-evaluated with both passes' evidence; the re-evaluation is final (evidence in scoring-record.json).

| Criterion | Variant | Pass 1 | Pass 2 | Reconciled | Basis |
|-----------|---------|--------|--------|-----------|-------|
| CORR-3 | reviewer-1-card | NOT MET | MET | MET | Within the card each word is used one way throughout. The grade of F3 that the debate lowered is a grading error, not a change of terms, and MINOR is the block's own two-step scale for a finding that does not block. |
| INV-4 | reviewer-1-card | MET | NOT MET | MET | The card does work through a count that can diverge (one test or two cases against plan line 164), and its reading is the one the debate kept in the repair of that line. That it missed a second such case is counted under COMP-1. |
| CORR-2 | reviewer-2-card | NOT MET | MET | MET | The fix can be carried out as written and the agreed command is one form of it; 'too loose' concerns how exact it is, not whether it works. |
| INV-4 | reviewer-2-card | MET | NOT MET | NOT MET | The 18 and the six are coverage totals. No count that could be off by one or differ by how cases are split is examined. |

## Combined Scoring

| Variant | Qualitative | Quantitative | Combined |
|---|---|---|---|
| reviewer-1-card | 0.8667 | 0.8375 | 0.8521 |
| reviewer-2-card | 0.7000 | 0.7444 | 0.7222 |

Margin: 0.1299, which is outside 0.05, so no tiebreaker was applied. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found five of the six defects the debate kept from the two cards, four of them alone, among them one of the two blocking defects (the proof of Task 1 can pass on files left by its first run). Its repairs for the search check and the proof files are the ones both advocates agreed. Its own advocate conceded what it missed (the folder-wide test run without an owner, the dry-run cases, the unverified stored shape of a gateway entry), one overstated sentence and one grade.

**Strengths to preserve.** F1 (the search check that cannot pass) and F2 (the proof files) as Blocking (Decision); F4 (the message can be false) and F5 (the proof covers one location) as Medium.

**Changes from the debate.** F3 (the replaced-key message has no test and no read order) is lowered from Blocking to Medium and merged with F4, because one replacement of plan line 152 and one new test repair both. The sentence of F3 that a read after the add "always" suppresses the message is narrowed to the default user scope. F5's repair is a sentence in the pull request text, not a third stand-in server.

**Strengths to incorporate from reviewer-2-card.** Its F2 (the folder-wide acceptance run has no task that records its result) as Medium. Its F1 is the same finding as the base card's F1; its wording of the reason goes into the repair. Its F3 concerns the review's own coverage record, not the plan, and gives no finding.

**Added by the debate, from neither card.** The dry-run cases and the count of failing tests (first-pass card F1), the unverified stored shape of a gateway entry (first-pass card F3), the temporary home for `tests/cli/test_install_mcp_tavily.py`, and three wording Notes.
