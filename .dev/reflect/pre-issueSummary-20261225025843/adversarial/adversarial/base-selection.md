# Base Selection Report

- Generated: 2026-12-25T03:22:56Z
- Variant 1: `variant-1-original` (sonnet:analyzer card). Variant 2: `variant-2-original` (haiku:qa card).
- Debate status carried in: 11 of 11 points agreed, BLOCKED_BY_INVARIANTS (INV-001, INV-002, INV-003, INV-007). The selection below picks a base text for the merge; it does not clear those items.

## Quantitative Scoring (50% weight)

The weighted totals are in the validated block below and are not repeated here.

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| requirement_coverage | 0.30 | 1.0000 (11 of 11) | 0.6364 (7 of 11) |
| internal_consistency | 0.25 | 1.0000 (0 contradictions among 12 findings) | 1.0000 (0 contradictions among 8 findings) |
| specificity_ratio | 0.15 | 1.0000 (16 concrete, 0 vague) | 1.0000 (35 concrete, 0 vague) |
| dependency_completeness | 0.15 | 1.0000 (12 of 12 finding ids resolve) | 1.0000 (8 of 8 finding ids resolve) |
| section_coverage | 0.15 | 1.0000 (2 of 2 sections) | 1.0000 (2 of 2 sections) |

### How each metric was computed

**Requirement coverage.** The source requirements are the three ids in the spec (REQ-1368001 to REQ-1368003; the plan uses the same three and adds none) plus the eight statements of the direction file, which has no ids and is matched by topic (the edge-case rule of A.1).

| # | Source statement | Variant 1 | Variant 2 |
|---|---|---|---|
| 1 | REQ-1368001 | matched by id | matched by id |
| 2 | REQ-1368002 | matched by id | matched by id |
| 3 | REQ-1368003 | matched by id | matched by id |
| 4 | Direction line 5: both questions wait for the owner | opening line of the Assessment | F2 and F7 |
| 5 | Direction line 5: build and test now, not switched on, no merge commit | F1 | F2 |
| 6 | Direction line 6: wait a day before a merge commit | F8 | no match |
| 7 | Direction line 6: never reset, rebase or force push | F6 (the check of that rule) | F3 (the check of that rule) |
| 8 | Direction line 7: hold two locks, start check, report | F4 | no match |
| 9 | Direction line 7: do not skip just because files are modified | F3 | no match |
| 10 | Direction line 7: skip only when a modified or untracked file is touched | F3 | no match |
| 11 | Direction line 8: the calling script is separate work in the Coder repository | F7 | F1 |

**Internal consistency.** The findings were compared in pairs and the counts in each verdict sentence were compared with the findings block. Metadata lines were left out: Variant 2's closing line says "OpenAI ChatGPT" while its header says `claude-haiku-5-5`. That is a question about which model wrote the card, not a contradiction in the review, and it is passed to the caller.

**Specificity.** A script split each Assessment into sentences and counted those with a number or a code or path token as concrete, and those with a listed vague word as vague. The ratio is the A.1 detail formula, concrete / (concrete + vague).

**Dependency completeness.** Finding ids used in the prose were checked against the findings block. References to the plan, the spec and the earlier Tier 1 card are external and excluded.

### Sensitivity of the result to the two judgement calls above

| Alternative | Effect on the selection |
|---|---|
| Count only the three requirement ids (both cards then cover all) | Variant 2 leads on score; margin 3.33%, tiebreaker still applies; Variant 2 selected |
| Use the summary-table wording for specificity (concrete / all sentences: 16 of 20 against 35 of 69) | Variant 1 leads by 4.32%, tiebreaker still applies; Variant 2 selected |

