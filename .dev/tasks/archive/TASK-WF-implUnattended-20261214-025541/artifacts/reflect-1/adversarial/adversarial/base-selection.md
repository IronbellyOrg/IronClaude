# Base Selection Report

## Quantitative Scoring (50% weight)

Source requirements for RC: the output-contract keys each reviewer's brief named (the source has no formal requirement IDs, so section-level topic matching applies). Computed by `quant-scores.json` (script run on the saved variant files; deterministic). Because both cards are structured YAML that follows its brief, every metric saturates; the quantitative layer does not separate the variants.

| Metric | Weight | Variant A (variant-1-original: reviewer 1, haiku, analyzer) | Variant B (variant-2-original: reviewer 2, opus, qa) |
|--------|--------|-----------------------------|-----------------------------|
| requirement_coverage | 0.30 | 1.00 (9 of 9 contract keys; every finding has id, grade, claim, consequence, citations, tag) | 1.00 (10 of 10 contract keys, including matrix_gaps) |
| internal_consistency | 0.25 | 1.00 (0 contradictions in 4 claims) | 1.00 (0 contradictions in 7 claims) |
| specificity_ratio | 0.15 | 1.00 (27 concrete statements incl. citations, 0 vague) | 1.00 (62 concrete statements incl. citations, 0 vague) |
| dependency_completeness | 0.15 | 1.00 (4 of 4 internal finding references resolve) | 1.00 (7 of 7 resolve) |
| section_coverage | 0.15 | 1.00 (11 top-level keys of max 11) | 1.00 (11 of 11) |
| **quant_score** | | **1.00** | **1.00** |

