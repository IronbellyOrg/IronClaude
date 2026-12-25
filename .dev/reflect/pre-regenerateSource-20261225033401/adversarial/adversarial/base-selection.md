# Base Selection Report

- Generated: 2026-12-25T04:14:00Z
- Variant 1: `variant-1-original` (sonnet:analyzer card). Variant 2: `variant-2-original` (haiku:qa card).
- Debate status carried in: 12 of 12 points agreed, BLOCKED_BY_INVARIANTS (INV-001 to INV-008). The selection below picks a base text for the merge; it does not clear those items.

## Quantitative Scoring (50% weight)

The weighted totals are in the validated block below and are not repeated here.

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| requirement_coverage | 0.30 | 0.8000 (8 of 10) | 1.0000 (10 of 10) |
| internal_consistency | 0.25 | 1.0000 (0 contradictions among 23 claims) | 0.8182 (2 contradictions among 11 claims) |
| specificity_ratio | 0.15 | 1.0000 (57 concrete, 0 vague) | 1.0000 (30 concrete, 0 vague) |
| dependency_completeness | 0.15 | 1.0000 (13 of 13 finding ids resolve) | 1.0000 (6 of 6 finding ids resolve) |
| section_coverage | 0.15 | 0.5000 (3 of 6 sections) | 1.0000 (6 of 6 sections) |

### How each metric was computed

**Requirement coverage.** The source requirements are the three ids of the source (REQ-1368001 to REQ-1368003) plus the seven "Blocking findings the new plan must fix" of its regeneration brief (source lines 59 to 65), matched by id or by topic.

| # | Source statement | Variant 1 | Variant 2 |
|---|---|---|---|
| 1 | REQ-1368001 | matched by id (F1) | by topic (adherence summary: workspace criteria partial) |
| 2 | REQ-1368002 | by topic ("Partial delivery is stated plainly") | by topic (same line) |
| 3 | REQ-1368003 | matched by id (F2, F8) | by topic ("The local-work cases are concrete") |
| 4 | Brief F1: do not claim the workspace criteria as delivered | sound list, plan line 21 | sound list, "Command-only delivery" |
| 5 | Brief F2: build now, not switched on, no merge commit | F10 and sound list | F5 and sound list |
| 6 | Brief F4: a refused update gets a named result and a test | F8 (names `git-refused`) | sound list (local-work cases) |
| 7 | Brief F8: status must not write the index; check it | F5 | F4 |
| 8 | Brief F9: refuse to overwrite ignored files | no match | sound list ("ignored files") |
| 9 | Brief F10: do not skip just because files are modified | no match | sound list ("unrelated modified files") |
| 10 | Brief F11: hold both locks, then the start check | F1, F3, F9 | F2, F3 |

**Internal consistency.** Claims are the findings plus the "found sound" items (Variant 1: 13 + 10; Variant 2: 6 + 5). Variant 2's deviation table calls F4 and F5 "Blocking (Decision)" and gives the same rows Severity MEDIUM: two contradictions. Variant 1 has none (the `category` field of its findings block is a topic tag, not the grade ground). Metadata lines were left out: each card's self-reported model differs from its pinned model, which is a question about who wrote the card and is passed to the caller.

**Specificity.** A script split each card's prose (everything above the findings block) into sentences and counted those with a digit or a code token as concrete and those with a listed vague word as vague; the ratio is concrete / (concrete + vague).

**Dependency completeness.** Finding ids used in the prose and tables were checked against the findings block. References to the plan, the source and the first-pass card are external and excluded.

**Section coverage.** Second-level headings: Variant 1 has 3, Variant 2 has 6.

### Sensitivity of the result to the judgement calls above

