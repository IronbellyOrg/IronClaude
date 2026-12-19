# Base Selection Report

## Quantitative Scoring (50% weight)

Counting rules (fixed before scoring, so a rerun gives the same numbers):
- requirement_coverage: the source requirement ids are the brief's finding ids F-1, F-2, F-3, F-4, F-5, F-6, N-1, N-2 (brief lines 6 to 14). A variant covers an id when it names it.
- internal_consistency: claims are the findings-table rows plus the bullets or rows of the positive-coverage section and the summary. A contradiction is a statement inside the variant's own prose or table that another of its statements denies. The `findings-v2` severity word (MAJOR, MINOR) is that schema's own scale and is not counted against the table grade.
- specificity_ratio: units are findings rows plus positive-coverage bullets or rows; a unit is concrete when it names a file:line, a line number or a literal identifier.
- dependency_completeness: internal references are finding numbers used inside the card (for example "finding 7") and the match of the findings table to the `findings-v2` block ids.
- section_coverage: H2 headings.

| Metric | Weight | Variant 1 (sonnet:analyzer) | Variant 2 (haiku:qa) |
|--------|--------|-------------------|-------------------|
| requirement_coverage | 0.30 | 0.875 (7 of 8: names F-1 to F-5, N-1, N-2 in "Findings coverage"; F-6 not named) | 1.000 (8 of 8: the task-by-task table names F-1 to F-6, N-1, N-2) |
| internal_consistency | 0.25 | 0.952 (1 of 21: the verdict text says "one group of Notes" while the table has two Note rows, F7 and F8) | 0.714 (6 of 21: each of the six rows says "Blocking (Decision)" or "Blocking (Missing)" in its text and "MEDIUM" in its own Severity column, and the Category column says "Drift" for all six) |
| specificity_ratio | 0.15 | 0.864 (19 of 22; vague: "The test files and Makefile targets ... exist", "The result stub is present", "There is no plugin mirror", none of which names a path or line) | 0.913 (21 of 23; vague: the "I verified the existing source and test files" paragraph and the "No commands or tests were run" line) |
| dependency_completeness | 0.15 | 1.000 (table rows 1 to 8 match block ids F1 to F8; "finding 7" resolves) | 1.000 (table rows F1 to F6 match block ids F1 to F6) |
| section_coverage | 0.15 | 1.000 (4 H2: Verdict, Findings, Checked and found true, Findings block) | 1.000 (4 H2: Findings, Task-by-task coverage, Adherence summary, Findings block) |
| **quant_score** | | **0.930** | **0.916** |

Computation: V1 = 0.30 x 0.875 + 0.25 x 0.952 + 0.15 x 0.864 + 0.15 x 1.000 + 0.15 x 1.000 = 0.2625 + 0.2381 + 0.1296 + 0.1500 + 0.1500 = 0.9302. V2 = 0.30 x 1.000 + 0.25 x 0.714 + 0.15 x 0.913 + 0.15 + 0.15 = 0.3000 + 0.1786 + 0.1370 + 0.1500 + 0.1500 = 0.9156.

## Qualitative Scoring (50% weight): Additive Binary Rubric

Subject of the rubric: each card as a review of the plan against the brief. Evidence is the card text plus the orchestrator's re-reads recorded in `diff-analysis.md` and `debate-transcript.md`. MET needs a citation; otherwise NOT MET.

### Completeness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Covers all explicit requirements | NOT MET | Never checks brief line 3 (push, no pull request) or line 17 (result-file contents); conceded in Round 1 | MET | Task-by-task table covers F-1 to F-6, N-1, N-2; F4 and F6 cover brief lines 3 and 17 |
| Addresses edge cases/failures | MET | F2 names the `KeyError` of "second field missing" (`test_data_files.py:328`) | MET | F2: "The old 'second field missing' case will also raise a missing-key error" |
| Includes dependencies/prerequisites | MET | F2: "Task 3 depends only on Task 1 ... Only Task 4 fixes `SECOND_FIELDS`" | MET | F2: "Task 4, which depends on Task 3, is where those expectations ... are repaired" |
| Defines success/completion criteria | MET | Verdict FAIL with the two Blocking checks named; "Checked and found true" list | MET | Verdict FAIL; adherence summary (14 units, 3 adherent) |
| Specifies out-of-scope items | MET | "Not checked: whether the 429 and failed-read stubs of Task 5 can be built" | MET | "No commands or tests were run ... remote branch or pull-request state remain unverified" |
| **Subtotal** | **4/5** | | **5/5** | |

