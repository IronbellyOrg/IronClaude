# Diff Analysis: reviewer-card Comparison

## Metadata
- Generated: 2026-12-26T01:52:00Z
- Variants compared: 2
- Total differences found: 17
- Categories: structural (3), content (3), contradictions (1), unique (9), shared assumptions (1)
- Variant 1: `variant-1-original.md`, copy of `reviewer-cards/reviewer-1-card.yaml` (persona analyzer, 6 findings F1 to F6)
- Variant 2: `variant-2-original.md`, copy of `reviewer-cards/reviewer-2-card.yaml` (persona qa, 1 finding F1)
- Focus areas: correctness, coverage, deviation-classification
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md` reviewed against `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md`. This plan replaces an earlier one; `source.md` lines 87 to 105 list the findings of the earlier review.
- Blind calibration (confidence-calibrator, attached for weighting): Variant 1 card 0.81; per finding F1 0.76, F2 0.74, F3 0.57, F4 0.85, F5 0.70, F6 0.60. Variant 2 card 0.63; per finding F1 0.65.
- Taxonomy level of each point (L1 surface, L2 structural, L3 state mechanics): S-001 L1, S-002 L1, S-003 L2, C-001 L2, C-002 L1, C-003 L2, X-001 L2, U-001 L3 (a guard: the line-keyed audit test), U-002 L3 (a boundary: which branches the warning checks), U-003 L1, U-004 L1, U-005 L1, U-006 L2, U-007 L2, U-008 L2, U-009 L2, A-001 L3 (a precondition).

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Header and presentation (formatting) | Verdict sentence, a status table, one findings table (grade, finding, evidence), then two prose lists | A title, bold field lines (persona, grounding root, verdict, total), an "In plain words" section, a status table, a "Deviations" table | Low |
| S-002 | Section ordering and wording style | Findings first, then "What I checked and found sound", then "Not checked" | Findings table, a paragraph on the coverage table, "Smallest correction", then "Adherence summary" | Low |
| S-003 | Finding granularity and organization | 6 findings: 1 blocking, 1 medium, 4 notes | 1 finding, blocking in the findings block | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Overall verdict and the blocking set | FAIL with one blocker: the pull request skill task (Task 6) may write a line that an audit test rejects (F1) | FAIL with one blocker: two required pull request statements are given to nobody (F1) | High |
| C-002 | Consistency of the grade inside the card (wording of labels) | F2 is "Medium" in the table and `MAJOR`, `blocking: false` in the block; all other grades agree between table and block | F1 is category "Drift" and severity "MEDIUM" in the table, yet starts "Blocking (Missing)" and is `MAJOR`, `blocking: true`, `missing-requirement` in the block | Medium |
| C-003 | What was confirmed as sound (coverage of the review) | Says the plan addresses the five earlier blocking findings and the medium one; own count of the guide section 498 words; `CLAUDE.md` edits add 19 bytes of 61 available; lists what was not checked | Says all eight numbered requirements and eleven inferred rows are addressed in substance; names no measured value; "No commands or tests were run" | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Completeness of the blocking set | After checking the plan against "the coordinator's decisions", the only blocker is the audit test risk in Task 6; it names no missing pull request statement | After checking "relevant existing tests", the only blocker is the two missing pull request statements; it names no test risk | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | Variant 1 | F1 (blocking): Task 6's new skill line must read a pull request's branch; a `gh pr view` there fails the line-keyed write-verb audit of `tests/skills/test_worker_contract.py` (3282-3285, 3339-3346, 5326-5327), which Task 6 does not run and for which no task adds a table row | High |
| U-002 | Variant 1 | F2 (medium): the warning checks every pull request's source branch; the release script opens pull requests from the staging or release branch (`release.sh` 553-561, 648-649), which the allowed-name list does not hold, so each would print a false naming warning | Medium |
| U-003 | Variant 1 | F3 (note): the launch prompt paragraph says the branch "keeps the name it was created with" but only forbids renaming a pushed branch (plan line 163) | Low |
| U-004 | Variant 1 | F4 (note): the worker contract section runs from line 311 to 321, not 316 (plan line 207) | Low |
| U-005 | Variant 1 | F5 (note): line 255 of the release procedure is inside a command block; the plan does not say the new sentence goes outside it (plan line 185) | Low |
| U-006 | Variant 1 | F6 (note): the goal says every other instruction file drops the old prefixes, but `src/superclaude/templates/documents/readme_template.md` line 418 still shows `feature/your-feature`; the issue does not list that file | Low |
| U-007 | Variant 2 | F1 (blocking in the block): the plan assigns to nobody the two pull request statements that `.dev/issues/1418/decisions.md` lines 17 and 18 require (nothing here creates an `auto/upstream/...` branch; the documentation-index edit is outside the issue's file list); plan lines 29 and 30 summarize the decisions and say only that follow-ups go into the pull request text | High |
| U-008 | Variant 1 | Measured confirmations: 498 words, 19 bytes, no test depends on the removed sentences, the new examples do not trip the test that bans typed branch names | Medium |
| U-009 | Variant 2 | The coverage table of the review brief has no row for the binding decisions of `source.md` line 105 | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | C-001, X-001 (both cards judge the plan by what its tasks and Constraints say) | A duty that the plan states only in its Constraints (lines 17 to 31), not in a task with an acceptance check, is or is not carried out depending on whether the session that builds and submits reads the Constraints and `.dev/issues/1418/decisions.md`. Variant 2's finding needs "it is not read"; Variant 1's silence needs "it is read". Neither card checks which holds (the submit steps are in `.dev/issues/1418/launch-prompt.md`, the build is `/sc:implement`) | UNSTATED | Yes |
| (not promoted) | C-003 | The five blocking findings of the earlier review are fixed in this plan | STATED (Variant 1: "The plan text addresses the five earlier blocking findings") | No |
| (not promoted) | U-001 | Tests that no task names are not run until a later task names them, so a break shows late, in Task 7 | STATED (Variant 1: "the failure would first appear in Task 7") | No |

### Promoted shared assumptions

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-001 | Duties stated only in the plan's Constraints reach the submitting session | Decides whether U-007 is a missing deliverable (blocking) or a wording gap (medium or note) | UNSTATED, for debate |

## Summary
- Total structural differences: 3
- Total content differences: 3
- Total contradictions: 1
- Total unique contributions: 9
- Total shared assumptions surfaced: 3 (UNSTATED: 1, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-001, X-001 (High); U-001, U-007 (High value)
- Similarity check: the two cards share no finding; far above the 10% threshold, so the debate runs.