Contradiction scan (IC): both cards were scanned for opposing claims, requirement-constraint conflicts and impossible sequences within the card; none found (each card's grades, verdict and calibration agree with its findings).

## Position-Bias Mitigation

Pass 1 evaluated variant-1-original then variant-2-original; pass 2 evaluated variant-2-original then variant-1-original, by separate evaluators that had not seen each other's output. Disagreements were re-evaluated by the orchestrator with both passes' evidence; the re-evaluation is final.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| COMP-4 | A | MET | NOT MET | DISAGREE | MET |
| CLR-4 | A | NOT MET | MET | DISAGREE | NOT MET |
| RISK-4 | A | MET | NOT MET | DISAGREE | MET |
| STR-5 | B | NOT MET | MET | DISAGREE | NOT MET |

Disagreements re-evaluated: 4 (of 60 criterion-variant pairs)
Final verdicts changed relative to pass 1: 0. Relative to pass 2: 4 (A COMP-4, A CLR-4, A RISK-4 and B STR-5 all took the pass 1 verdict). The two passes agreed on 56 of 60 pairs.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Variant 1 covers every key in the brief's output contract. | Header and body have reviewer_id: 1, persona: analyzer, model_class, model_self_report, verdict: FAIL, scope_checked, findings (id, grade, claim, consequence, citations, tag), unverified_items, self_reported_confidence: 0.95. | MET | Variant 2 covers every key in the brief's output contract, including matrix_gaps. | Has reviewer_id: 2, persona: qa, verdict: FAIL, scope_checked, 7 findings, matrix_gaps (14 entries, each with a source.md line), unverified_items, self_reported_confidence: 0.8. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Variant 1 addresses failure scenarios and edge cases in the plan. | R1-1: 'the preflight and pre-ledger refusal paths must write a contract without creating a ledger'. R1-4: the resume worker's command is refused by the brief guard 'before the worker can record the relayed user acceptance'. | MET | Variant 2 addresses failure scenarios and edge cases. | R2-F4: the index.lock outcome 'has no STOP code in the STOP table'. R2-F2: the three ineligible halt reasons no-snapshot, head-moved and no-evidence need a fix-or-resume question. |
| COMP-3 | Includes dependencies and prerequisites | MET | Variant 1 identifies task dependencies and prerequisites. | R1-3: 'The mirror-refresh task depends on all the intervening tasks, so its later copy cannot satisfy this earlier acceptance check.' | MET | Variant 2 identifies prerequisites between tasks. | R2-F3: 'Task 5's write --plan-only must output plan_sha256 and tasks_total with no ledger, but the signature (from Task 3) takes --ledger &lt;f&gt;'. |
| COMP-4 | Defines success/completion criteria | MET | variant-1-original: criterion COMP-4 re-evaluated with both passes' evidence; final verdict MET. | The card states what a corrected plan must satisfy: R1-3 consequence 'The plan must refresh the affected plugin copies before the intermediate implement-suite checks, or move those checks to a point after the refresh' and R1-1 consequence says the writer must define how it receives the plan identity and complete task list 'Otherwise the fresh-preflight acceptance check cannot produce the required plan hash and task count'. These are completion conditions for the corrected plan, so the criterion is met although no test text is given. | MET | Variant 2 states what a corrected plan must satisfy. | R2-F5: 'Add a Task 3 acceptance criterion that every example line in the ledger.md grammar blocks parses with the helper's patterns.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | Variant 1 states what it did not check. | unverified_items: 'I ran no shell commands, git operations, tests, or live workers.' and 'I did not verify historical commit contents... or the future live check assigned to the coordinator.' | MET | Variant 2 states what it did not check. | unverified_items: 'I did not read the existing tests/skills/test_implement_*.py files...'. Closing note: 'did not open stoprule.py beyond the cited definitions'. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | Variant 1 contains no detected factual errors or invented claims. | Calibration block: citations_checked_summary 'All cited lines held; ledger.md:129-130 only indirectly'. R1-2 matches the test_worker_contract.py:2480-2494 nesting pins that Variant 2 also cites. | MET | Variant 2 contains no detected factual errors or invented claims. | Calibration: 'All re-read citations held'. Scope: 'The plan's repository claims held, with one exception'. R2-F1 matches the nesting pins cited at test_worker_contract.py:2480-2552. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Variant 1's recommended fixes are feasible within the plan's constraints. | R1-3 offers two workable orderings: refresh plugin copies earlier, or move the checks after the refresh. R1-2: 'update both expected-nesting definitions together with the new command entry'. | MET | Variant 2's recommended fixes are feasible. | R2-F1: add "implement": ["impact"] to EXPECTED_NESTING and the literal dict. R2-F2: add an executor-supplied question input such as --question-file. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Variant 1 uses its terms consistently. | 'ledger', 'contract', 'helper', 'expected-nesting map' and 'literal dictionary' keep the same meaning across R1-1 to R1-4. Tasks are always named by role, such as 'the command-registration task'. | MET | Variant 2 uses its terms consistently. | 'Task N', 'UI-NN', 'source.md:N' and 'E-*' codes are used the same way in findings and matrix_gaps, for example R2-F1 and the matrix_gaps entry for source.md:267. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | Variant 1 has no internal contradictions. | verdict: FAIL matches four Blocking findings. Each claim and its consequence agree, for example R1-3 claim and consequence both say the intermediate check cannot pass as ordered. | MET | Variant 2 has no internal contradictions. | verdict: FAIL matches Blocking R2-F1 and R2-F2. matrix_gaps entries that say 'covered by Task N' agree with scope_checked's statement that the plan maps every UI paragraph. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Variant 1 supports each claim with citations and a rationale. | Every finding has a citations list of path:line entries (R1-2: tests/skills/test_worker_contract.py:2480, 2493, 2494, 2552, 2570) and tag: grounded. | MET | Variant 2 supports each claim with citations and rationale. | Every finding has a citations list and tag: grounded. R2-F2 quotes qa.md:247 and 254 for the claim that the cost-if-wrong text is not in the ledger. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Variant 1 orders its sections logically. | Order is verdict, scope_checked, findings, unverified_items, self_reported_confidence. Findings run R1-1 to R1-4, all Blocking. | MET | Variant 2 orders its sections logically. | Order is scope_checked, findings sorted Blocking then Medium then Note, matrix_gaps, unverified_items, self_reported_confidence. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Variant 1 keeps one hierarchy depth with no orphan subsections. | All four findings carry the same keys (id, grade, claim, consequence, citations, tag); no findings are nested. | MET | Variant 2 keeps a consistent hierarchy depth. | All seven findings carry the same keys (id, grade, claim, consequence, citations, tag) at one level; matrix_gaps and unverified_items are flat lists. |
| STR-3 | Clear separation of concerns between sections | MET | Variant 1 separates scope, findings and unverified items. | scope_checked describes what was read, findings hold defects, and unverified_items holds only gaps. They do not overlap. | MET | Variant 2 separates concerns between sections. | Defects sit in findings, uncovered spec spans in matrix_gaps, and unchecked items in unverified_items. Each matrix_gaps entry is tagged covered or not. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Variant 1 has ids and references a reader can use. | Finding ids R1-1 to R1-4 and path:line citations such as '.dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:110'. | MET | Variant 2 has ids and cross-references a reader can use. | Ids R2-F1 to R2-F7; matrix_gaps entries point back with 'see R2-F5' and 'R2-F1'; citations are path:line, for example source.md:256. |
| STR-5 | Follows conventions of the artifact type | MET | Variant 1 follows the plan-review card contract. | Keys match the brief, claims are two sentences each as the brief asks ('one or two sentences'), and tag uses the grounded value. | NOT MET | variant-2-original: criterion STR-5 re-evaluated with both passes' evidence; final verdict NOT MET. | The reviewer-2 brief fixes the artifact convention: each claim is 'one or two sentences'. R2-F2's claim runs six sentences (five after the 'Blocking (Missing).' label), so the card does not follow the brief's convention in that finding; the single-YAML-document shape and the grade vocabulary are otherwise followed. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Variant 1 uses unambiguous language. | Definite wording throughout: 'The plan must refresh the affected plugin copies...' and 'Following the listed edits makes the nested-list equality test fail'. No hedging phrases in the card text. | NOT MET | Variant 2 leaves some recommendations open-ended. | R2-F4: 'Name the token (for example --stop none plus a --lock-path argument, or a reserved reason)'. R2-F3: 'should name the source: a --plan argument... or values from the PLAN: line'. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Variant 1 names concrete actions. | R1-2: 'must update both expected-nesting definitions together with the new command entry'. R1-4: 'make the designated resume brief and the brief guard agree'. | MET | Variant 2 names concrete actions. | R2-F1: 'Task 6 must also add "implement": ["impact"] to EXPECTED_NESTING and to the literal dict in test_expected_nesting_is_the_spec_nesting.' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each part of Variant 1 has a one-sentence purpose. | Each finding's claim states the defect and its consequence states the plan change, for example R1-3. scope_checked is one paragraph naming what was read. | MET | Each part of Variant 2 has a clear one-sentence purpose. | Findings pair a claim with a consequence and an 'Affected action' line (R2-F1, R2-F2). matrix_gaps entries each say 'not in the matrix; covered by Task N'. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | variant-1-original: criterion CLR-4 re-evaluated with both passes' evidence; final verdict NOT MET. | Both passes agree the card uses domain terms ('brief guard', 'preflight', 'plan hash', 'mirror-refresh task') without defining them on first use; plain wording is not a definition. No evidence found: searched scope_checked, claims and consequences of R1-1 to R1-4. | NOT MET | Variant 2 defines its terms on first use. | No evidence found: searched claims, consequences and matrix_gaps. 'UNATTENDED_EXPECT', 'EXPECTED_NESTING', 'UI-11', 'E-NO-RULING' and 'T1 card F7' appear without a definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Variant 1 makes next steps clear. | Every consequence names the change, for example R1-1: 'The helper-design and preflight tasks must define how the writer receives file-backed plan identity and the complete task list'. | MET | Variant 2 makes next steps clear. | R2-F2 consequence: 'Task 3 and Task 4 add an executor-supplied question input... Task 7 item (6) passes that input. Task 4 adds a test that the three ineligible halt reasons give a fix-or-resume question.' |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | Variant 1 identifies at least three risks with stated consequences. | Four Blocking findings R1-1 to R1-4, each with a consequence. R1-3: 'the skill-editing task cannot pass its stated acceptance check'. | MET | Variant 2 identifies at least three risks with stated consequences. | Seven findings R2-F1 to R2-F7, each graded and with a consequence. R2-F1: 'Task 6's own acceptance check ... fails.' |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Variant 1 gives a mitigation for each risk. | Each consequence states the fix: R1-1 define the plan input, R1-2 update both nesting definitions, R1-3 reorder the mirror refresh, R1-4 align the resume brief with the guard. | MET | Variant 2 gives a mitigation for each risk. | Every consequence states a fix. R2-F6: 'The plan should state that these acceptance lines are proved only at text-pin level until the coordinator's live check runs.' |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Variant 1 addresses failure modes and how to recover. | R1-3: 'execution cannot legitimately advance to the task that repairs the mismatch'. R1-4: 'Merely replacing the old explanation leaves the required acceptance-and-resume route unusable.' | MET | Variant 2 addresses failure modes. | R2-F2: 'an implementer either fabricates boilerplate "cost if wrong" text to pass the check or cannot pass it'. R2-F4: the index.lock row has no defined input for its test. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | variant-1-original: criterion RISK-4 re-evaluated with both passes' evidence; final verdict MET. | R1-4 considers a dependency outside the plan's own tasks: the installed command copies under the worker contract's two-copy test and the unchanged brief guard, and what happens when the guard refuses ('leaves the required acceptance-and-resume route unusable'); unverified_items also names the coordinator's live check. | MET | Variant 2 considers dependencies outside the plan. | R2-F6: the live check is excluded by the plan's Constraints. unverified_items: 'Whether any other test outside test_worker_contract.py iterates UNATTENDED_EXPECT or the nesting map.' |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Variant 1 names validation mechanisms for risk detection. | unverified_items: 'Runtime behavior remains unverified until implementation and that live check.' R1-3 ties the risk to a specific acceptance check that would fail. | MET | Variant 2 names validation mechanisms for risk detection. | R2-F3: 'The Task 5 tests should assert values, not just keys.' R2-F5 proposes a parse test over the ledger.md grammar examples. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Variant 1 covers empty and partial collection boundaries. | R1-1: the task list must be available 'when the ledger is absent or contains only part of the work'; ledger records 'do not enumerate tasks that have not started'. | MET | Variant 2 covers an empty-collection boundary. | R2-F3: --plan-only 'must output plan_sha256 and tasks_total with no ledger', and the signature has 'no plan path or task-count input'. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Variant 1 handles state interactions across components. | R1-4: the worker-contract resume command against the 'unchanged brief guard' once installed copies contain the new section. R1-3: command and skill edits against byte-identical plugin copies. | MET | Variant 2 handles state interactions across components. | R2-F1: test_nested_lists_match_the_p2_nesting 'compares every non-empty nested list in UNATTENDED_EXPECT to EXPECTED_NESTING'. R2-F2: text the executor writes is not in the ledger. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Variant 1 finds gaps in guard conditions. | R1-4: 'The unchanged brief guard refuses precisely that command once the installed copies contain the new section'. | MET | Variant 2 finds guard condition gaps. | R2-F7: Task 1's refusal list omits the '--type=' and '--framework=' prefix forms that Wave 0 step 1 also bans. R2-F4: no STOP token for the index.lock case. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Variant 1 covers count divergence. | R1-1: the writer 'derives the total task count from that ledger', so it diverges from the plan's real task count before or without a full ledger. | MET | Variant 2 covers a count divergence. | R2-F3: tasks_total has no stated source; fix is 'a --plan argument that the helper hashes and whose tasks it counts with archive_workspace's _TASK_HEADING'. |
| INV-5 | Considers interaction effects when features or components combine | MET | Variant 1 considers interaction effects of its own recommendations. | R1-4: the fix must be made 'while preserving the rule that unattended execution never writes user-acceptance records'. R1-2 adds that implement 'is included in the generated checks'. | MET | Variant 2 considers interaction effects of its recommendations. | R2-F1: 'The parametrized nested-call test then covers implement:impact automatically.' R2-F2: the new question input must also be passed by 'Task 7 item (6)'. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 29 | 30 | 0.96666666666666667 | 1 | 0.98333333333333339 |
| variant-2-original | 27 | 30 | 0.90000000000000002 | 1 | 0.94999999999999996 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 5/5 | true |
| variant-2-original | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2-original
<!-- END VALIDATED SCORING -->

## Combined Scoring and Tiebreaker

The scores are in the validated block above (quantitative 1.00 for both; qualitative 29/30 for Variant A and 27/30 for Variant B; combined 0.9833 for A and 0.9500 for B). Both variants are eligible (invariant subtotal 5/5 each; floor not suspended).

**Margin**: 3.33% (below the 5% threshold): the tiebreaker applies.
**Tiebreaker applied**: Yes, level 1 (debate performance): points won in the Step 2 scoring matrix, Variant B 10 and Variant A 6 (4 points shared or agreed are not counted); 62.5% against 37.5% of decided points, not within 5%, so level 2 is not reached. Evidence: `debate-transcript.md`, Scoring Matrix.

## Selected Base: Variant B (variant-2-original: reviewer 2, opus class, qa lens)

### Selection Rationale

By the protocol's own rule the base follows the tiebreaker when the combined scores are within 5%. Variant B won more of the debated points: its graded tiers (Blocking, Medium, Note) follow the severity rule, it carries the only audit of the spec body against the coverage matrix (14 `matrix_gaps`), and it alone found the missing input for the blocked explanation text (R2-F2), the index.lock input gap (R2-F4) and the missing grammar-example test (R2-F5). Variant A scored higher on the qualitative rubric (29 against 27) because Variant B's findings use undefined internal codes (CLR-4), leave some recommendations open-ended (CLR-1) and exceed the brief's claim-length convention in R2-F2 (STR-5). Variant A alone found the mirror-ordering failure (R1-3) and the resume-versus-guard conflict (R1-4), and Variant B conceded both in the debate; those and the wider consequences found in Rounds 1 and 2 are incorporated into the base by the refactoring plan.

### Strengths to Preserve from Base
1. Three-tier grading by consequence, with a named reason for each Blocking finding (R2-F1, R2-F2).
2. The coverage audit: `matrix_gaps` mapping every spec span the matrix lacks to the task that covers it or to a finding.
3. Explicit `scope_checked` ranges and `unverified_items` that say what was not read.

### Strengths to Incorporate from Non-Base Variants
1. From Variant A: R1-3 (plugin copies refreshed after the tests that need them), widened by Variant B in Round 2 to Tasks 7 to 10 and by the invariant probe (INV-023); and R1-4 (the resume `Command:` line versus brief guard case 1), with the five-edit repair settled in Round 2.
2. From Variant A: the grade of R1-1 as Blocking, merged with R2-F3, strengthened by the invariant probe (INV-008: `tasks_total` is wrong on every early exit, not only before the ledger exists).
3. From the debate: the SKILL.md line budget (cap 230 against 221 lines) as a Medium finding with the on-demand-ref allocation, and the asking-the-coordinator note.
4. From the invariant probe (not in either card): INV-001 (the gate's `check --spec` re-reads cited evidence files, so a resume or finished-plan re-run after the build fails the gate), INV-021 (`argument-hint` must end with `[--commit-tasks]`), INV-022 (new halt/Ruling lines need entries in the severity-static `_ALLOW` classification).
