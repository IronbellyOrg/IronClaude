# Base Selection: two reviewer cards (pre-execution review of TASK-WF-designSpec-20261222-214430)

## Metadata

- Candidates (input order): `reviewer-1-card` (variant 1, analyzer on the sonnet class, file `variant-1-original.md`) and `reviewer-2-card` (variant 2, qa on the haiku class, file `variant-2-original.md`).
- Source: the plan under review and its spec, `.dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md`.
- Inputs to this step: both cards, `diff-analysis.md`, the Round 1 and Round 2 debate files, `invariant-probe.md`, `quant-scores.json`, `scoring-pass1.json`, `scoring-pass2.json`, `reconcile-output.json`, `candidate-inputs.json`, `scoring-record.json`.
- Debate result entering this step: 23 of 25 points agreed after Round 2 (92.0 percent; threshold 80 percent); every taxonomy level covered. Two points stayed split: S-001 (form of the cards) and C-008 (grade of the ledger-pin finding).
- Invariant gate: Round 2.5 found 3 HIGH unaddressed items (INV-010, INV-011, INV-016), all about how the blocking findings are repaired. They do not change the ranking below; they are carried into the refactor plan.
- Judges: the two qualitative passes and the reconciliation ran on the opus class; both advocates ran on the sonnet class, so the judge class differs from every debater.

## Quantitative Scoring (50% weight)

Computed by `/tmp/ic-1099-quant2.py` (stdlib only, deterministic; its full printout is in `quant-scores.log`, the numbers in `quant-scores.json`). The source requirements are the six acceptance ids of issue 1099 (REQ-1099001 to REQ-1099006).