The selected base is the same in every case.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | All explicit source requirements are covered in Variant 1 | The findings block cites REQ-1368001, REQ-1368002 and REQ-1368003; F1, F3, F4 and F8 cover the build order, the modified-files rule, the locks and start check, and the one-day wait of the direction. | NOT MET | Coverage of all explicit source requirements is not met in Variant 2 | It cites REQ-1368001 to REQ-1368003 but has nothing on direction line 7 (locks, start check, touched-file rule) or the one-day wait of line 6; its advocate conceded the line 7 gap in Round 2. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Edge cases and failure scenarios are addressed in Variant 1 | F2: 'overwrites ignored local files by default'; F5: 'a merge that git refuses is never reported'. | MET | Edge cases and failure scenarios are addressed in Variant 2 | F4: 'An incoming tracked file can therefore collide with an untracked local file after the command has selected the update path'. |
| COMP-3 | Includes dependencies and prerequisites | MET | Dependencies and prerequisites are included in Variant 1 | F4 names the engine's lock and the ledger job's lock as things to hold during an update; the F7 claim names the Coder script that must call the command. | MET | Dependencies and prerequisites are included in Variant 2 | F1: 'identify the remaining dependency' (the caller in the other repository); F7 names the separate installed copy as a prerequisite. |
| COMP-4 | Defines success/completion criteria | NOT MET | Success or completion criteria are not defined in Variant 1 | No evidence found: searched Assessment F1 to F12 and the findings block; the card says what is wrong but not what a corrected plan must show for each finding to close. | MET | Completion criteria are defined in Variant 2 | F8: 'Require suppression of those writes and an index-preservation check'; F2: 'The plan must distinguish building and testing from switching it on'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | What is out of scope is stated in Variant 1 | 'Not checked: no commands or tests were run; the ledger job's lock was not located', and F1: 'Holding the merge-commit work (Task 6) is consistent with the direction'. | MET | What is out of scope is stated in Variant 2 | F1: 'Keep the other repository outside this branch'; F7: 'It does not authorize building that separate installation before the owner's answer'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | Freedom from factual errors is not met in Variant 1 | F6 is headed 'blocking (unpassable check)' although plan line 113 names no pattern; its own advocate said in Round 2 that 'Unpassable' was wrong. | NOT MET | Freedom from factual errors is not met in Variant 2 | The spot checks of pass 1 hold, but they do not cover F6, whose 'cannot run' is too strong on the reading both advocates accepted in Round 2. The same strictness was applied to F6 of Variant 1. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | The technical approaches are feasible in Variant 1 | F2 points to '--no-overwrite-ignore', an option of git merge, and F4 points to an engine lock that exists in src/superclaude/cli/engine/schedule.py (tick_lock). | MET | The technical approaches are feasible in Variant 2 | F8 proposes a suppression 'The repository already uses' in src/superclaude/cli/sweep/probes.py:450-468. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology is consistent and accurate in Variant 1 | 'Direction' is defined once in the Assessment opening and used with that meaning in F1, F3, F4 and F8; blocking, medium and note match the flags in the findings block. | MET | Terminology is consistent and accurate in Variant 2 | Grades carry the same reason words throughout: 'Blocking (Decision)', 'Blocking (Missing)', 'Medium', 'Note'. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | There are no internal contradictions in Variant 1 | The verdict 'Six findings block it, three are medium, three are notes' matches the block: F1 to F6 blocking, F7 to F9 MAJOR and not blocking, F10 to F12 MINOR. | MET | There are no internal contradictions in Variant 2 | 'Five blocking findings' matches the block: F1, F2, F4, F6 and F8 are the rows with blocking true. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims are supported by evidence in Variant 1 | Every finding F1 to F12 carries a plan, spec or code line; F2 states its basis: 'From knowledge of git, not run'. | MET | Claims are supported by evidence in Variant 2 | Each finding cites plan lines and gives the reasoning, for example F6: line 27 'permits only two named test files, while line 82 requires five'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Section ordering is logical in Variant 1 | The verdict and the definition of 'Direction' come first, then findings in falling grade order, then what was checked, then the findings block. | MET | Section ordering is logical in Variant 2 | Verdict, then the documents reviewed, then findings F1 to F8, then the rejected earlier finding, then what was checked, then the block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Hierarchy depth is consistent in Variant 1 | Two sections at the same level, 'Assessment' and 'Findings block', with no orphaned subsection. | MET | Hierarchy depth is consistent in Variant 2 | Two sections at the same level, 'Assessment' and 'Findings block', with no orphaned subsection. |
| STR-3 | Clear separation of concerns between sections | MET | Concerns are separated between sections in Variant 1 | 'Assessment' holds the readable findings; 'Findings block' holds the machine-readable form of the same ids. | MET | Concerns are separated between sections in Variant 2 | The 'Missing remote reference' paragraph keeps a rejected finding apart from the eight accepted ones. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids are present in Variant 1 | Ids F1 to F12 link the Assessment to the block, and each line gives cross-references such as 'plan:106'. | MET | Navigation aids are present in Variant 2 | Ids F1 to F8 link prose to block, and the opening says 'Line references below refer to those files'. |
| STR-5 | Follows conventions of the artifact type | MET | Conventions of the artifact type are followed in Variant 1 | It has the exact heading 'Findings block', a findings-v2 block of JSON lines with claims under 300 characters, and a closing reviewer_model_self_report line. | MET | Conventions of the artifact type are followed in Variant 2 | It has the exact heading 'Findings block', a findings-v2 block of JSON lines with claims under 300 characters, and a reviewer_model_self_report line. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Language is unambiguous in Variant 1 | 'the plan should not run as written'; a search for the listed vague words found none in the Assessment. | MET | Language is unambiguous in Variant 2 | 'Verdict: FAIL.'; a search for the listed vague words found none in the Assessment. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Content is concrete rather than abstract in Variant 1 | F2 names the exact command 'git merge --ff-only' at plan:106 and the missing option '--no-overwrite-ignore'. | MET | Content is concrete rather than abstract in Variant 2 | F8 names the plan line, the call, the two checks that miss it (lines 58 and 64) and the existing code to copy. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose in Variant 1 | 'Assessment' opens with 'Verdict:'; 'Findings block' is only the structured list. | MET | Each section has a clear purpose in Variant 2 | Every finding paragraph opens with a bold one-sentence summary, for example 'The guide test selects nothing (F5).' |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Terms are not defined on first use in Variant 1 | F9 to F11 use 'T1-F8', 'T1-F9' and 'T1-F10' with no explanation, and F10 is only 'agree with T1-F9 (source.md:7)'. | MET | Terms are defined on first use in Variant 2 | F8: 'the index, Git's staging record'; F1: 'the first earlier finding (T1-F1)'. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Decision points are clearly identified in Variant 1 | The criterion asks for next steps or decision points. The verdict line and the 'blocking (decision)' marks identify the decision points, so it is met, although corrections are missing from F5, F6, F7, F9 and F12 (counted under RISK-2). | MET | Next steps are clearly identified in Variant 2 | F3 'Specify a check', F6 claim 'Resolve the restriction', F7 'Record this conditional requirement', F8 'Require suppression'. |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Three risks with probability and impact are not given in Variant 1 | No evidence found: searched F1 to F12; grades give impact, but no finding assesses how likely the event is. | NOT MET | Three risks with probability and impact are not given in Variant 2 | No evidence found: searched F1 to F8; impact is explained, but likelihood is not assessed. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | A mitigation for each risk is not given in Variant 1 | F2 and F4 name a safeguard, but F5 (unreported refusal) and F7 (no caller) name none. | MET | A mitigation for each risk is given in Variant 2 | F1 identify the dependency, F2 separate building from activation, F3 specify the check, F4 handle and test the refusal, F5 check manually, F6 resolve the restriction, F7 record it, F8 suppress and verify. |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | Failure modes with recovery procedures are not covered in Variant 1 | F4 and F5 name failure modes, but no finding says how to recover a checkout after a bad update. | NOT MET | Failure modes with recovery procedures are not covered in Variant 2 | F4 covers a refused update, but no finding gives a recovery step for a checkout left in a bad state. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | External dependencies and their failure are considered in Variant 1 | F4: 'nothing protects the running scheduled jobs'; the F7 claim covers the missing call from the Coder script. | MET | External dependencies and their failure are considered in Variant 2 | F1 covers the caller held in another repository, and 'Missing remote reference' covers an absent remote branch. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | A validation mechanism for risk detection is included in Variant 1 | F4: 'then checking that superclaude still starts'. | MET | A validation mechanism for risk detection is included in Variant 2 | F8 asks for 'an index-preservation check'. |
| Subtotal |  | 2/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Boundary conditions for collections are addressed in Variant 1 | F12 covers the empty set: 'filtered test run selects nothing'. | MET | Boundary conditions for collections are addressed in Variant 2 | F5 covers the empty set: 'The guide-test selector matches no existing tests'. |
| INV-2 | Handles state variable interactions across component boundaries | MET | State interactions across components are handled in Variant 1 | The F5 claim traces 'state fast-forward-possible and dirty false' against a refusal by git. | MET | State interactions across components are handled in Variant 2 | F4 traces the untracked-file blind spot at plan line 56 into the update path at line 106. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Guard condition gaps are identified in Variant 1 | F2: 'the dirty check (plan:56) cannot see ignored files'. | MET | Guard condition gaps are identified in Variant 2 | F8: the checks at lines 58 and 64 'can pass while this promise is broken'. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Count divergence is not covered in Variant 1 | No evidence found: searched F1 to F12 for off-by-one, range or behind and ahead count checks. | NOT MET | Count divergence is not covered in Variant 2 | No evidence found: F6 compares two allowed test files with five required ones, which is a scope conflict, not a counting or range check. |
| INV-5 | Considers interaction effects when features or components combine | MET | Interaction effects are considered in Variant 1 | F4 considers an update running at the same time as jobs that use the same checkout. | MET | Interaction effects are considered in Variant 2 | F8 considers how the status call affects the promise that the index never changes. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 23 | 30 | 0.76666666666666672 | 1 | 0.8833333333333333 |
| variant-2-original | 25 | 30 | 0.83333333333333337 | 0.89090909090909087 | 0.86212121212121207 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 4/5 | true |
| variant-2-original | 4/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2-original
<!-- END VALIDATED SCORING -->