### Correctness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| No factual errors | NOT MET | F7 says line 168 is the `KINDS` check; `test_data_files.py:168` is the `KIND_COUNTS` loop; cites `inputs.py:240`, `:252` for entries at `:61`, `:73` | NOT MET | "The complete units are the read-contract restoration ..." is false (`inputs.py:61` against `:73`, conceded in Round 2) |
| Technical approaches feasible | MET | F5's "must be scoped per file" is a workable rule; F6 names the missing snapshot | MET | Each fix (restrict the check, reorder, make verification consistent) is workable |
| Terminology consistent | MET | One grade scale (Blocking, Medium, Note) | NOT MET | "Drift", "Blocking (Decision)" and "MEDIUM" on one row |
| No internal contradictions | MET | Only "one group of Notes" against two Note rows (IC 0.952) | NOT MET | Each row's text grade contradicts its Severity column (IC 0.714) |
| Claims supported by evidence | MET | Every finding row cites file:line | MET | Every finding row cites file:line |
| **Subtotal** | **4/5** | | **3/5** | |

### Structure (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Logical section ordering | MET | Verdict, findings, checks, block | MET | Findings, coverage, summary, block |
| Consistent hierarchy depth | MET | Four H2, no orphan H3 | MET | H1 then four H2 |
| Clear separation of concerns | MET | Defects and confirmations in separate sections | MET | Defects, coverage and counts in separate sections |
| Navigation aids | MET | "finding 7" cross-reference; row numbers match block ids | MET | Coverage table names the source finding of each task |
| Follows artifact-type conventions | MET | Findings table, `findings-v2` block, self-report line | MET | Same three parts |
| **Subtotal** | **5/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Unambiguous language | MET | Each row states one defect and one grade | NOT MET | The intended grade of each row cannot be told (three labels) |
| Concrete rather than abstract | MET | Names codes, lines, tests | MET | Names tasks, lines, files |
| Each section has a clear purpose | MET | Section titles say what they hold | MET | Section titles say what they hold |
| Terms defined on first use | NOT MET | `SECOND_FIELDS`, `note_in_s9`, "S9" used without a plain-words gloss | MET | Plain-words paraphrases ("the two final-step note flags", "the invalid-state message") |
| Actionable next steps | NOT MET | Most rows give no fix wording (F1, F2, F3, F4) | MET | Every row ends with a fix |
| **Subtotal** | **3/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| At least 3 risks with probability and impact | NOT MET | Impact given for F1 (review gates stop the run), no probability anywhere | NOT MET | No probability given |
| Mitigation for each risk | NOT MET | No fix for F1 to F4 | MET | A fix on each of F1 to F6 |
| Failure modes and recovery | MET | F1: three attempts then the run stops (plan line 27) | MET | F5: "The builder cannot obey both"; F2: missing-key error |
| External dependencies and their failure | MET | Planning worktree copy checked ("at most 127" at lines 67, 193, 216, 1249) | MET | Remote branch and pull-request state named as unverified; F4 push |
| Monitoring or validation mechanism | MET | "Checked and found true" list with file:line | MET | Task-by-task coverage table |
| **Subtotal** | **3/5** | | **4/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Collection boundaries | MET | F4: a dict literal cannot hold a repeated key; F7: "all 32 codes" goes stale when a code is added | NOT MET | No collection-boundary point |
| State interactions across components | MET | F2: data state after Task 1 against the test's expectations | MET | F2: same |
| Guard condition gaps | MET | F5: unscoped "False key" check; F3: a check the driver cannot trip | MET | F5: an instruction that forbids its own acceptance command |
| Count divergence | MET | F7: "fix the two failing cases" when one fails | NOT MET | None |
| Interaction effects | MET | F5: Task 6's "not read" sentence can trip Task 7's check | MET | F2: Task 1 interacts with Task 3's passing run |
| **Subtotal** | **5/5** | | **3/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness | 4/5 | 5/5 |
| Correctness | 4/5 | 3/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 3/5 | 3/5 |
| Risk Coverage | 3/5 | 4/5 |
| Invariant & Edge Case Coverage | 5/5 | 3/5 |
| **qual_score** | **24/30 = 0.800** | **23/30 = 0.767** |

