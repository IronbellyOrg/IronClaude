# Base Selection Report

## Quantitative Scoring (50% weight)

Candidates, in input order: `reviewer-1-card` (Variant 1, `variant-1-original.md`) and `reviewer-2-card` (Variant 2, `variant-2-original.md`). The candidate list was saved before evaluation in `candidate-inputs.json`.

| Metric | Weight | reviewer-1-card | reviewer-2-card |
|---|---|---|---|
| requirement_coverage (RC) | 0.30 | 0.75 (15 of 20 source topics named) | 0.55 (11 of 20) |
| internal_consistency (IC) | 0.25 | 1.0 (28 scorable claims, 0 opposing claims) | 1.0 (8 scorable claims, 0 opposing claims) |
| specificity_ratio (SR) | 0.15 | 1.0 (105 concrete lines, 0 vague) | 1.0 (27 concrete lines, 0 vague) |
| dependency_completeness (DC) | 0.15 | 1.0 (F1 to F14 in the table all resolve to a Findings block and a findings-v2 line) | 1.0 (F1 and F2 resolve; INF-021 is an outside matrix id, excluded) |
| section_coverage (SC) | 0.15 | 0.6666666666666666 (4 H2 sections of a maximum of 6) | 1.0 (6 H2 sections) |
| **quant_score** | | **0.875** | **0.865** |