**Scoring record validation**: `validate_scoring.py scoring-record.json --candidates candidate-inputs.json --render-report` exited 0. The final check with `--report base-selection.md` writes its result to `validated-scoring.json` in this folder.

## Position-Bias Mitigation

One evaluator made both passes, in input order and then in reverse order. The passes are therefore not independent judges; they reduce order effects only.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| CLR-5 | variant-1-original | NOT MET | MET | DISAGREE | MET |
| CORR-1 | variant-2-original | MET | NOT MET | DISAGREE | NOT MET |
| all other 58 criterion and variant pairs | both | same | same | AGREE | as agreed |

Disagreements re-evaluated: 2
Final verdicts changed from pass 1: 2

## Margin and Tiebreaker Analysis

- **Margin**: 2.12% in favour of Variant 1 before the tiebreaker, below the 5% threshold.
- **Tiebreaker applied**: Yes, level 1 (debate performance).
- **Debate performance**: Variant 2 won 8 of 11 points, Variant 1 won 0, and 3 were ties. Variant 2 is selected. Levels 2 and 3 were not needed.
- **Limit of this tiebreaker**: the 11 debated points do not include the unique contributions. Variant 1's three undisputed blocking findings (U-001 to U-003) therefore earn it nothing here. The tiebreaker chooses the better frame for the merged card, not the card with the more serious findings.

