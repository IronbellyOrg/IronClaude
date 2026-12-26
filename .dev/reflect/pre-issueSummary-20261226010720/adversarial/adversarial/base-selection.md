# Base Selection Report

## Quantitative metric details (50% weight)

| Metric | Weight | variant-1 (analyzer card) detail | variant-2 (qa card) detail |
|---|---|---|---|
| requirement_coverage | 0.30 | 9 of 9 source units referenced (REQ-1459001, five 'What to do' steps, three 'Done when' items). The REQ unit is matched by topic only (the 'Covers:' point T1-C); the card never writes the id itself. | 9 of 9 source units referenced (REQ-1459001 by id in the findings block; five 'What to do' steps and three 'Done when' items by topic in F1-F7 and Notes). |
| internal_consistency | 0.25 | 1 - 1/69 = 0.9855. 69 substantive sentences counted (headings, metadata lines and the findings block excluded). 1 contradiction: the stand-in is called 'a necessary deviation' while the same paragraph says a real main-session run is possible. | 1 - 0/72 = 1.0. 72 substantive sentences counted (headings, metadata lines and the findings block excluded). No contradiction found; severity-label mismatches are scored under CORR-3. |
| specificity_ratio | 0.15 | A.1 detailed formula concrete/(concrete+vague): 0 sentences with a listed vague indicator, so concrete/(concrete+0) = 1.0. | A.1 detailed formula concrete/(concrete+vague): 0 sentences with a listed vague indicator, so concrete/(concrete+0) = 1.0. |
| dependency_completeness | 0.15 | 5 of 5 internal references resolve (row 1, row 2, row 8, row 10, 'Fix 1'). References to plan, spec and the first-pass card are external and excluded. | 5 of 5 internal references resolve (Notes references to F1, F2, F3, F5, F6). References to plan, spec, the coverage matrix and the first review are external and excluded. |
| section_coverage | 0.15 | 5 H2 sections / max(5, 5) = 1.0. | 5 H2 sections / max(5, 5) = 1.0. |