| Alternative | Effect on the selection |
|---|---|
| Count only the three requirement ids (both cards then cover all) | Variant 1 leads on score by 1.86%; inside the 5% band, tiebreaker applies; Variant 1 selected |
| Count the two fact-checked points (C-007, X-002) for Variant 2, as the advocates ended | Variant 2 wins the debate tiebreaker 5 points to 1 and would be the base; the merged finding list would be the same, because the refactor plan lists every finding of both cards |

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | The criterion that all explicit source requirements are covered is met in Variant 1 | The findings block cites REQ-1368001 (F1) and REQ-1368003 (F2, F8), and 'Partial delivery is stated plainly (plan line 21)' covers the two workspace criteria. | MET | The criterion that all explicit source requirements are covered is met in Variant 2 | 'Coverage reviewed: all 3 formal requirement rows and all 34 supplied inferred rows, plus the six tasks' acceptance lists.' |
| COMP-2 | Addresses edge cases and failure scenarios | MET | The criterion that edge cases and failure scenarios are addressed is met in Variant 1 | F4: 'The command's own time limit can kill a merge half way'; F8: 'A file deleted locally but not staged can silently come back'. | MET | The criterion that edge cases and failure scenarios are addressed is met in Variant 2 | F4: fixtures 'do not require a tracked file with unchanged contents but changed file metadata'. |
| COMP-3 | Includes dependencies and prerequisites | MET | The criterion that dependencies and prerequisites are included is met in Variant 1 | F1 names the scheduled job as a dependency: 'The last recorded cron line (2026-12-23) runs the Coordinator checkout's own superclaude with --root /home/coder/workspaces/IronClaude'. | MET | The criterion that dependencies and prerequisites are included is met in Variant 2 | 'The plan names the separate workspace-script dependency and does not claim that workspace automation is complete.' |
| COMP-4 | Defines success/completion criteria | NOT MET | The criterion that success or completion criteria are defined is not met in Variant 1 | No evidence found: searched Findings F1 to F13 and 'Checked and found sound'; the card says what is wrong but not what a corrected plan must show for each finding to close. | NOT MET | The criterion that success or completion criteria are defined is not met in Variant 2 | No evidence found: searched F1 to F6; only F1 says what a corrected plan must show ('must describe one compatible argument layout'). |
| COMP-5 | Specifies what is explicitly out of scope | MET | The criterion that what is out of scope is stated is met in Variant 1 | 'Not checked: nothing was run, the live crontab was not read, and codegraph was not used.' | MET | The criterion that what is out of scope is stated is met in Variant 2 | 'Completed-implementation adherence is not scored: this is a pre-execution review'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | The criterion that freedom from factual errors is not met in Variant 1 | F4 says the previous commit is not reported 'against source line 75', but source line 75 is about new code that stops superclaude from starting; its own advocate corrected this in Round 2. | NOT MET | The criterion that freedom from factual errors is not met in Variant 2 | F5 says the planned search misses 'hooks', but package hooks sit under src/superclaude/hooks, which the search covers; its own advocate conceded this in Round 2. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | The criterion that the technical approaches are feasible is met in Variant 1 | 'Both lock calls match the real signatures. A lock held by a test in the same process will conflict as the tests expect.' | MET | The criterion that the technical approaches are feasible is met in Variant 2 | F1: 'The fixed options, command validation and recording test must describe one compatible argument layout.' |
| CORR-3 | Terminology used consistently and accurately throughout | MET | The criterion that terminology is consistent and accurate is met in Variant 1 | Terms are defined once and reused: 'The git index is git's record of tracked files', 'The run ledger is the file listing active coordination runs'. | MET | The criterion that terminology is consistent and accurate is met in Variant 2 | 'Drift' is used for all six rows of the deviation table and in the adherence summary with one meaning. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | The criterion that there are no internal contradictions is met in Variant 1 | The verdict FAIL agrees with five findings marked Blocking, and each blocking flag in the findings block matches the prose grade of F1 to F13. | NOT MET | The criterion that there are no internal contradictions is not met in Variant 2 | The deviation table calls F4 and F5 'Blocking (Decision)' and gives the same rows Severity MEDIUM. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | The criterion that claims are supported by evidence is met in Variant 1 | Every finding cites plan lines, for example F2: 'Plan line 62' and 'Plan line 96', and F1 cites 'src/superclaude/cli/engine/worker.py:556-562'. | MET | The criterion that claims are supported by evidence is met in Variant 2 | Every finding ends with 'Evidence:' and absolute paths with line numbers, for example plan ':62', ':96', ':100', ':111'. |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | The criterion that the section ordering is logical is met in Variant 1 | Order: verdict, blocking findings F1 to F5, medium F6 to F12, note F13, then 'Checked and found sound', then the findings block. | MET | The criterion that the section ordering is logical is met in Variant 2 | Order: verdict, findings, sound list, deviation table, adherence summary, notes, findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | The criterion that the hierarchy depth is consistent is met in Variant 1 | Three second-level sections ('Findings', 'Checked and found sound', 'Findings block') with bullets only below them. | MET | The criterion that the hierarchy depth is consistent is met in Variant 2 | Six second-level sections and no deeper heading. |
| STR-3 | Clear separation of concerns between sections | MET | The criterion that sections are clearly separated by concern is met in Variant 1 | Defects are under 'Findings' and confirmed-sound items under 'Checked and found sound'; neither list mixes the two. | MET | The criterion that sections are clearly separated by concern is met in Variant 2 | 'Findings', 'Checked and found sound', 'Deviations', 'Adherence summary' and 'Notes' each hold one kind of content. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | The criterion that navigation aids are present is met in Variant 1 | Finding ids F1 to F13 and cross-references such as 'This confirms the first-pass card's T1-F1'. | MET | The criterion that navigation aids are present is met in Variant 2 | The deviation table lists F1 to F6 with location and evidence columns. |
| STR-5 | Follows conventions of the artifact type | MET | The criterion that the conventions of a review card are followed is met in Variant 1 | Verdict line, confidence line, graded findings, a findings-v2 block with one line per finding and a model self-report line. | MET | The criterion that the conventions of a review card are followed is met in Variant 2 | Verdict line, confidence line, graded findings, a findings-v2 block with one line per finding and a model self-report line. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | The criterion that the language is unambiguous is met in Variant 1 | F2: 'Consequence: every update raises before git runs.' | MET | The criterion that the language is unambiguous is met in Variant 2 | F1: 'Following both instructions prevents a successful update'. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | The criterion that statements are concrete is met in Variant 1 | F1: 'The plan locks the Coordinator checkout's path instead (plan line 96).' | MET | The criterion that statements are concrete is met in Variant 2 | F1: 'that argument is -c, which is forbidden'. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | The criterion that each section has a clear purpose is met in Variant 1 | Each finding opens with a one-sentence statement, for example 'F3 ... The start check can test the wrong copy of superclaude.' | MET | The criterion that each section has a clear purpose is met in Variant 2 | Each finding opens with a bold one-sentence statement, for example 'the Git command gate rejects the planned update call'. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | The criterion that domain terms are defined on first use is met in Variant 1 | 'The "engine tick" is the job cron starts every minute'. | NOT MET | The criterion that domain terms are defined on first use is not met in Variant 2 | No evidence found: searched F1 to F6 and the sound list; 'index', 'gate' and 'Drift' are used without a definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | The criterion that decision points are clearly identified is met in Variant 1 | 'The plan should not be executed as written.' and five findings marked Blocking with their ground. | MET | The criterion that decision points are clearly identified is met in Variant 2 | 'verdict: FAIL' with five findings marked 'Blocking (Decision)'. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | The criterion that at least 3 risks with probability and impact are identified is not met in Variant 1 | No evidence found: searched F1 to F13; consequences are given but no probability for any risk. | NOT MET | The criterion that at least 3 risks with probability and impact are identified is not met in Variant 2 | No evidence found: searched F1 to F6; no probability is given for any risk. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | The criterion that a mitigation is given for each risk is not met in Variant 1 | No evidence found: searched F1 to F13; most findings state the defect and consequence and name no correction. | NOT MET | The criterion that a mitigation is given for each risk is not met in Variant 2 | No evidence found: searched F2, F3, F4 and F6; they state the defect and name no correction. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | The criterion that failure modes and recovery are addressed is met in Variant 1 | F4: 'the checkout that scheduled jobs run can be left with mixed old and new files and a leftover git lock' and 'The limits text names the leftover lock but not the mixed files'. | NOT MET | The criterion that failure modes and recovery are addressed is not met in Variant 2 | No evidence found: searched F1 to F6 and Notes; no interrupted update, timeout or recovery is discussed. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | The criterion that external dependencies and their failures are considered is met in Variant 1 | F12 covers a fetch from the remote that times out; F1 covers the scheduled job that keeps running. | MET | The criterion that external dependencies and their failures are considered is met in Variant 2 | F2: 'the relevant engine job remains free to run during the update'. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | The criterion that a validation mechanism for risk detection is included is met in Variant 1 | F3: 'No test runs the default check against broken code.' | MET | The criterion that a validation mechanism for risk detection is included is met in Variant 2 | F3: 'The injected failing check and patched-default test prove exit handling, but not that the default checks the updated code.' |
| Subtotal |  | 3/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | The criterion that boundary conditions for collections are addressed is not met in Variant 1 | No evidence found: searched F1 to F13 for an empty, single or maximum case of a collection. | MET | The criterion that boundary conditions for collections are addressed is met in Variant 2 | F4: 'Removing those assertions from all but one test still satisfies the named check', the single-element case of the set of state tests. |
| INV-2 | Handles state variable interactions across component boundaries | MET | The criterion that state interactions across component boundaries are handled is met in Variant 1 | F1: the update's lock key and the scheduled job's lock key differ, so 'the job keeps starting and running while the merge changes its code'. | MET | The criterion that state interactions across component boundaries are handled is met in Variant 2 | F2: 'The plan names the lock after the checkout being updated. The real engine names its lock after the folder it scans.' |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | The criterion that guard condition gaps are identified is met in Variant 1 | F7: 'The branch is not checked again once the locks are held.' | MET | The criterion that guard condition gaps are identified is met in Variant 2 | F1: the gate 'accepts exactly six command names' and the update call puts another argument first. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | The criterion that count divergence scenarios are covered is met in Variant 1 | F2: 'the first argument is -c', a position error against the 'one of six git commands' rule. | MET | The criterion that count divergence scenarios are covered is met in Variant 2 | F1: 'accepts exactly six command names'; F4: 'one occurrence'. |
| INV-5 | Considers interaction effects when features or components combine | MET | The criterion that interaction effects are considered is met in Variant 1 | F9: 'holding the lock across the merge and an unbounded-value start check can make --add calls time out'. | MET | The criterion that interaction effects are considered is met in Variant 2 | F1: 'Following both instructions prevents a successful update and makes the successful-update acceptance cases fail.' |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 25 | 30 | 0.83333333333333337 | 0.86499999999999999 | 0.84916666666666663 |
| variant-2-original | 23 | 30 | 0.76666666666666672 | 0.95454545454545459 | 0.8606060606060606 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 4/5 | true |
| variant-2-original | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1-original
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated Variant 1 then Variant 2; pass 2 evaluated Variant 2 then Variant 1, with evidence drawn from other passages of each card. Both passes hold all 30 criterion ids for each variant.