How each metric was computed (deterministic, read-only shell over the two variant files):
- RC: the source has no formal requirement ids, so section-level topic matching was used. 20 source topics, each a fixed case-insensitive pattern: person-overrides; theme-owner; split4; check-workmap; by-owner-table or epic-files4; 6 Dec order, Task 11 or re-run; assignee-exceptions; PROCESS.md, apply-log or dated entry; Clay 78 or counts; fresh review, Task 13 or independent review; E2-L13; pr-submit, Task 15 or pull request; merg; Iteration 5; live; check-handoff-regressions or repairs; result file or stub; em dash; supervis; snapshot. Variant 1 misses: 6 Dec order, assignee-exceptions, fresh review, live, supervision. Variant 2 misses: person-overrides, theme-owner, by-owner-table or epic-files4, 6 Dec order, assignee-exceptions, PROCESS.md or apply-log, E2-L13, result file, em dash.
- IC: scorable claims are the findings plus the bullet lines of "Checked and holds". No claim in either card asserts the opposite of another claim in the same card. Grade and Label are separate axes in the brief's card format, so a Medium grade with a LOW label (Variant 1 F6) or a Blocking grade with a MEDIUM label (Variant 2 F1) is not counted as an opposing claim; it is scored under CORR-3 instead.
- SR: non-heading, non-table-rule, non-JSON lines holding a number or a backticked path or name count as concrete; lines holding might, should consider, appropriate, as needed, properly, adequate, various, etc. or best practices count as vague.
- DC: internal references are the finding ids used in the Deviations table, the Findings section and the findings-v2 block.
- SC: count of H2 headings (Variant 1: Deviations, Findings, Checked and holds, Findings block; Variant 2 adds Adherence summary and Review limits).
- quant_score = RC x 0.30 + IC x 0.25 + SR x 0.15 + DC x 0.15 + SC x 0.15.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card: the card follows the brief format but never checks the source requirement to read the facts from live state. | No evidence found: searched sections Deviations, Findings, Checked and holds, Findings block. Source.md lines 11-13 say 'read them from the live state'; the debate and orchestrator evidence check settled the live-read omission as real and plan line 203 as inaccurate, and this card says nothing about it. | NOT MET | COMP-1 is not met in reviewer-2-card: it states it did not cover all source and matrix requirements and missed a blocking acceptance defect. | 'The complete matrix was unavailable under the read restrictions, so this card does not certify all 119 matrix rows or the claimed equality of the published and planning copies.' It also endorses plan lines 165-185 and 203-209 in 'Checked and holds' without finding that the line 206 acceptance cannot pass. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card: it raises edge cases and failure scenarios of the plan. | F5: 'A merged progress file would be deleted by the copy.' F8: 'There is no rule for William sentences about stories that have no owner in SPLIT-ALL (#857, #878)' and 'no "new owner" to write'. F14: the fixed date is wrong 'if the run is on another day'. | MET | COMP-2 is met in reviewer-2-card: it addresses a failure scenario of the live read and edge handling of closed and unreadable issues. | F1 Fix: 'require either agreement or an explicit stop on disagreement before changing membership'; holds: 'changes the checks to accept closed issues and report unreadable ones without failing'. |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card: it identifies a missing dependency between plan tasks. | F3: 'Task 7 (depends only on Task 5)' uses a sentence Task 9 defines. Fix: 'add "Depends on: Task 9"'. | MET | COMP-3 is met in reviewer-2-card: it names a missing prerequisite. | F1 Fix: 'Add a read-only prerequisite that verifies the assignees for every reassignment row, including issues 376 and 1261, and verifies the five stories' live board iteration values.' |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in reviewer-1-card: it states a pass or fail verdict rule and a concrete completion check for the plan. | 'verdict: FAIL' with the line 'Short version: the plan repairs the Revision 1 findings, but one acceptance check cannot pass'. F1 Fix: 'Keep the real check: no story lost or changed its owner except the 24, plus the 2 Coder moves and the 5 moved to Iteration 5.' | MET | COMP-4 is met in reviewer-2-card: it states a verdict and a completion condition for the missing check. | 'verdict: FAIL' and F1 Fix: 'Save those results and require either agreement or an explicit stop on disagreement before changing membership.' |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | COMP-5 is not met in reviewer-1-card: it never states what is out of scope for the review or the fixes. | No evidence found: searched sections Deviations, Findings, Checked and holds, Findings block. F12 says 'Leave the file alone or state the scope' but that is a fix option, not a stated exclusion. | MET | COMP-5 is met in reviewer-2-card: it states what is out of scope. | F1 Fix: 'Keep issue 1261 outside the plan and make no GitHub or ClickUp writes.' F2 Fix: 'Do not count it as a new feature or add unrelated work.' 'Review scope: Pre-execution plan review. Nothing was run or changed.' |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in reviewer-1-card: it contains citations the debate showed to be wrong and an overstated claim. | F4 cites 'by-owner-table.py:503-504' and the legend at ':485'; the file has 53 lines and the overwrite is at lines 46-47, the legend at line 28 (orchestrator evidence check E3). F1 cites 'work-map.sh:47' for the ii=0 rule; it is at line 60 (E1). F1 says 'Ryan gains eight stories and shifts the same way'; Ryan's feature numbers do not change. | NOT MET | CORR-1 is not met in reviewer-2-card: its blocking finding rests on a misreading and part of it changes nothing. | F1: 'The plan ... expressly says that no script reads the board's Iteration field, but then removes the five stories based on that field.' The debate withdrew this: the five leave through plan/moved-later.tsv. Rows 376 and 1261 'change no output' (dropped in Round 2). Its holds list endorses plan lines 165-185 and 203-209, which contain the step that cannot pass (withdrawn in Round 2). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-card: its proposed fixes are feasible with the stated constraints. | F1 Fix: 'Add a seventh class to Task 12 ... Add added feature files and renumbered pages to Task 15's allowed list.' F5 Fix: 'Exclude progress/ from the delete.' Both are plain edits to plan text, read-only on the real files. | MET | CORR-2 is met in reviewer-2-card: the proposed fix is feasible. | F1 Fix asks for a read-only check of assignees and board iteration values with 'no GitHub or ClickUp writes'; the fault-finder confirmed a read-only 'gh project item-list' returns the Iteration values. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in reviewer-1-card: grades, classes and plan terms are used consistently. | Grades 'Blocking (Decision)', 'Medium', 'Note' follow the brief; the plan is referred to by 'Task N' and 'check N' throughout, and file:line cites keep one form. | NOT MET | Terminology used consistently and accurately is not met in reviewer-2-card (re-evaluated with both passes' evidence). | Pass 1 saw 'Blocking (Missing)' matching the block's 'missing-requirement' category; pass 2 saw the Deviations row give Grade 'Blocking (Missing)' with Class 'Drift' and Label MEDIUM. Re-reading the card: the brief defines 'missing' as a class, yet the card puts it in the grade and gives the class as Drift, while the findings block says category missing-requirement; the Adherence summary then counts with a second set of class names (Authorized expansion, Necessary deviation, Drift, Regression). The class term is used two ways for the same finding. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in reviewer-1-card (re-evaluated with both passes' evidence). | Pass 1 counted F6's Grade Medium, Label LOW and findings-block MAJOR as a contradiction; pass 2 found the grade and block mappings consistent. Re-reading the card: the Label column (HIGH, MEDIUM, LOW) is a separate axis in the brief's card format, MAJOR with blocking false maps to Medium (refs/reviewer-spec.md mapping), and the header's 'Five Medium defects' matches the five Medium rows F2 to F6. No claim in the card asserts the opposite of another claim (quantitative IC 1.0). The F6 label oddity is a labeling slip, not an opposing claim. | NOT MET | CORR-4 is not met in reviewer-2-card: the card contradicts itself on its model and on the plan lines it faults. | Line 3 'model: claude-haiku-5-5' versus the last line 'reviewer_model_self_report: OpenAI ChatGPT'. Also F1 says the plan lines 68-73 remove stories on an unread field while 'Checked and holds' praises the 'Iteration membership mechanism ... plan at lines 68-73'. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card: each finding carries evidence and a consequence. | F1 Evidence lists 'work-map.sh:56-70', 'epic-files4.py:82-86', the SPLIT-ALL.tsv lines, and a Consequence section tying them to plan lines 165, 171 and 206. | MET | CORR-5 is met in reviewer-2-card: its claims carry cited evidence. | F1 Evidence cites 'source.md:11-13', 'plan 57-62', 'reassign-rows.tsv:17-18' and 'check-workmap.py:215-232 reads assignees from the local raw snapshot, not directly from GitHub'. |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card: sections follow the order the brief requires. | Order is verdict line, '## Deviations', '## Findings', '## Checked and holds', '## Findings block', then the self-report line, matching brief lines 15-20. | MET | STR-1 is met in reviewer-2-card: required sections appear in the brief's order. | verdict line, '## Deviations', '## Findings', '## Checked and holds', then extra '## Adherence summary' and '## Review limits', then '## Findings block' and the self-report line. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card: hierarchy depth is consistent. | All sections are '##' headings; each finding is a bold 'F&lt;n&gt;.' block with Claim, Evidence, Consequence, Fix bullets. | MET | STR-2 is met in reviewer-2-card: hierarchy is consistent. | '##' sections with '### F1: ...' and '### F2: ...' sub-headings, each with Claim, Evidence, Consequence, Fix. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-card: findings, verified-correct items and machine block are kept apart. | '## Findings' holds defects; '## Checked and holds' holds verified items; '## Findings block' holds the findings-v2 JSON. | MET | STR-3 is met in reviewer-2-card: findings, holds, summary, limits and machine block are separate sections. | Separate headings '## Findings', '## Checked and holds', '## Adherence summary', '## Review limits', '## Findings block'. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in reviewer-1-card: the Deviations table is a navigation aid. | The table lists ID, Grade, Label, Class, 'Plan location' and a one-line claim for F1 to F14, cross-referenced to the F-numbered finding blocks. | MET | STR-4 is met in reviewer-2-card: the Deviations table cross-references plan locations. | Table rows 'F1 \| Blocking (Missing) \| MEDIUM \| Drift \| Plan lines 57-62 and 68-73 \| ...' and 'F2 \| Note \| LOW \| Drift \| Coverage for plan line 180 and source line 9 \| ...'. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in reviewer-1-card: it follows the card format of the brief. | Has 'verdict: FAIL', the Deviations table with the brief's columns, Findings, Checked and holds, a findings-v2 block and 'reviewer_model_self_report: claude-gw-tier1b[1m]'. | MET | STR-5 is met in reviewer-2-card: it follows the brief's card format. | Has 'verdict: FAIL', the table with 'Grade (Blocking/Medium/Note)' and 'Plan location' columns, Findings, Checked and holds, a findings-v2 block and a self-report line. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card: fixes are stated as direct instructions. | F2 Fix: 'Add a rule: where both stories now have one owner, rewrite to "Same owner (X)".' F4 Fix: 'Say the 15 Dec label wins, so the 15 Dec test runs last.' | MET | CLR-1 is met in reviewer-2-card: fixes are direct instructions without hedging. | F2 Fix: 'Add an inferred coverage row for supervised execution and connect it to the execution context and the coordinator escalation.' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card: findings and fixes name concrete files, lines and strings. | F2 lists 'XLINK-21.md:276', 'XLINK-21.md:644', 'XLINK-22.md:124' and gives an acceptance grep; F9 says 'Check the author values, not the line numbers.' | MET | CLR-2 is met in reviewer-2-card: the fix and evidence name concrete issues, files and lines. | F1 names 'issues 376 and 1261', 'reassign-rows.tsv:17-18' and 'plan lines 57-62 and 68-73'; the fix asks to 'verify ... the five stories' live board iteration values'. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card: the card opens with a one-sentence summary and each finding states one claim. | 'Short version: the plan repairs the Revision 1 findings, but one acceptance check cannot pass on a correct rebuild (F1). Five Medium defects and several Notes remain.' | MET | CLR-3 is met in reviewer-2-card: sections have a stated purpose. | 'Reviewer persona: qa, focused on requirement coverage'; 'Review scope: Pre-execution plan review. Nothing was run or changed.'; 'Review limits' section. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in reviewer-1-card: domain terms and labels are used without definition. | F7: 'say whether the jq comment may name swill-ib' (swill-ib never explained); F5 '(consumer-unknown)'; 'check 15', 'SPLIT-ALL', 'Coder moves' appear with no gloss. | NOT MET | Acronyms and domain terms defined on first use is not met in reviewer-2-card (re-evaluated with both passes' evidence). | Pass 1 found INF-021 and 'the supplied matrix' undefined; pass 2 credited the glosses of issues 376 and 1261 but noted the INF-021 residue. Re-reading the card: F1 ends '(INF-021)' and F2 relies on 'the supplied coverage slice' and '67 brief-requirement rows' without saying what INF-021 or the matrix is. One undefined id is enough to miss 'defined on first use'. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-card: every finding states its next step. | F1 to F6 each end with a 'Fix:' bullet list; F7 to F14 give an instruction such as 'Use "the date and Central time of the run".' | MET | CLR-5 is met in reviewer-2-card: both findings end with an action. | '**Fix:** Add a read-only prerequisite ...' under F1 and '**Fix:** Add an inferred coverage row ...' under F2. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | RISK-1 is met in reviewer-1-card: it raises more than three risks with a probability signal and impact. | 14 findings with grade and label; F4: 'a wrong "moved to Clay 6 Dec" label is likely'; each has a 'Consequence' such as F5 'A merged progress file would be deleted by the copy.' | NOT MET | RISK-1 is not met in reviewer-2-card: it raises fewer than three risks. | No evidence found: searched sections Deviations, Findings, Checked and holds, Adherence summary. The card states 'Total findings: 2, comprising one blocking omission and one coverage note.' |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in reviewer-1-card (re-evaluated with both passes' evidence). | Pass 1 listed fixes for F1 to F6; pass 2 found that F11 ends with no fix. Re-reading the card: F11 ('Revision 1 F2 (source.md:38) says distinct owners. Task 8 uses distinct story["epic"]. They are equal here') gives no action, and the criterion asks for a mitigation for each identified item. Every other finding has a fix, but 'each' is not met. | MET | RISK-2 is met in reviewer-2-card: each raised risk has a mitigation. | F1 '**Fix:** Add a read-only prerequisite ...' and F2 '**Fix:** Add an inferred coverage row ...'. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card: it names failure modes and a recovery action. | F5 Fix: 'Or stop and report when the target holds a file the generator never writes'; F3 Consequence: the mismatch 'forces a rework of Task 7'. | MET | RISK-3 is met in reviewer-2-card: it gives a stop behavior for a failure mode. | F1 Fix: 'require either agreement or an explicit stop on disagreement before changing membership.' |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-card: it considers external inputs and their failure. | F5: 'I could not read origin/integration, which Task 15 rebases onto first'; F10: 'apply-xlink.sh:46-50 can rewrite cards/ through card-set.sh for a new hard dependency'. | MET | RISK-4 is met in reviewer-2-card: it considers the external live GitHub state and its failure. | F1: 'check-workmap.py:215-232 reads assignees from the local raw snapshot, not directly from GitHub. That check therefore does not supply the missing live owner verification.' |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card: it proposes validation checks that would detect the risks. | F2 Fix: 'Add an acceptance grep that no "different owners" or "owners differ" sentence names two stories with the same owner'; F4 Fix: 'Add one check on #313 and #825.' | MET | RISK-5 is met in reviewer-2-card: it proposes a validation mechanism for detecting a wrong live state. | F1 Fix: 'Save those results and require either agreement or an explicit stop on disagreement before changing membership.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in reviewer-1-card: it covers an empty-lookup collection case. | F8: 'XLINK-05.md:44 and XLINK-05.md:303 name William for stories (#878, #857) that have no row in SPLIT-ALL.tsv. There is no "new owner" to write.' | NOT MET | INV-1 is not met in reviewer-2-card: it does not address empty, single or maximum collection cases. | No evidence found: searched sections Deviations, Findings, Checked and holds, Adherence summary, Review limits. |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card: it traces state across component boundaries. | F4: 'by-owner-table.py ... overwrites origin whenever the 6 Dec snapshot owner differs', so the 15 Dec owner change is relabelled; F1 traces 'work-map.sh' numbering into 'epic-files4.py' story and feature files. | MET | INV-2 is met in reviewer-2-card: it traces state between a local file and live state across components. | F1: 'check-workmap.py:215-232 reads assignees from the local raw snapshot, not directly from GitHub.' |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card: it finds guard condition gaps. | F5: 'The delete-copy has no guard'; F2: 'Check 15 flags only "different owners (X, Y)" when the two names differ ... "Clay, Clay" against two Clay stories passes.' | MET | INV-3 is met in reviewer-2-card: it identifies a missing validation guard. | F1 Consequence: 'The plan can pass its stated acceptance checks without ever confirming the live board values used to remove five stories from the handoff.' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-card: it catches count and range divergences. | F10: 'check-workmap.py:294 runs apply-xlink.sh once (the docstring at line 6 says twice)'; F11: Task 8 counts 'distinct epics' where Revision 1 says 'distinct owners'; holds: 'The plan uses 18 and 13 (not 17)'. | MET | INV-4 is met in reviewer-2-card: it checks counts of stories and rows. | Holds: 'The plan correctly distinguishes 24 William plan stories from 23 reassignment rows ... It uses 18 Clay stories before the five moves and 13 afterward.' |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card: it examines interactions between combined changes. | F1: renumbering plus added feature files break Task 12 and Task 15 together; F4: 'Task 9 says to apply the 15 Dec comparison and then "keep the existing 6 Dec comparison"', which contradict each other. | MET | Considers interaction effects when features or components combine is met in reviewer-2-card (re-evaluated with both passes' evidence). | Pass 1 cited the Checked and holds bullet on the Iteration membership mechanism; pass 2 found no interaction finding and noted the card missed the renumbering interaction. Re-reading the card: the bullet 'The plan keeps the five stories as Later stories rather than excluding them from the whole plan. It also deletes their obsolete start-wait rows' (citing split4.sh:26-30 and mapinputs.sh:23-26) checks how the Later move combines with start-waits.tsv and the membership scripts, and F1's consequence names how the acceptance checks can pass without the live values. The criterion asks whether interactions are considered, not whether all are found. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 25 | 30 | 0.83333333333333337 | 0.875 | 0.85416666666666674 |
| reviewer-2-card | 23 | 30 | 0.76666666666666672 | 0.86499999999999999 | 0.81583333333333341 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 5/5 | true |
| reviewer-2-card | 4/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Two independent evaluator agents scored all 30 criteria for both variants with the Claim-Evidence-Verdict rule: pass 1 in input order (`rubric-pass-1.json`: reviewer-1-card, then reviewer-2-card) and pass 2 in reverse order (`rubric-pass-2.json`: reviewer-2-card, then reviewer-1-card). The passes agreed on 55 of 60 criterion-variant pairs. The orchestrator re-evaluated each of the 5 disagreements with both passes' evidence side by side (`reconciliation-input.json`); that verdict is final and is the one in the validated block above.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| CORR-4 | reviewer-1-card | NOT MET | MET | DISAGREE | MET (the F6 Label column is a separate axis; no opposing claims) |
| RISK-2 | reviewer-1-card | MET | NOT MET | DISAGREE | NOT MET (F11 has no fix) |
| CLR-4 | reviewer-2-card | NOT MET | MET | DISAGREE | NOT MET (INF-021 is never defined) |
| CORR-3 | reviewer-2-card | MET | NOT MET | DISAGREE | NOT MET ("missing" used as a grade reason while the class says Drift) |
| INV-5 | reviewer-2-card | MET | NOT MET | DISAGREE | MET (the card checks how the Later move combines with start-waits and the membership scripts) |

Disagreements re-evaluated: 5
Final verdicts that differ from pass 1: 3 (reviewer-1-card CORR-4 and RISK-2; reviewer-2-card CORR-3). Final verdicts that differ from pass 2: 2 (reviewer-2-card CLR-4 and INV-5).

## Margin and tiebreaker

- Combined scores (from the validated block): reviewer-1-card 0.8541666666666667, reviewer-2-card 0.8158333333333334.
- Margin: 0.038333 (3.8 points), below the 0.05 threshold, so the tiebreaker applies.
- Level 1, debate performance: reviewer-1-card won 9 diff points (C-001, C-002, C-004, C-005, C-007, C-008, X-001, X-003, X-004), reviewer-2-card won 5 (S-001, S-002, C-003, C-006, X-002), with 1 tie and 3 agreed shared assumptions (`debate-transcript.md`, Scoring Matrix). 9 against 5 is not within 5%, so Level 1 decides.
- Tiebreaker applied: Yes (Level 1). Both candidates are eligible under the invariant floor (subtotals 5 of 5 and 4 of 5; floor not suspended).
- Scoring record validation: `uv run --no-project --no-sync python -I ~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py scoring-record.json --candidates candidate-inputs.json --report base-selection.md`, exit status and output recorded in `validated-scoring.json`.

## Selection rationale

reviewer-1-card is the base. It holds the only finding that both advocates, the orchestrator's replay of `scripts/work-map.sh:60-83` and the fault-finder confirm as Blocking (F1, the publish acceptance at plan line 206 that cannot pass on a correct rebuild). It covers 13 of the 15 plan tasks with checked file evidence, and five of its six Medium findings survived the debate at Medium. Its weaknesses are known and bounded: three wrong line citations (all on true findings), F2's evidence pointing at sentences that do not reach the handoff, one finding without a fix (F11), and no statement of what it did not read. reviewer-2-card scores well on structure and honesty about limits, and it found the one gap reviewer-1-card missed (no step reads the board Iteration value), but its Blocking grade was over-stated, its rows 376 and 1261 part changes nothing, and it endorsed the plan lines that hold the Blocking defect.

### Strengths to Preserve from Base

1. F1 with its mechanism (feature order by best story key, empty `feature-order.tsv`, ids by position) and its fix that keeps the real owner check.
2. The Medium findings F2 to F6, each with a concrete fix and an acceptance check.
3. The Notes F7 to F14 (F8 kept as a Note after the debate).
4. The "Checked and holds" list, which confirms the plan's counts and the planning-input search.

### Strengths to Incorporate from Non-Base Variants

1. From reviewer-2-card F1 (Findings, "F1: The required live verification is incomplete"): the missing board Iteration read, plus the debate's addition that plan line 203 is false; graded Medium, without the rows 376 and 1261 part.
2. From reviewer-2-card F2: the coverage-matrix note on source line 9 (Note, no plan change).
3. From reviewer-2-card "Review limits": a short statement of what the merged review did and did not read or run.
4. From reviewer-2-card "Checked and holds": closed-story handling, the 24 against 23 distinction and the five-story Later mechanism (the endorsement of plan lines 165-185 and 203-209 is not carried over).