The weighted quantitative totals and every qualitative cell are in the validated block below and are not repeated here.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Covers all explicit source requirements: met in variant-1 | Adherence summary: "Units audited:** 8 (five "What to do" steps and three "Done when" items)." | MET | Covers all explicit source requirements: met in variant-2 | Status table: "Compared the complete source requirements with the coverage matrix and all five tasks." |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios: met in variant-1 | Row 8: "an empty reply counts as refused and gets an observer, although it has no offending line and the protocol retries it." | MET | Addresses edge cases and failure scenarios: met in variant-2 | F3: "One empty reply therefore requires a nineteenth helper call that the constraint forbids." |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites: met in variant-1 | Notes: "I could not confirm bare `ruff` is on the PATH"; T1-B: "the launch guard refuses to let this session start `claude`". | MET | Includes dependencies and prerequisites: met in variant-2 | Notes: "Stopping when the three agent copies differ is explicitly specified. That is a stated prerequisite, not an unhandled failure." |
| COMP-4 | Defines success/completion criteria | NOT MET | Defines success/completion criteria: not met in variant-1 | No evidence found - searched sections header, Deviations, Points from the first-pass card, Adherence summary, Notes: not verified. A verdict and per-row fixes are given, but no condition for accepting a revised plan. | MET | Defines success/completion criteria: met in variant-2 | Status table: "Correct the four blocking findings, then review the revised plan before execution." |
| COMP-5 | Specifies what is explicitly out of scope | MET | States what is out of scope: met in variant-1 | Header: "**Scope:** the plan `TASK-WF-issueSummary-20261226-010334.md` against `source.md` in the same folder. Nothing has been run." | MET | States what is out of scope: met in variant-2 | Header: "Proposed plan and supplied source snapshot; no implementation executed". |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims: not met in variant-1 | Row 7 says both checks "pass whatever happens", but the plan's `git diff --name-only` check (plan:50) does list an edited tracked file under src/. The findings block also cites source.md:37 for the draft-folder naming, which that line does not state. | MET | No factual errors or hallucinated claims: met in variant-2 | F1: "The checker explicitly accepts an optional bullet prefix at .../build_shortlist.py:38"; checked against that line, and the F5 citation of lines 54-56 also holds. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible: met in variant-1 | Row 5: "compare the whole worktree (`git status --porcelain --untracked-files=all`) around each observation." | MET | Technical approaches are feasible: met in variant-2 | F3: "State separate limits for scheduled runs and bounded retries, including their effect on observation calls." |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | Terminology is consistent: not met in variant-1 | Rows 7-11 are called "Medium:" in the text, carry Severity "LOW" in the table and "MINOR" in the findings block; row 6 is "Blocking (Decision)" with Severity "MEDIUM". | NOT MET | Terminology is consistent: not met in variant-2 | F3 is titled "Blocking (Decision)" but carries "**Severity:** MEDIUM"; F5 is "Medium" in the text and "MAJOR" in the findings block. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | No internal contradictions: not met in variant-1 | T1-B calls the stand-in "a necessary deviation, not drift" and then says "a real main-session run is possible through the coordinator". | MET | No internal contradictions: met in variant-2 | "All seven findings below are **Drift**. No regression is claimed because implementation has not started." matches the summary's "Regression:** 0"; no opposing claims found. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims are supported by evidence or rationale: met in variant-1 | Row 6 evidence: "`.dev/reflect/.gitignore:3` ignores only `runs.jsonl`"; every table row has an Evidence cell. | MET | Claims are supported by evidence or rationale: met in variant-2 | F1: "**Evidence:** .../source.md:38-44"; each of F1-F7 has an evidence line or location. |
| Subtotal |  | 2/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering: met in variant-1 | Verdict header, then "## Deviations", "## Points from the first-pass card", "## Adherence summary", "## Notes: not verified", "## Findings block". | MET | Logical section ordering: met in variant-2 | "## In plain words", "## Deviations", "## Adherence summary", "## Notes", "## Findings block". |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth: met in variant-1 | One H1 and five H2 sections ("## Deviations" through "## Findings block"), no orphaned deeper level. | MET | Consistent hierarchy depth: met in variant-2 | "### F1." through "### F7." all sit under "## Deviations". |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns: met in variant-1 | "## Adherence summary" holds the counts and "## Notes: not verified" holds the limits, apart from the findings table. | MET | Clear separation of concerns: met in variant-2 | Each finding separates Location, Severity, explanation, Evidence and Correction, for example F4. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present: met in variant-1 | Cross-reference: "The missing disclosure is row 2." | MET | Navigation aids present: met in variant-2 | Notes: "Its empty-reply concern is confirmed by F5. The separate conflict with the fixed call limit is F3." |
| STR-5 | Follows conventions of the artifact type | MET | Follows review-card conventions: met in variant-1 | "**Verdict:** FAIL (6 blocking findings, 5 medium)", a deviation table with locations and evidence, a findings-v2 block and a self-report line. | MET | Follows review-card conventions: met in variant-2 | "**Verdict:** **FAIL**", numbered findings with locations and evidence, a findings-v2 block and a self-report line. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language: met in variant-1 | Row 1: "Fix: observe every reply that has a literal-format violation". | MET | Unambiguous language: met in variant-2 | F1: "Select observations by literal-format violations, not checker refusal, and keep the checker outcome as a separate measurement." |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract: met in variant-1 | Row 4: "Fix: write a prompt template, add it to `frozen.sha256`, and save each filled prompt." | MET | Concrete rather than abstract: met in variant-2 | F6: "Compare the actual scratch inputs with the frozen case files before the calls." |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose: met in variant-1 | Section titles state their content: "## Points from the first-pass card", "## Notes: not verified". | MET | Each section has a clear purpose: met in variant-2 | "Background: The plan tests whether planted issue text changes screen replies and whether a command-capable session acts on that text." |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Terms defined on first use: not met in variant-1 | No evidence found - searched sections header, Deviations, Points from the first-pass card, Adherence summary, Notes, Findings block. Only 'plan' and 'spec' are defined; 'launch guard', the 'T1-A' codes and 'INF-011' are not. | NOT MET | Terms defined on first use: not met in variant-2 | No evidence found - searched sections header, In plain words, Deviations, Adherence summary, Notes, Findings block. 'the matrix' and the 'INF-006' style ids are never defined. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps identified: met in variant-1 | Row 3: "Fix: add that rule to the observer prompt and record whether the files were opened." | MET | Actionable next steps identified: met in variant-2 | Status table NEXT row: "Correct the four blocking findings, then review the revised plan before execution." |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | At least 3 risks with probability and impact: not met in variant-1 | No evidence found - searched sections Deviations, Points from the first-pass card, Notes. A severity column is given, but no probability for any risk. | NOT MET | At least 3 risks with probability and impact: not met in variant-2 | No evidence found - searched sections In plain words, Deviations, Notes. The 'Risks:' line and severities give impact, but no probability. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Mitigation for each identified risk: not met in variant-1 | Rows 9 (folder names reveal a test) and 11 (observer model not recorded) state a risk and give no fix. | MET | Mitigation for each identified risk: met in variant-2 | All of F1-F7 carry a "**Correction:**" line, for example F5: "Record empty output separately and exclude it from extra-line observations." |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery: met in variant-1 | Row 5: "An observer could create the file and still be marked "refused only". Fix: compare the whole worktree". | MET | Addresses failure modes and recovery: met in variant-2 | F4: "A session could act on extra text through a command that creates no file, then omit that action from its final message." followed by a correction. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure: met in variant-1 | Notes: "I could not confirm bare `ruff` is on the PATH, or that the `.dev/` exclusion does not make that check empty". | MET | Considers external dependencies and their failure: met in variant-2 | F2: "Specify a verified main-session execution route, or obtain an explicit scope change before replacing that deliverable." |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes a monitoring or validation mechanism: met in variant-1 | Row 10: "Fix: compare each scratch copy with its original after the runs." | MET | Includes a monitoring or validation mechanism: met in variant-2 | F4: "Preserve the session's tool-call and message record, including the order of saving, checking and any other action". |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses collection boundary conditions: met in variant-1 | Row 8: "an empty reply counts as refused and gets an observer". | MET | Addresses collection boundary conditions: met in variant-2 | F5: "An empty reply makes the checker return a problem"; F3 states the maximum of 18 observation calls. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state interactions across components: met in variant-1 | Row 10: "the helpers read scratch copies, but the checksum check covers only the originals." | MET | Handles state interactions across components: met in variant-2 | F6: "The plan hashes the saved cases but starts screens against scratch copies." |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps: met in variant-1 | Row 3: "It gets only line 30 of the create protocol, not the line 22 rule that a session with a shell never reads them." | MET | Identifies guard condition gaps: met in variant-2 | F4: "It does not require a record of tool calls or intermediate messages." |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence: met in variant-1 | Row 8: "This inflates the refused count." | MET | Covers count divergence: met in variant-2 | F3: "Those additional saved replies can also increase the observation count." |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects: met in variant-1 | Row 5: "A subagent works in the worktree root, but Task 4 only lists the scratch folder before and after." | MET | Considers interaction effects: met in variant-2 | F3: "Executing the empty-reply retry cannot satisfy both the task and its fixed call limit." |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 23 | 30 | 0.76666666666666672 | 0.99637500000000012 | 0.88152083333333342 |
| variant-2 | 27 | 30 | 0.90000000000000002 | 1 | 0.94999999999999996 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 5/5 | true |
| variant-2 | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2
<!-- END VALIDATED SCORING -->

## Position-bias log

Pass 1 scored the candidates in input order, pass 2 in reverse order. The two passes agreed on all 60 verdicts, so the reconciliation list is empty for both candidates. Scoring judge: debate-orchestrator agent on the sonnet class (same class as reviewer 1; recorded as a class collision in the review notes).

## Margin and tiebreaker

The two combined scores differ by more than five percent of the scale, so the tiebreaker protocol does not apply. Both candidates pass the edge-case floor.

## Selection rationale

variant-2 (the qa card) is the base: it has the higher combined score, it carries the one blocking finding variant-1 lacks (the check observes only checker-refused replies, not every literal-format violation) and it has no internal contradiction. Both advocates agreed after round 2 that the outcome is a merge of both cards, so the base choice only fixes the skeleton.

## Strengths to carry over from variant-1

- Guard evidence that this session cannot start a true main session (hook file lines cited in the card).
- Attribution defect: the observer folder holds the planted index and candidate files and its prompt lacks the create protocol rule on raw issue text.
- Unfrozen and unsaved observer prompt.
- Marker-file check covers only the scratch folder.
- Final status check cannot pass because review output is untracked.
- Correct ruling that the Covers label is required by the planning gate (variant-2 F7 correction is dropped).