## Selection Rationale

Variant 1 has the slightly higher score because it covers all of the coordinator's direction. Variant 2 wins under the tiebreaker rule because, on every contested point, both advocates ended up preferring its finding or its grade. It is also the better text to build on: it gives a reason for each grade, names a correction for each finding, explains its terms, and keeps rejected findings apart from accepted ones. Variant 1's extra findings are self-contained and can be added without rewriting the base.

## Strengths to Preserve from Base

1. The reason given with each grade, and the explicit agreement or disagreement with each earlier finding.
2. F1: the coverage overclaim, blocking, with the remedy of naming the separate caller.
3. F8: the status call can write Git's index, with the existing suppression in `src/superclaude/cli/sweep/probes.py:450-468` as the pattern to copy.
4. F6: the two-file test limit against the five-file check (only this card found it; its grade drops to medium).
5. The reasoned rejection of the earlier "missing remote reference" finding.

## Strengths to Incorporate from Non-Base Variants

1. From Variant 1, F2: a fast-forward overwrites ignored local files by default (data loss).
2. From Variant 1, F3: "only when nothing is modified" blocks every update on the real checkout.
3. From Variant 1, F4: no lock holding and no start check around an update.
4. From Variant 1, F8: the one-day wait before a merge commit.
5. From Variant 1, F9: the refusal option has no name and no test.
6. From Variant 1, F10 and F11: two notes on the unexplained route and on criteria with no named check.
7. From Variant 1, the "Checked and correct" list of verified plan references.
