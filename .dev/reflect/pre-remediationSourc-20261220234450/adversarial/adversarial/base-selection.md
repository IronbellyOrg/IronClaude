# Base Selection

## Quantitative Scoring (50% weight)

Computed by `quant_metrics.py` in this folder (deterministic; heuristics are written in its header). Source requirements for RC are the eight acceptance bullets of source.md lines 26-33.

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
| Requirement coverage (RC) | 0.3 | 0.5 | 0.25 |
| Internal consistency (IC) | 0.25 | 1.0 | 0.6667 |
| Specificity ratio (SR) | 0.15 | 1.0 | 1.0 |
| Dependency completeness (DC) | 0.15 | 1.0 | 1.0 |
| Section coverage (SC) | 0.15 | 1.0 | 1.0 |
| **quant_score** | | **0.85** | **0.691667** |

Computation notes: RC matched source.md bullet lines [26, 27, 32, 33] for variant 1 and [32, 33] for variant 2 (a card matches a bullet by citing a covering line range or by repeating 3 consecutive words). IC uses the intra-variant contradictions listed in diff-analysis.md (variant 1: 0 of 5 findings; variant 2: 1 of 3, X-002). SR counted 45 concrete and 0 vague sentences for variant 1, 15 and 0 for variant 2. DC resolved 11 of 11 and 9 of 9 finding references.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input is not met in variant-1 | No evidence found — searched sections Verdict, What I checked, Findings, Findings block. The card verifies line facts, task order and the two Tier 1 findings, but never states or shows that it audited every acceptance bullet, the three Pipeline Hardening blockers (HC1, HC3, HC5) or the follow-up exclusion of the source. | MET | Covers all explicit requirements from source input is met in variant-2 | What I checked: 'I checked all twelve file deliverables, eight acceptance bullets, three hardening requirements, the retained blocked status and the explicit follow-up exclusion.'; Adherence summary: 'Spec units audited: 25'. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in variant-1 | Findings F2: 'A fence line starting `ls-remote` would turn that Task 4 acceptance test red.'; F5: 'The fake `pr view` ... ignores `--json` and `-q` and always prints all of `view.json`.'; What I checked: 'Every test that slices Wave 6 up to `\\n- **Wave 6b` still finds its fragments with the new bullet inside the slice.' | MET | Addresses edge cases and failure scenarios is met in variant-2 | What I checked: 'The planned helper tests include passing cases and rejected inputs. The scenario tests cover both draft protection modes. The local-repository replay requires opposite results before and after applying the fix.' |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in variant-1 | What I checked, Task order: 'the `Depends on:` chain is sound. Task 4 needs Task 2, Task 5 needs Tasks 3 and 4, and Task 7 needs Tasks 1, 3 and 4.' | NOT MET | Includes dependencies and prerequisites is not met in variant-2 | No evidence found — searched sections Verdict, What I checked, Findings, Deviations, Adherence summary, Findings block. The card does not discuss task dependencies or prerequisites. |
| COMP-4 | Defines success/completion criteria | NOT MET | Defines success/completion criteria is not met in variant-1 | No evidence found — searched sections Verdict, What I checked, Findings, Findings block. The card gives a FAIL verdict and per-finding fixes but states no criterion for when the plan would pass review. | NOT MET | Defines success/completion criteria is not met in variant-2 | No evidence found — searched sections Verdict, What I checked, Findings, Deviations, Adherence summary, Findings block. The adherence counts ('Fully covered in plan substance: 23') report status but no criterion for when the plan passes. |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | Specifies what is explicitly out of scope is not met in variant-1 | No evidence found — searched sections Verdict, What I checked, Findings, Findings block. The card never states what its review did not cover. | MET | Specifies what is explicitly out of scope is met in variant-2 | Adherence summary: 'No commands or tests were run, and nothing was written. This review checks the plan, not whether a future implementation or its tests actually pass.'; What I checked: 'No execution diff was supplied.' |
| Subtotal |  | 2/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | No factual errors or hallucinated claims is met in variant-1 | F2 quotes `ALLOWED_PROGRAMS = frozenset({"git", "gh", "uv", "make", "jq"})` at test_conflict_sync_protocol.py line 40 (confirmed on disk, test at 724); F1 cites plan lines 41 and 68 for the test_conflicts_core.py and test_conflict_sync_protocol.py edits (confirmed in the plan); 'Task 7 needs Tasks 1, 3 and 4' matches plan line 102. No claim checked was found false. | MET | No factual errors or hallucinated claims is met in variant-2 | F1: 'The final checks at ...:106-110 require functional tests, not lint or type checks' (confirmed, plan lines 106-110); F2: source file list at 'source.md:11-22' and plan edits at ':41 and :68' (confirmed); 'It also has no changed-file check' (confirmed, no such check in the plan). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in variant-1 | F1: 'The source puts the step 10(d) pins in `test_pr_open_check.py` and `test_static_grep.py`, so Task 4 can move them there.'; F2: 'The fence line must read `git ls-remote origin ...`' — both fixes stay inside the source's listed files and the ALLOWED_PROGRAMS constraint. | NOT MET | [Technical approaches are feasible with stated constraints] is not met in variant-2 | No evidence found — searched sections Findings, Deviations, Adherence summary. The card proposes no technical approach or fix; the sentence pass 2 quoted ('Correcting this changes either the approved scope or the executor's required edits') states a consequence of a finding, not a feasible approach, so it does not satisfy the criterion. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in variant-1 | Findings labels match the YAML fields exactly, e.g. '**F2 (major, not blocking, unpassable check).**' against 'severity: MAJOR / blocking: false / category: unpassable-check'; names such as `pr_open_ok`, `HALT_REASONS` and 'Wave 6 open check' are used the same way throughout. | NOT MET | Terminology used consistently and accurately throughout is not met in variant-2 | No evidence found — searched sections Findings, Deviations, Findings block. Severity and category labels shift: F1/F2 are 'severity: MAJOR' in the findings list but 'MEDIUM' in the Deviations table; F2 is category 'contradiction' in YAML, 'Blocking (Decision)' in Findings and 'Drift' in Deviations. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in variant-1 | Verdict: 'One real contradiction with the source's own acceptance list blocks it (F1).' agrees with F1 'blocking: true' and with F2-F5 all marked 'blocking: false' and described as 'not blocking' in Findings. | NOT MET | [No internal contradictions] is not met in variant-2 | Findings F1 and F2 are written 'Blocking' and carry "blocking":true in the findings block, while the Deviations table rows '\| F1 \| Drift \| ... \| MEDIUM \|' and '\| F2 \| Drift \| ... \| MEDIUM \|' rate the same findings MEDIUM; the card header model claude-haiku-5-5 also disagrees with its closing line 'reviewer_model_self_report: OpenAI ChatGPT'. The count agreement pass 2 cited (25 units, 23 covered, 2 with drift) does not bear on contradictions. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in variant-1 | Every finding cites file and line, e.g. F1: 'The change is limited to the files listed under Files' (`source.md:32`)... Task 2 (plan lines 39-41)...'; F5 cites `tests/pr_submit/test_set_draft_state.py:41-46`. | MET | Claims supported by evidence or rationale within the document is met in variant-2 | Each finding cites absolute file:line, e.g. F1 'The source explicitly requires this at .../source.md:33'; F3 'Its complete row list at .../coverage-matrix.yaml:13-35 contains no entries for retaining the blocked status'. |
| Subtotal |  | 5/5 |  |  | 2/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in variant-1 | Sections run '## Verdict', '## What I checked', '## Findings', '## Findings block': the checks that ground the findings come before the findings, and the machine block repeats them last. | MET | Logical section ordering is met in variant-2 | Sections run '## Verdict', '## What I checked', '## Findings' (with '### Deviations' and '### Adherence summary'), '## Findings block': scope and checks precede findings, which precede the summary and machine block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in variant-1 | card_markdown uses four H2 headings ('## Verdict', '## What I checked', '## Findings', '## Findings block') and no subsection headings, so no subsection is orphaned. | MET | Consistent hierarchy depth is met in variant-2 | Four H2 headings; the two H3 headings '### Deviations' and '### Adherence summary' sit under '## Findings', so no subsection is orphaned. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in variant-1 | '## What I checked' holds only verified facts (bold-labelled per file: '**`fsm.py`:**', '**Fixtures:**', '**Task order:**'), '## Findings' holds only F1-F5, '## Findings block' holds only the findings-v2 JSON lines. | MET | Clear separation of concerns between sections is met in variant-2 | '## What I checked' holds persona, grounding root and audit scope; '## Findings' holds F1-F3; '### Deviations' holds the taxonomy table; '### Adherence summary' holds counts; '## Findings block' holds the JSON lines. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in variant-1 | Cross-references: Verdict 'blocks it (F1)'; F3 'Tier 1's finding 1 holds'; F4 'Tier 1's finding 2 holds'; What I checked 'Tier 1 findings: I confirmed both.' | MET | Navigation aids present is met in variant-2 | Deviations table cross-references the findings: 'Plan acceptance checks, lines 106-110, cited above' and 'Source acceptance, line 33, cited above'; rows keyed by finding id 'F1', 'F2', 'F3'. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in variant-1 | Card has the review-card shape: header fields (reviewer, persona, model, verdict: FAIL), a findings list with id/severity/blocking/category/citations, card_markdown with Verdict and Findings, and a '```findings-v2' block. | MET | Follows conventions of the artifact type is met in variant-2 | Card has header fields (reviewer, persona, model, verdict: FAIL), a findings list with id/severity/blocking/category/citations, card_markdown with Verdict and Findings, a deviation table and a '```findings-v2' block. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in variant-1 | Findings use definite statements: 'Executed as written, the plan fails that acceptance line'; 'The fence line must read `git ls-remote origin ...`'; 'It cannot treat stdout as the bare state word.' No 'should consider', 'might' or 'as appropriate' found. | MET | Unambiguous language is met in variant-2 | Findings state outcomes plainly: 'The executor can therefore complete every stated check without verifying this required acceptance condition.'; 'their usefulness does not authorize expanding the explicit file list.' No 'should consider', 'might' or 'as appropriate' found. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in variant-1 | What I checked: '`_SHA40` is at 634 and `_BAD_BRANCH_NAMES` at 635. `pr_head_ok` ends at 689'; F2: 'requires it to be in `{git, gh, uv, make, jq}` (line 40)'. | MET | Concrete rather than abstract is met in variant-2 | F2: 'The source limits changes to its twelve listed files at .../source.md:11-22 and :32. The plan nevertheless requires editing two additional test files at ...:41 and :68.' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-1 | '## Verdict' opens 'FAIL. The plan's facts are true to the repository...'; '## What I checked' opens 'I read the plan ... and its source ... I then checked these against the repository'; '## Findings' and '## Findings block' each hold one kind of content. | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-2 | '**Audit scope:** The proposed plan, its source requirements and its coverage matrix.'; '**Reviewer persona:** QA, checking whether the planned checks can detect broken behaviour.'; headed sections 'Deviations' and 'Adherence summary' each hold one kind of content. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in variant-1 | No evidence found — searched sections Verdict, What I checked, Findings, Findings block. Terms such as 'Tier 1', 'L3', 'HALT_REASONS', 'AUDIT_ROOTS', 'REQ-1153001' and 'Branch B' are used without definition. | NOT MET | Acronyms and domain terms defined on first use is not met in variant-2 | No evidence found — searched sections Verdict, What I checked, Findings, Deviations, Adherence summary. 'QA' is glossed, but 'Drift', 'Spec units', 'Authorized expansion', 'Necessary deviation' and 'Regression' are used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in variant-1 | F1: 'the plan must either add `test_conflicts_core.py` to Files or drop the test'; F2: 'The fence line must read `git ls-remote origin ...`, and the plan should say so.'; F5: 'The driver must parse that JSON and take `["state"]`.' | MET | Actionable next steps or decision points clearly identified is met in variant-2 | F2 is labelled 'Blocking (Decision)' and states 'Correcting this changes either the approved scope or the executor's required edits.'; Deviations: 'the affected action is selecting files to change.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-1 | No evidence found — searched sections findings list, card_markdown (Verdict, What I checked, Findings), calibration. Findings carry severity (impact) but no likelihood of occurrence; the calibration per_finding values are confidence that each finding is valid, not a probability assessment of the risk. | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-2 | No evidence found — searched sections findings list, card_markdown (Verdict, What I checked, Findings, Deviations, Adherence summary), calibration. Three findings carry severity but no likelihood of occurrence; the calibration per_finding values are confidence in each finding, not risk probability. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in variant-1 | No evidence found — searched sections Findings F1-F5. F1, F2 and F5 give fixes, but F3 ('No task cites `REQ-1153001` or `REQ-1153002`') and F4 ('No task or acceptance line in the plan runs a lint or type check') state no mitigation. | NOT MET | Provides mitigation strategy for each identified risk is not met in variant-2 | No evidence found — searched sections Findings, Deviations. F1 states the gap but no fix; F3 states 'The matrix is incomplete, not the planned behaviour' with no fix; only F2 names options. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in variant-1 | F2 names the failure mode 'A fence line starting `ls-remote` would turn that Task 4 acceptance test red' and the recovery 'The fence line must read `git ls-remote origin ...`'; F1 names the failure 'its post-execution scope check would fail too' and the recovery 'Task 4 can move them there'. | NOT MET | Addresses failure modes and recovery procedures is not met in variant-2 | No evidence found — searched sections Findings, Deviations, Adherence summary. F1 describes the failure ('The executor can therefore complete every stated check without verifying this required acceptance condition') but no recovery procedure is given. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in variant-1 | F5: 'The fake `pr view` in `tests/pr_submit/test_set_draft_state.py:41-46` ignores `--json` and `-q` and always prints all of `view.json`. The driver must parse that JSON' — the gh stub dependency and how relying on it breaks. | NOT MET | Considers external dependencies and their failure scenarios is not met in variant-2 | No evidence found — searched sections Verdict, What I checked, Findings, Deviations, Adherence summary. No external tool, service or stub dependency is discussed. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in variant-1 | F1: 'its post-execution scope check would fail too'; F2 names `test_allowed_tools_cover_every_program` as the check that detects the fence problem; F4 notes the missing lint or type check. | MET | Includes monitoring or validation mechanism for risk detection is met in variant-2 | F1: 'The plan has no check for new lint or type errors.'; F2: 'It also has no changed-file check.' — the card names the validation checks that would detect each gap. |
| Subtotal |  | 3/5 |  |  | 1/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | Addresses boundary conditions for collections is not met in variant-1 | No evidence found — searched sections Verdict, What I checked, Findings, Findings block. No empty, single-element or maximum-size case of any collection is discussed. | NOT MET | Addresses boundary conditions for collections is not met in variant-2 | No evidence found — searched sections Verdict, What I checked, Findings, Deviations, Adherence summary, Findings block. No empty, single-element or maximum-size case is discussed. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in variant-1 | What I checked: '`HALT_REASONS` is at 151 and has no `pr_not_open`. Only `tests/pr_submit/test_conflicts_core.py:1305` reads it. No test or doc cross-checks it against the halt table, so Task 2 does not turn the suite red before Task 4.' | NOT MET | Handles state variable interactions across component boundaries is not met in variant-2 | No evidence found — searched sections Verdict, What I checked, Findings, Deviations, Adherence summary. No shared state between components is examined. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in variant-1 | F5 identifies an unguarded type assumption: 'The driver must parse that JSON and take `["state"]`. It cannot treat stdout as the bare state word.'; F2 identifies the first-word guard of `test_allowed_tools_cover_every_program` that the plan's fence line would trip. | MET | Identifies guard condition gaps is met in variant-2 | F1: 'The plan has no check for new lint or type errors.'; F2: 'It also has no changed-file check.' — both name missing validation steps. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Covers count divergence scenarios is not met in variant-1 | No evidence found — searched sections Verdict, What I checked, Findings, Findings block. The 'three-deltas wording' is mentioned only as a location ('No test pins the "three deltas" wording'), with no off-by-one or range analysis. | NOT MET | Covers count divergence scenarios is not met in variant-2 | No evidence found — searched sections Verdict, What I checked, Findings, Deviations, Adherence summary. Counts appear ('Spec units audited: 25', 'Fully covered in plan substance: 23') but no off-by-one or range divergence is analysed. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in variant-1 | What I checked: '`_guard_bullet` matches the prefix `- **Wave 6 merge guard `, and the check at `test_merge_guard_protocol.py:718` only looks at lines starting `- **Wave 6 (L3 only):**`, so a bullet titled "Wave 6 open check" does not collide with either.'; 'they build their own `Guarded` runs, so new `open_check` tests cannot disturb them.' | NOT MET | Considers interaction effects when features or components combine is not met in variant-2 | No evidence found — searched sections Verdict, What I checked, Findings, Deviations, Adherence summary. No interaction between the new bullet, step 10(d) or existing tests is examined. |
| Subtotal |  | 3/5 |  |  | 1/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 22 | 30 | 0.73333333333333328 | 0.84999999999999998 | 0.79166666666666663 |
| variant-2 | 16 | 30 | 0.53333333333333333 | 0.69166700000000003 | 0.61250016666666673 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 3/5 | true |
| variant-2 | 1/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Two independent evaluators scored both variants on the same 30 stable criterion ids: pass 1 in input order (variant 1, then variant 2), pass 2 in reverse order, files `scoring-pass-1.json` and `scoring-pass-2.json`.