| Metric | Weight | reviewer-1-card | reviewer-2-card | How it was computed |
|--------|--------|-----------------|-----------------|---------------------|
| Requirement coverage (RC) | 0.30 | 0.6667 (4 of 6) | 1.0000 (6 of 6) | A requirement id counts when it appears anywhere in the card. V1 names REQ-1099001, 002, 003, 006; V2 names all six, four of them only through the refs of its finding F8 |
| Internal consistency (IC) | 0.25 | 1.0000 (0 of 23) | 1.0000 (0 of 29) | 1 minus contradictions between claims inside the same card; the debate found no direct contradiction between two claims inside either card (V1 F7 and V2's two notes were graded under CORR-4 instead) |
| Specificity ratio (SR) | 0.15 | 1.0000 (21 concrete, 0 vague) | 1.0000 (14 concrete, 0 vague) | Concrete statements over concrete plus vague ones; no vague word of the protocol list occurs in either card |
| Dependency completeness (DC) | 0.15 | 1.0000 (17 of 17) | 1.0000 (no internal reference) | Bare `F<number>` references in the summary resolve to a finding of the same card; V2 has none, which scores 1.0 by the rule that an empty set loses nothing |
| Section coverage (SC) | 0.15 | 0.5000 (2 of 4) | 1.0000 (4 of 4) | Level-2 sections over the maximum of both cards |
| **quant_score** | | **0.8250** | **1.0000** | 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC |

Limits of this layer, stated so that nobody reads more into it than it holds: RC rewards V2 for listing all six requirement ids on its finding F8, which the debate found invalid (a verbatim acceptance block would fail the plan gate); SC rewards the number of headings, not their value. The layer does not measure whether a finding is true.

## Qualitative Scoring (50% weight) and Position-Bias Mitigation

Two independent full evaluations of all 30 criteria for both cards: pass 1 in input order (reviewer-1-card, then reviewer-2-card), pass 2 in reverse order. The criteria were applied to a reviewer card by their nearest equivalent (both evaluators were given the same instruction: risks are the risks of the reviewed plan the card names, mitigation is the fix or check it asks for, and a criterion with no equivalent in a card is NOT MET), with the facts that the debate established counting for CORR-1, CORR-2 and CORR-5.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| STR-4 | reviewer-2-card | NOT MET | MET | disagree | MET (re-evaluated with both pieces of evidence; the re-evaluation read the refs and citation ranges that pass 1 had missed) |
| all other 59 criterion and card pairs | both | same | same | agree | as passed |

- Disagreements found: 1 of 60 criterion and card pairs.
- Verdicts changed by the re-evaluation: 1 (the pass 1 verdict of STR-4 for reviewer-2-card).
- The generated block below carries every one of the 30 criteria for both cards with the final claim, evidence and verdict; it is the only place where the scoring cells are written.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | The card covers every explicit requirement of the review task: auditing the plan against the spec for correctness, coverage and deviation classification. | The debate found that the card missed three real plan defects that the V1 advocate conceded: C-012 (locator reads against the Task 8 read list), C-013 (Task 2 'open 2') and C-014 (the reader time rules). See transcript Round 2 Concessions: 'C-012 and C-013 are real plan defects that Variant 1 missed'. | NOT MET | The card covers every explicit requirement of the review task: auditing the plan against the spec for correctness, coverage and deviation classification. | The debate found the card missed C-004 (the exact-key contract test, which it 'do[es] not count') and C-006 to C-010. V2 advocate, Round 1: 'C-006, C-007, C-008, C-009, C-010: Variant 1 wins on existence ... Variant 2 raised none of them.' |
| COMP-2 | Addresses edge cases and failure scenarios | MET | The card deals with edge cases and failure scenarios in the reviewed plan. | F3: 'Every unread-worktree path goes through _failed_worktree, which builds the state with no status, so progress stays None'. F2: the 100-worktree x 235-package over-budget case. | MET | The card deals with edge cases and failure scenarios in the reviewed plan. | F6: an untouched task with no ledger record. F7: 'a clock more than 30 seconds ahead'. Notes: 'The failed-worktree path returns before the proposed successful-status insertion point.' |
| COMP-3 | Includes dependencies and prerequisites | MET | The card names dependencies and prerequisites in the reviewed plan. | F3: 'Package binding is first written in Task 7'. F9: 'applying the schema file with the third-party jsonschema package'. F10: 'no task adds a memo parameter' to _read_worktree. | MET | The card names dependencies and prerequisites in the reviewed plan. | F6: 'the required plan headings are introduced only in Task 3'. F4: 'requires the producer to use an external schema-validation package'. |
| COMP-4 | Defines success/completion criteria | MET | The card gives a verdict and says what would let the plan pass. | Summary: 'Verdict: do not run `/sc:implement` yet. Five findings block: ... (F1) ... (F2) ... (F3) ... (F4) ... (F5)'. Each finding is flagged blocking:true or false. | MET | The card gives a verdict and says what would let the plan pass. | Summary: 'Verdict: FAIL. Eight blocking plan defects need correction before execution.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | The card says what it explicitly left out of scope. | Summary: 'Not verified: sweep run time and the sweep-file byte sizes (spec figures from the invariant probe).' F2: 'I did not re-measure this figure.' | MET | The card says what it explicitly left out of scope. | Notes: 'No commands, tests, timing measurements or live rendering were run ... Runtime performance and actual screen behavior remain unverified.' Summary: 'I do not confirm task ordering or the untracked mock-up source as independent blockers'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | The card makes no factual errors or claims the debate found false. | The debate withdrew F3's 'Task 6 ACs cannot pass on their own' (Round 2: '_package_active already exists ... My "cannot pass alone" claim is withdrawn'). It also withdrew F1's description of the 48 callers as a file count of an unscoped search. | NOT MET | The card makes no factual errors or claims the debate found false. | The debate dropped F3 (C-011) and F8 (C-015) as invalid: 'C-011 is invalid (Drop). C-015 is invalid (Drop). Both Variant 2 findings F3 and F8' (V2 advocate, Round 2 Concessions). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | The fixes and checks the card implies can be done within the plan's constraints. | F2 asks for the missing spec 4.6 step 2, F4 for a measured whole sweep and F5 for the spec-run clause. The debate did not find that any implied fix breaks the plan gate: X-004 (V1 'correctly left the acceptance block alone'), agreed at 88%. | NOT MET | The fixes and checks the card implies can be done within the plan's constraints. | F8 asks for the acceptance block on plan lines, which 'would make the plan fail quality-gates.md:30' (X-004, agreed at 88%). F3 asks for a final verification task that 'quality-gates.md:22' bars. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | The card uses its terms consistently and accurately. | It maps Tier 1 ids consistently ('F-01 (as F1), F-02 (F2), F-03 (F6)'). Severity MAJOR/MINOR and the category labels follow findings-v2. S-003 is agreed for V1: role 'plan' on code files is the only value the schema allows. | NOT MET | The card uses its terms consistently and accurately. | The Adherence summary 'Drift: 8' applies the post-execution deviation taxonomy to pre-execution findings. Debate S-001: 'the "Drift 8" taxonomy on a pre-execution card is a form issue'. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | The card does not contradict itself. | F7 has category 'unpassable-check' but 'blocking':false. The debate flagged this: 'F7's own category label is `unpassable-check`, yet it is marked non-blocking' (Round 1 Concessions). | NOT MET | The card does not contradict itself. | Summary calls the exact-key tests 'a real compatibility risk' and then declines to count them. The debate said the card 'contradicts its own warning ("a real compatibility risk") by not counting it' (V1 advocate, Round 1, weakness 4). |
| CORR-5 | Claims supported by evidence or rationale within the document | NOT MET | Every claim on the card is backed by evidence or a reason. | Some claims were found unsupported. The F1 'file count of an unscoped name search' was withdrawn as 'an inference'. The F3 'cannot pass on their own' coupling was withdrawn. F2 rests on a figure the card says it 'did not re-measure'. | NOT MET | Every claim on the card is backed by evidence or a reason. | F3 and F8 were found invalid, and F4 and F7 over-graded: 'F4 and F7 are over-graded to Medium' (V2 advocate, Round 2). All eight findings are blocking, but the card gives no grading reason for each. |
| Subtotal |  | 2/5 |  |  | 0/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | The card's sections are in a logical order. | Header fields, then '## Summary' with the verdict and the Tier 1 mapping, then '## Findings block' with F1-F10, blocking findings first. | MET | The card's sections are in a logical order. | Header fields, then '## Summary' (verdict), '## Adherence summary', '## Notes', then '## Findings block'. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | The card's heading levels are consistent, with no orphaned subsections. | There are two level-2 sections, '## Summary' and '## Findings block', and no deeper headings that could be orphaned. | MET | The card's heading levels are consistent, with no orphaned subsections. | There are four level-2 sections (Summary, Adherence summary, Notes, Findings block) and no orphaned deeper headings. |
| STR-3 | Clear separation of concerns between sections | MET | Each section has its own job. | '## Summary' holds the verdict and confirmations. '## Findings block' holds the structured findings-v2 records with citations. | MET | Each section has its own job. | Summary: the verdict and confirmations. Adherence summary: counts. Notes: qualifications and unverified items. Findings block: the structured records. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | The card has navigation aids such as cross-references. | Summary: 'I confirm these Tier 1 findings ...: F-01 (as F1), F-02 (F2), F-03 (F6), F-04 (F7), F-05 (F3) and F-06 (F4)'. Findings carry refs ids such as REQ-1099003. | MET | The card meets the criterion through the equivalents it allows: each finding carries reference ids and line-range citations, and the Summary points to the first review's finding ids, though it never maps them to this card's own F1-F8. | Summary cites first-review ids: "(F-02, F-06, F-08)", "(F-10)", "(F-05)", "(F-09, F-13)". F1 has "refs":["REQ-1099006","T26"] and a citation with "line_start":203,"line_end":205. F8 refs REQ-1099001 to REQ-1099006. Notes cite "test_cli_contract.py:1110-1143". Pass 1 missed the refs and citation ranges; its point that the F-xx ids are not mapped to F1-F8 is correct. |
| STR-5 | Follows conventions of the artifact type | MET | The card follows the conventions of a reflect reviewer card. | It has a fenced 'findings-v2' block with the id, severity, blocking, category, lens, claim, refs and citations fields, and a reviewer_model_self_report line. Debate S-002 and S-003 were agreed for V1 (per-finding grading, legal citation roles). | NOT MET | The card follows the conventions of a pre-execution reflect reviewer card. | It uses the post-execution taxonomy line 'Authorized expansion: 0 \| Necessary deviation: 0 \| Drift: 8 \| Regression: 0' on a pre-execution card, which the debate (S-001) called misplaced. All eight findings are blocking, against per-finding grading (S-002 went to V1). |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | The card avoids vague wording. | Findings are stated flatly, for example F1: 'A new `progress` key fails both.' and F5: 'A brainstorm-only worktree ... is not active'. No 'should consider', 'might' or 'as appropriate' was found. | MET | The card avoids vague wording. | Findings are stated flatly, for example F5: 'Correct locator discovery therefore violates the planned allowed-read check.' No 'should consider', 'might' or 'as appropriate' was found. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | The card is concrete rather than abstract. | F1 cites 'tests/sweep/test_cli_contract.py:1110-1132 asserts the exact 15 top-level keys and `len(payload) == 15`'. F3 cites probes.py 1411-1443. | MET | The card is concrete rather than abstract. | F2: 'replaces a measured whole sweep on this checkout within 90 seconds with timing one function on a synthetic fixture and no passing threshold'. Notes cite test_cli_contract.py:1110-1143. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section's purpose can be stated in one sentence. | Summary: the verdict and which findings block. Findings block: one record per defect with citations. | MET | Each section's purpose can be stated in one sentence. | Summary: the verdict. Adherence summary: scope and counts. Notes: caveats. Findings block: the defects with citations. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms are defined the first time they appear. | No evidence found. Searched the Summary and F1-F10. 'AC' (F3, F8), 'WP2' (F4), 'GOLDEN_V1' (F1), 'MiB' and 'Check 11' (F8) are used without definition. | NOT MET | Acronyms and domain terms are defined the first time they appear. | No evidence found. Searched the Summary, Notes and F1-F8. 'locator' (F5), 'producer' (F4), the Tier 1 ids 'F-02, F-06, F-08' and the refs 'WP2', 'WP8' and 'T26' are used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | The card states clear next steps or decision points. | Summary: 'Verdict: do not run `/sc:implement` yet. Five findings block'. | MET | The card states clear next steps or decision points. | Summary: 'Verdict: FAIL. Eight blocking plan defects need correction before execution.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | The card names at least 3 risks of the plan, each with a probability and an impact. | No evidence found. Searched F1-F10 and the Summary. Severity and blocking give impact, but no finding gives a likelihood or probability. | NOT MET | The card names at least 3 risks of the plan, each with a probability and an impact. | No evidence found. Searched F1-F8, the Summary and the Notes. Blocking and severity give impact, but no finding states a likelihood. Only the uncounted exact-key risk is called conditional. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | The card gives a fix or check for every risk it names. | No evidence found for every finding. Searched F1-F10. F1, F7, F8 and F10 state the defect without saying what the fix is; F8 only says 'the AC passes whatever the code does'. | NOT MET | The card gives a fix or check for every risk it names. | No evidence found for every finding. Searched F1-F8. F4, F5 and F6 state the conflict without saying what change would fix it. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | The card deals with failure modes and recovery procedures in the plan. | F2: the spec's over-budget fallback ('shrink worktrees[].packages when still over budget') is built by no task. F3: the unread-worktree failure path through _failed_worktree leaves progress None. | MET | The card deals with failure modes and recovery procedures in the plan. | F1: 'Whole-file size fitting omits shrinking existing sweep package lists after progress rows are exhausted ... forbidding the required fallback.' Notes: the failed-worktree early-return path. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | The card considers outside dependencies and how they fail. | F1: the existing contract test file, which the plan does not name, fails on a new key ('A new `progress` key fails both'). F9: the third-party jsonschema package conflicts with the stdlib-only rule. | MET | The card considers outside dependencies and how they fail. | F4: 'an external schema-validation package'. Notes: the existing exact-key tests 'reject an added progress key when their fixture receives one'. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | The card asks for a monitoring or validation step that would detect the risk. | F4: 'Spec WP2 done-when requires one measured sweep on this checkout inside the 90 s budget, recorded ... No task measures a whole real sweep.' F8: the lint check 'cannot detect a second definition'. | MET | The card asks for a monitoring or validation step that would detect the risk. | F2 asks for a measured whole sweep with a passing threshold. F3: 'omits the required full test suite, full lint check and live screen comparison'. F7: 'Reader acceptance has no check'. |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | The card reasons about collection boundaries (empty, single, maximum size). | F2: 'Task 9's 100-worktree x 235-package check under 2 MiB cannot pass by dropping progress rows alone' (maximum-size case). | MET | The card reasons about collection boundaries (empty, single, maximum size). | F1: size fitting 'after progress rows are exhausted' (empty progress at maximum file size, ref T26). |
| INV-2 | Handles state variable interactions across component boundaries | MET | The card reasons about state passed between components. | F3: _failed_worktree 'builds the state with no status, so progress stays None', and no task says where the unknown row is made. F10: a per-collect memo shared across worktrees 'with no module-level state'. | MET | The card reasons about state passed between components. | F5: Task 7's locator must inspect candidate packages before binding, but Task 8 permits reads only after binding. F7: 'preventing an older observation from appearing newer within one session'. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | The card finds missing guards or validation. | F3: the early-return paths skip the planned hook. F8: 'Check 11 only scans src/superclaude/cli/ ... so the AC passes whatever the code does'. | MET | The card finds missing guards or validation. | F7: no check 'treating a clock more than 30 seconds ahead as an error'. F5: the allowed-read guard blocks correct locator reads. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | The card finds count or range disagreements. | F1: 'pins the exact 15 top-level keys (len == 15)' and 'the 48 callers count'. F7: 'fails when one pattern drifts' holds for 2 of 9. | MET | The card finds count or range disagreements. | F6: 'expects a ledger-only parser to include an untouched task in its open count. That task has no ledger record'. |
| INV-5 | Considers interaction effects when features or components combine | MET | The card considers what happens when tasks or features combine. | F3: Task 6 and Task 7 coupling. F6: Task 15 against Task 13's promise of no assertion edits. F9: Task 2's stdlib-only rule against Task 5's validate_document. | MET | The card considers what happens when tasks or features combine. | F5: Task 7 against Task 8. F4: Task 5 against Task 2. F1: Task 9's unchanged-keys rule against the spec's step 2 fallback. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 23 | 30 | 0.76666666666666672 | 0.82499999999999996 | 0.79583333333333339 |
| reviewer-2-card | 20 | 30 | 0.66666666666666663 | 1 | 0.83333333333333326 |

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

## Margin analysis and tiebreaker

| | reviewer-1-card | reviewer-2-card |
|---|---|---|
| quant_score (weight 0.50) | 0.8250 | 1.0000 |
| qual_score (weight 0.50), final MET count over 30 | 0.7667 (23) | 0.6667 (20) |
| combined variant_score | 0.7958 | 0.8333 |

- Ranking by combined score alone: reviewer-2-card first, reviewer-1-card second. Margin 0.0375, under the 0.05 tiebreaker trigger, so the protocol's tiebreaker decides.
- Level 1, debate performance: points on which both Round 2 advocates named the same winner among the two cards. reviewer-1-card won 11 (S-002, S-003, C-004, C-005, C-006, C-007, C-009, C-010, X-001, X-002, X-004); reviewer-2-card won 3 (C-012, C-013, C-014). The remaining agreed points went to MERGE or NEITHER (C-001, C-002, C-003, X-003, C-011, C-015) and two points stayed split (S-001, C-008). Level 1 separates the two cards, so levels 2 and 3 are not needed.
- Tiebreaker applied: yes, level 1. Margin before the tiebreaker: 3.75 points of the 100-point combined scale.
- The quantitative layer favours reviewer-2-card mainly through RC (it lists all six requirement ids on one invalid finding) and SC (it has two more headings); the qualitative layer favours reviewer-1-card by 3 criteria, chiefly CORR (2 against 0) because the debate found two of the eight findings of reviewer-2-card invalid (C-011, C-015) and others over-graded.

## Selected Base: Variant 1 (reviewer-1-card, analyzer)

### Selection rationale

- Eleven of the points on which the two advocates agreed went to reviewer-1-card against three for reviewer-2-card, and the findings that decide the verdict (C-004 the exact-key test pin, C-005 the unread-worktree path, C-006 the dropped spec-run activity clause) were raised, with code evidence that both advocates re-read and confirmed, only by this card.
- reviewer-1-card grades each finding on its own (five blocking, two non-blocking MAJOR, three MINOR); reviewer-2-card marks all eight blocking, and the debate found two of them invalid (C-011 asks for a verification-only task that `quality-gates.md:22` bars; C-015 asks for a verbatim acceptance block that `quality-gates.md:30` bars) and two over-graded (C-003, C-008).
- The base is not complete: it missed C-012, C-013 and C-014, which reviewer-2-card found and the debate confirmed, and it graded C-008 below the grade that one advocate argued for. The refactor plan adds those.
- The scoring block above is complete for both cards; the eligibility floor (at least 1 of 5 on the invariant dimension) is met by both (5 of 5 each), so no card was excluded and no floor suspension applies.

### Strengths to preserve (from the base)

- Per-finding grading with a blocking flag and a separate category for each finding.
- Citations to the code and test files that make a finding checkable (`tests/sweep/test_cli_contract.py:1110-1132`, `tests/observe/test_render.py:2421-2447`, `src/superclaude/cli/sweep/probes.py:1402-1443`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:92-104`, `Makefile:520-523`).
- The statement of what was not verified (sweep run time and byte sizes).

### Strengths to incorporate (from the non-base variant)

- C-012 (reviewer-2-card F5): the locator reads that the spec lists against the allowed-read test of Task 8. Blocking.
- C-013 (reviewer-2-card F6): the ledger-only parser of Task 2 cannot count an untouched task, so "open 2" cannot pass as written. Blocking.
- C-014 (reviewer-2-card F7): the two reader time rules of `merged-requirements.md:211` appear in no task. Medium (an inherited spec gap).
- C-001 clause (reviewer-2-card F1): Task 9's "every old key unchanged" forbids the fallback that spec 4.6 step 2 requires.
- C-003 clause (reviewer-2-card F4): applying a schema file is file reading, against the spec's "pure, no I/O" producer.
- Findings to drop from the merged output: reviewer-2-card F3 (C-011) and F8 (C-015).