| Variant | Criteria where the passes disagreed | Verdicts changed by reconciliation |
|---|---|---|
| variant-1-original | 0 | 0 |
| variant-2-original | 0 | 0 |

Both passes were made by the same evaluator, which is the likely reason for the full agreement; this lowers the value of the second pass and is recorded as a limit of this scoring.

## Margin and Tiebreaker Analysis

- Combined scores: Variant 2 0.8606, Variant 1 0.8492. Margin 1.14 percentage points: inside the 5% band, so the tiebreaker applies.
- Level 1, debate points won: Variant 1 three (C-006, C-007, X-002), Variant 2 three (S-001, C-005, X-001); C-001 to C-004 are shared, A-001 and A-002 are shared answers. Tied.
- Level 2, correctness criteria met: Variant 1 four, Variant 2 three. Variant 1 is selected.
- Tiebreaker applied: yes (level 2).

## Selection Rationale

Variant 1 is the base. It holds every defect Variant 2 reports and seven more, among them the only finding on a merge killed part way, and both advocates named it the better base for coverage in Round 2. Variant 2 scores higher on the numbers because it has more sections and touches all ten source statements, but it called the ledger sentence sound against the live schedule and its table contradicts its own grades.

## Strengths to Preserve from Base

- The consequence line under each finding and the link to the first-pass finding it confirms.
- The plain-word definitions of the engine tick, the git index, the run ledger and a fast-forward.
- The long "Checked and found sound" list, which tells the reviser what to leave alone.
- The findings on a killed merge, the branch re-check, the unstaged deletion, the fetch wording and the fetch timeout.

## Strengths to Incorporate from Non-Base Variants

- Variant 2 F5: the grade Blocking (Decision) for the narrow "nothing calls it" test, with the corrected gap list (`scripts/`, `.github/`, the excluded command folder).
- Variant 2 F4: the separate statement that one occurrence of a word cannot prove an assertion in every state test.
- Variant 2 F1: the recording test (plan line 111) must match the one argument layout.
- Variant 2 F3: the injected and patched tests prove exit handling only.
- Variant 2's deviation table (classification of every finding), with its severity column made consistent, and its adherence summary line that completed-work adherence is not scored before execution.