| Variant | Pass 1 MET | Pass 2 MET | Disagreements | Verdicts changed by re-evaluation |
|---------|------------|------------|---------------|-----------------------------------|
| variant-1 | 22 | 22 | none | 0 |
| variant-2 | 16 | 18 | CORR-2, CORR-4 | 2 (pass 2's MET changed to NOT MET) |

Both disagreements were re-evaluated with the explicit comparison prompt and are recorded in `scoring-record.json` under `reconciliation`: CORR-2 NOT MET (no technical approach in the card; the quoted sentence states a consequence), CORR-4 NOT MET (findings graded blocking while the card's own Deviations table rates them MEDIUM; header model differs from the self-report). The validated block above holds the final verdicts.

## Combined Scoring

| Variant | quant (x0.50) | qual (x0.50) | Final score |
|---------|---------------|--------------|-------------|
| variant-1 | 0.85 x 0.50 = 0.425 | 22/30 x 0.50 = 0.3667 | 0.7917 |
| variant-2 | 0.691667 x 0.50 = 0.3458 | 16/30 x 0.50 = 0.2667 | 0.6125 |

Margin: 0.1792 (17.9 percent), above the 5 percent tiebreaker band. Tiebreaker applied: No. For the record, variant 1 also won more debate points (Round 1 and Round 2 advocates of both variants judged C-001, C-002, C-003, C-004 and C-005 in favour of variant 1's position or repair).

## Selected Base: Variant 1 (reviewer 1 card, analyzer persona, claude-sonnet-5-5 pin)

**Selection rationale.** Highest eligible combined score (0.7917 against 0.6125). Its findings rest on files it read: the line anchors of the plan were checked against fsm.py, conflicts.py, SKILL.md, conflict-mechanical.md and five test files, and two findings that only it reports (the fence first-word test and the fake gh output) were verified by both advocates against test_conflict_sync_protocol.py:724-746 and test_set_draft_state.py:41-46. Variant 2 read only the plan and spec, ran nothing, grades its own findings blocking in the findings block and MEDIUM in its table, and its self-report names a different model than its pin.

**Strengths to preserve (from the base).** The scope finding names both unlisted test files and states a repair; the fence first-word finding names the test, the allowed set and the repair (`git ls-remote ...`); the REQ-id traceability and fake gh points; the repository anchors list.

**Strengths to incorporate (from variant 2 and the debate; feeds Step 4).**
1. Variant 2 F3 (C-006): the coverage matrix has no row for source.md:48-50 and source.md:57; the plan carries both (plan lines 23 and 114-116). Add as a Note.
2. The debate outcome on grading (both advocates, confirmed in Round 2): the lint and type gap (source.md:33) is a real finding that is Medium, not blocking, because the implement protocol and the `--submit` tail run lint as a check but no plan task names it; Variant 1's F3 (REQ ids) and F4 (lint) and F5 are Medium or Note by consequence.
3. The scope contradiction repair chosen in Round 2: move the Task 4 pins into `test_pr_open_check.py` and `test_static_grep.py` (both listed at source.md:20 and :22), and move the Task 2 HALT_REASONS membership test into `tests/pr_submit/test_pre_pr_checks.py` (listed at source.md:19); widening the Files list needs the owner.
4. Variant 2's explicit per-finding grade reasoning (Missing / Decision) as the form of each merged finding.