### Edge Case Floor Check

| Variant | Invariant & Edge Case score | Eligible as base |
|---|---|---|
| Variant 1 | 5/5 | yes |
| Variant 2 | 3/5 | yes |

## Position-Bias Mitigation

Pass 1 evaluated Variant 1 then Variant 2; pass 2 evaluated Variant 2 then Variant 1. Both passes were run by the orchestrator in one context (a limitation: the passes are not independent evaluators). Rows where the passes disagreed:

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Correctness: no factual errors | V2 | NOT MET | MET (each of its six finding claims holds on re-read) | DISAGREE | NOT MET: the adherence summary is also a claim of the card, and it is false |
| Completeness: covers all explicit requirements | V1 | NOT MET | MET (all seven fixable findings of the brief are mapped) | DISAGREE | NOT MET: brief lines 3 and 17 are explicit and unexamined |
| Risk: external dependencies | V1 | MET | NOT MET (the planning worktree is part of the task, not an outside dependency) | DISAGREE | MET: it is another checkout outside this worktree, and V1 checked its state |

Disagreements re-evaluated: 3. Final verdicts changed from either pass: 0 (each final matches pass 1).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| 1 (sonnet:analyzer) | 0.465 | 0.400 | **0.865** | 10 points won |
| 2 (haiku:qa) | 0.458 | 0.383 | **0.841** | 6 points won |

**Margin**: 0.024 (2.4 points), below the 5% threshold.
**Tiebreaker applied**: Yes, level 1 (debate performance). Points won in the final scoring matrix: Variant 1 wins S-002, S-003, S-005, C-001, C-003, C-004, C-006, X-002, X-003, X-004 (10); Variant 2 wins S-004, C-002, C-005, C-008, X-001, X-005 (6); S-001 is Equal and C-007 is unresolved. 10 against 6 is outside 5%, so level 1 decides.

## Selected Base: Variant 1 (sonnet:analyzer)

### Selection Rationale
Variant 1 scores higher on both layers and wins the debate tiebreaker. Its advantage is in the dimensions the focus areas name: correctness of the plan's prescribed checks (C-006: three defects in Tasks 3, 5 and 7 that Variant 2 marked covered) and deviation classification (it is the only card that finds Task 8's unordered reword). Its weaknesses are wrong line cites inside the card and no look at the brief's process rules; both are repaired from Variant 2 and from the orchestrator's re-reads in the merge.

### Strengths to Preserve from Base
1. The two shared Blocking findings with the fuller evidence (`refs/errors.md:31`, `:32` for Task 2; the `KeyError` mechanism for Task 3).
2. The test-soundness findings F3, F4, F5 and the "before the copy" gap of F6.
3. One grading scale, and the "Checked and found true" census as the record of what was verified.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2 F4: no task commits or pushes the branch (brief line 3).
2. From Variant 2 F6: Task 11's final acceptance does not check brief line 17's result-file contents, the size-number rule, the protected files or the no-pull-request rule.
3. From Variant 2 F5 and the debate: the Blocking grade of the Task 10 contradiction.
4. From Variant 2 F3, narrowed in the debate: the residual Note on how plan line 24 handles brief line 14.
5. From Variant 2's Round 2 (new evidence): K14, Task 8's grep that also matches page line 163 and copy line 165.
6. From Variant 2's citation accuracy: correct lines replace the base's wrong ones (`inputs.py:61`, `:73`; `test_data_files.py:164-167`).
