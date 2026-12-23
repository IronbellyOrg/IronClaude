# Base Selection Report

Candidates (input order): Variant A = `variant-1-original` (reviewer 1, analyzer, haiku class, claude-gw-tier2); Variant B = `variant-2-original` (reviewer 2, qa, opus class, claude-gw-tier1a). Judge class: sonnet (claude-gw-tier1b), different from both debater classes. The two qualitative passes were run by two separate evaluator agents (pass 1 in input order, pass 2 in reverse order); the files are `scoring-pass-1.json` and `scoring-pass-2.json`.

## Quantitative Scoring (50% weight)

Computed by `quant.py` (deterministic, output `quant.json`). The "source requirements" for RC are the 12 Tier 1 findings F1..F12 that both reviewers were told to grade. Contradictions (IC) were counted by the orchestrator while reading both cards: none inside either card. SR counts backtick spans, `Task N` mentions and citation objects as concrete and the words in the vague list (appropriate, as needed, properly, adequate, should consider, might, various, etc., best practices, industry standard) as vague. DC counts the finding-id references (R1-n, R2-n, Fn) that resolve to a defined id. SC counts top-level YAML keys.

| Metric | Weight | Variant A (variant-1-original) | Variant B (variant-2-original) |
|--------|--------|-------------------|-------------------|
| requirement_coverage | 0.30 | 1.0 (12 of 12 Tier 1 findings answered) | 1.0 (12 of 12) |
| internal_consistency | 0.25 | 1.0 (0 contradictions in 23 claims) | 1.0 (0 contradictions in 24 claims) |
| specificity_ratio | 0.15 | 1.0 (97 concrete, 0 vague) | 1.0 (110 concrete, 0 vague) |
| dependency_completeness | 0.15 | 1.0 (23 of 23 references resolve) | 1.0 (29 of 29) |
| section_coverage | 0.15 | 0.875 (7 of max 8 top-level keys) | 1.0 (8 of 8) |
| **quant_score** | | **0.98125** | **1.0** |

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | V1 delivers every item the brief asked for: findings with grade/claim/citations/affected_action/fix, verdicts for F1..F12 and a coverage_audit. | findings R1-1..R1-11 (11, under the cap of 12), 't1_findings_verdicts' rows F1..F12, 'coverage_audit' with four 'Outside the card' items plus a not-verified line, and 'reviewer_model_self_report' at line 4. | MET | V2 delivers every item the brief asked for: findings, F1..F12 verdicts and a coverage_audit. | findings R2-1..R2-12 (12, at the cap), 't1_findings_verdicts' rows F1..F12, 'coverage_audit' with 10 items, 'reviewer_model_self_report' at line 4. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | V1 raises edge cases and failure scenarios of the plan. | R1-1 fix: 'test an unstaged bulky file'; R1-2 fix: 'an explicit insufficient-samples stop for each output'; R1-9 lone carriage return vs CR before LF; R1-4 'local-only, pending, failed and verified backup states'. | MET | V2 raises edge cases and failure scenarios. | R2-11: 'A path that is absent or is a directory is skipped ... and the detail is capped at LIST_CAP'; fix 'one test for a deleted path and one for more than LIST_CAP hits'; R2-12 HOME at an empty temporary folder; R2-9 range refusing an earlier commit. |
| COMP-3 | Includes dependencies and prerequisites | MET | V1 identifies dependency and prerequisite problems between tasks. | R1-3: 'Move the producer changes currently numbered 11-13 before guard activation currently numbered 9-10, and make guard activation explicitly depend on completed producer changes.' R1-1: Task 12 consumes an invocation Task 6 does not define. | MET | V2 identifies dependency and prerequisite problems. | R2-2 fix: 'Move Tasks 9 and 10 after Task 13 ... or make Task 9 depend on Task 13'; R2-1: Tasks 2 and 5 read values from 'the result of Task 1'. |
| COMP-4 | Defines success/completion criteria | MET | V1 states completion/acceptance conditions for each repair. | R1-4 fix: 'add explicit worker-handoff and coordinator-follow-up changes with acceptance checks for local-only, pending, failed and verified backup states'; R1-8 fix: 'require all three checks before completing each slice's separate commit'. | MET | V2 states completion/acceptance conditions for its repairs. | R2-1 fix: 'add an acceptance line checking that all of them appear in ./artifacts/limits.md'; R2-6 fix: 'Add an acceptance line to Task 7 showing that `saved-paths.txt` ... lists every spool member path'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | V1 states limits on what it claims and what it did not check. | R1-11: 'This is a missing specified interface, not a claim that an existing caller already uses it.'; R1-8 fix: 'do not replace this with an unsupported requirement for one commit per task'; coverage_audit last line: 'No commands were run ... were not verified.' | MET | COMP-5 is met in variant-2-original | Card 2 states an explicit boundary of what it did not verify: notes_from_reviewer 'I did not measure file sizes, because I had no shell. So it is still unchecked whether this branch's own brainstorm transcripts would trip rule E3'. The same kind of statement was accepted as MET for card 1 in both passes ('No commands were run and no files were changed'), so the same standard applies. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | V1's citations and claims match the files I checked. | Plan line 105 holds the check --staged / --range quote, line 188 the 'every file the task wrote after Q1' quote, line 126 the 250-spool-file test, line 129 the archive-log sentence, line 62 'no tab-free CR'; Task 9 sits at 144-146; verify_refs.out line 64 (per brief). No misquote found. | MET | V2's claims and citations match the files I checked, with only small form slips. | Plan line 105 quote, source.md line 92 (E-EVIDENCE-CONFLICT) and line 58 (HOOK_CLASSES) exist; plugins/superclaude/skills holds no pr-submit directory, as R2-3 says. The slips are the shortened directory names in R2-3 ('sc-closeout', 'sc-git') and 'CR handling' in R2-8, which is a paraphrase. The facts they carry are right. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | V1's proposed fixes are feasible within the plan's constraints. | R1-5 fix: 'retaining comparison only for copies that are actually tracked'; R1-8 fix keeps per-slice checks and avoids 'one commit per task'; R1-3 fix is a plain reorder. | MET | V2's fixes are feasible within the plan's constraints. | R2-3 fix: change to 'and its plugins/superclaude/ copy where one is tracked (none is today)'; R2-7 fix adds 'make test and make lint pass' to the Constraints line; R2-9 fix offers 'record it and stop for the owner' within the no-history-rewrite rule. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | V1 uses plan and spec terms consistently and accurately. | Grades always 'Blocking(Decision)', 'Blocking(Missing)' or 'Note' as the brief defines; PLAN/SRC/REQ aliases defined in line 5 are used consistently; task numbers match plan headings. | MET | V2 uses terms consistently. | Grades follow the brief's labels (Blocking(Decision), Blocking(Missing), Medium, Note); 'summary', 'spool', 'capture' and task numbers are used the same way throughout. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | V1 has no internal contradictions between findings and verdict rows. | R1-5 Blocking(Decision) = F1 'agree ... Blocking(Decision)'; R1-6 = F2; R1-3 = F3; R1-11 Blocking(Missing) = F7 'regrade ... Blocking(Missing)'; R1-8 = F9. F4/F8/F10 Notes do not conflict with any finding. | MET | V2 has no internal contradictions between findings and verdict rows. | R2-3 Blocking(Decision) = F1 agree Blocking(Decision); R2-2 = F3; R2-8 = F6 'regrade ... Blocking(Decision)'; R2-7 = F9 'regrade ... Blocking(Decision)'; R2-9 Medium = F11 Medium; R2-12 Medium = F12 Medium; R2-10 Medium has no matching F row but does not conflict with any. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | V1 backs claims with citations and rationale. | Every finding carries 1-4 citations with path, line range and quote, e.g. R1-6 cites 'SRC line 113 \| `skills/sc-git-protocol/refs/commit.md` and `SKILL.md` \| one sentence naming the `bulky-evidence` reason'; verdict rows give path:line evidence. | MET | V2 backs claims with citations and rationale. | R2-8 cites plan line 62 ('the summary holds no tab-free CR') and requirements line 107 side by side; F4 row: 'Grep -qq: tests/ci_support/test_selection_check.py:661 reads record.json (lines 672-673), not stdout'. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | V1 orders its sections logically: findings, then verdicts, then coverage audit, findings most severe first. | Top-level key order: 'findings:', 't1_findings_verdicts:', 'coverage_audit:'; all findings are Blocking, ordered R1-1 to R1-11. | MET | V2 orders sections logically and findings by severity. | 'findings:' R2-1..R2-8 Blocking, then R2-9..R2-12 Medium; followed by 't1_findings_verdicts:' and 'coverage_audit:'. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | V1 keeps a consistent YAML depth with no orphaned subsections. | Every finding has the same keys id/grade/claim/citations/affected_action/fix; verdicts are uniform one-line maps; coverage_audit is a flat list. | MET | V2 keeps a consistent YAML hierarchy. | All 12 findings carry the same keys; verdict rows are uniform one-line maps; coverage_audit is a flat list. |
| STR-3 | Clear separation of concerns between sections | MET | V1 separates new findings, verdicts on the Tier 1 card and out-of-card observations. | 'findings:' (R1-n), 't1_findings_verdicts:' (F1..F12), 'coverage_audit:' with entries starting 'Outside the card:'. | MET | V2 separates findings, verdicts and audit items. | Separate top-level keys 'findings', 't1_findings_verdicts', 'coverage_audit', 'notes_from_reviewer'. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | NOT MET | V1 gives no cross-references between its sections; it has only bare ids and no pointers from audit items or verdicts to findings. | No evidence found - searched 'coverage_audit' and 't1_findings_verdicts'; the four coverage items ('Outside the card: the before-citation command has no work-tree-file input ...') cite no R1-n id, and no verdict row says which R1-n it matches. | MET | V2 cross-references between sections. | coverage_audit items point back to findings: '(R2-11)', '(R2-5)', '(R2-1)', '(R2-10)', and a verdict row F3 cites 'plan line 146 Task 9'. |
| STR-5 | Follows conventions of the artifact type | MET | V1 follows the review-card shape the brief prescribes. | Keys 'reviewer_model_self_report', 'findings' (id/grade/claim/citations/affected_action/fix), 't1_findings_verdicts' (id/verdict/your_grade/evidence), 'coverage_audit'; no keys beyond the brief's apart from the orchestrator-added header lines. | MET | STR-5 is met in variant-2-original | Card 2 is valid YAML with every key the brief required (reviewer_model_self_report, findings, t1_findings_verdicts, coverage_audit) and the finding shape the brief set; the one extra key notes_from_reviewer is additive and nothing in the brief forbids it. The review-card convention is met. |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | V1 is mostly definite and marks its few uncertainties explicitly. | Fixes are imperative ('In Task 3, replace the undefined phrase with the exact carriage-return conversion rule'); the one hedge is flagged on purpose: 'Existing archive code appears to populate the listing correctly; the finding concerns the missing required spool-specific check'. | MET | CLR-1 is met in variant-2-original | Every fix in card 2 names one concrete edit (for example R2-7 fix: add 'and `make test` and `make lint` pass' to the rule that applies to every task). The hedges 'may be impossible' (R2-9) and 'may fail with an error' (R2-11) qualify the likelihood of a risk the card itself marks as unmeasured (notes_from_reviewer), not the instruction; no 'should consider' or 'as appropriate' appears. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | V1 is concrete: named tasks, lines, quotes and test content. | R1-10 fix: 'extending Task 12's managed-run fixture with the 20,000-line retry diff, summary-only brief citation, cited-summary refusal and successful package stage plan.' | MET | V2 is concrete: line numbers, quotes and exact edit text. | R2-3 fix gives the exact replacement: 'and its `plugins/superclaude/` copy where one is tracked (none is today)'; R2-7 fix gives the exact words to add to line 19. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each V1 section has an obvious one-line purpose. | 'findings:' = new defects, 't1_findings_verdicts:' = verdict on each of F1..F12, 'coverage_audit:' = items outside the card. | MET | Each V2 section has a clear one-line purpose. | 'findings:' new defects; 't1_findings_verdicts:' verdicts on F1..F12; 'coverage_audit:' items outside the matrix; 'notes_from_reviewer:' stated limits. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | V1 defines its shorthand and domain terms on first use. | Line 5: 'PLAN = .dev/tasks/to-do/.../TASK-WF-designSpec-20261222-194941.md, SRC = ...source.md, REQ = ...merged-requirements.md'; findings use plain task and path names rather than undefined rule codes. | NOT MET | V2 uses internal codes and shorthand it never defines. | No evidence found - searched findings and coverage_audit for definitions of 'E2', 'E3', 'E5', 'S0', 'S2', 'FR-027', 'AC-09', 'REQ-1591002', 'LIST_CAP', 'INF-005'; R2-1 uses 'E2 margin, the E3 limit ... the E5 range budget' with no definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | V1 names a concrete next step for every finding. | Each finding ends in a 'fix:' naming task and edit, e.g. R1-7 'In Task 7, extend the 250-file archive test to assert that every protected spool member appears in the saved-path listing with its original path.' | MET | V2 names a concrete next step for every finding. | Every finding has a 'fix:' line, e.g. R2-4 'Add to Task 9 (or Task 10) an edit of src/superclaude/skills/sc-git-protocol/refs/commit.md and SKILL.md, plus their tracked plugin copies, with the one sentence, and a wording test.' |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | V1 grades severity but gives no probability for its risks. | No evidence found - searched all 'affected_action' fields and 'grade' values; grades give impact class only, and R1-3 says 'Whether this particular running executor reloads the changed helper is not established' without a likelihood. | NOT MET | V2 grades impact but gives no probability for its risks. | No evidence found - searched 'grade' values, 'affected_action' and 'notes_from_reviewer'; the Medium/Blocking labels give impact only, and R2-9 says 'may be impossible' and 'consumer-unknown' without a likelihood. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | V1 gives a mitigation (fix) for every finding. | R1-1 to R1-11 each have a 'fix:' line, e.g. R1-5 'In Task 15, remove the nonexistent mirror edit and unconditional two-copy comparison'. | MET | V2 gives a mitigation (fix) for every finding. | R2-1 to R2-12 each have a 'fix:' line, e.g. R2-12 fix: 'Add Task 6 acceptance lines with HOME pointing at an empty temporary folder'. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | V1 addresses failure modes and recovery of the plan. | R1-2: 'require recorded values or an explicit insufficient-samples stop for each output'; R1-4: 'local-only, pending, failed and verified backup states'; R1-5: 'The executor either fails the required mirror comparison or creates a new mirror'. | MET | V2 addresses failure modes and recovery. | R2-9 fix: 'state what happens when the range refuses a file committed earlier on this branch (record it and stop for the owner)'; R2-12: 'E-EVIDENCE-POLICY-MISSING exits nonzero and writes nothing'; R2-6: 'the task stops and reports if it does not'. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in variant-1-original | Card 1 considers the failure of two external dependencies: the archive backup (R1-4 names the local-only, pending, failed and verified backup states and the coordinator follow-up) and the missing plugin mirror (R1-5, verify_refs.out:64); it also weighs and dismisses the installed-policy risk in its F12 verdict. The pass 2 claim that no external-dependency failure is examined overlooks R1-4. | MET | V2 considers external dependencies and their failure scenarios. | R2-12: 'An outdated installed copy decides the pre-commit hook, and tests that do not isolate HOME load whatever copy that machine has installed.'; R2-3 untracked plugin mirror; R2-5 pending or failed archive. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | V1's fixes add validation or tests that would detect each risk. | R1-1 'test an unstaged bulky file'; R1-9 'require Task 5 tests for both carriage-return-before-line-feed and lone-carriage-return inputs'; R1-11 'add command tests for valid and invalid files'. | MET | V2's fixes add detection or validation mechanisms. | R2-6 fix 'an acceptance line to Task 7 showing that `saved-paths.txt` ... lists every spool member path'; R2-10 fix 'asserts that the brief cites only attempt-&lt;k&gt;.md'; R2-12 lookup-order tests. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | V1 touches collection boundaries: the 250-file spool test and the empty/insufficient-samples population. | R1-7 fix: 'extend the 250-file archive test to assert that every protected spool member appears in the saved-path listing'; R1-2 fix: 'an explicit insufficient-samples stop for each output'. | MET | V2 covers collection boundaries: cap overflow, deleted paths and zero-sample limits. | R2-11 fix: 'one test for a deleted path and one for more than LIST_CAP hits'; R2-6 fix covers 'an archive with an ignored spool lists every spool member path'. |
| INV-2 | Handles state variable interactions across component boundaries | MET | V1 handles state interactions across component boundaries. | R1-1: 'Substituting the staged-file check would miss new or changed bytes that have not been staged' (work tree vs index); R1-4: worker backup status must reach coordinator tracking. | MET | V2 handles state interactions across component boundaries. | R2-12: 'The stage-plan check imports the policy module that sits next to it, while `superclaude evidence check` loads the installed copy first. The pre-commit, pull-request and stage-plan guards can therefore apply different rules.' |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | V1 finds guard-condition gaps. | R1-1 'The check required by Task 12 therefore has no defined invocation that examines all its inputs'; R1-11 'No task implements reading or validating that file'; R1-9 undefined 'no tab-free CR'. | MET | V2 finds guard-condition gaps. | R2-11: 'A path that is absent or is a directory is skipped by this check' is missing from Task 9; R2-8: 'no tab-free CR' rule 'cannot be tested'; R2-12 no test of E-EVIDENCE-POLICY-MISSING. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | V1 does not examine count divergence such as off-by-one or inclusive/exclusive ranges. | No evidence found - searched all findings and verdict rows for off-by-one, inclusive/exclusive range, or cap-boundary counts; R1-8 compares tasks to slices only as a mapping, and R1-9 concerns CR bytes, not counts. | MET | V2 covers count-boundary divergence through the LIST_CAP detail cap. | R2-11 claim: 'the detail is capped at LIST_CAP refusal lines' with fix 'one test ... for more than LIST_CAP hits', which tests the cap boundary; also R2-10 contrasts a 5,000-line log with the 20,000-line retry diff. |
| INV-5 | Considers interaction effects when features or components combine | MET | V1 considers interaction effects of combined components. | R1-3: 'The rollout enables refusal while the preceding producer instructions still prescribe the old evidence format.'; R1-10: summary-only citation combined with 'protection against moving that cited retry summary'. | MET | V2 considers interaction effects when components combine. | R2-9: 'The range check reads every blob introduced by every commit on the branch, history rewrite is forbidden, and Tasks 1 to 10 run under the old wording ... Rule E1 and rule E3 can therefore refuse commits that are already on the branch.'; R2-2 ordering of guard vs producers. |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 27 | 30 | 0.90000000000000002 | 0.98124999999999996 | 0.94062500000000004 |
| variant-2-original | 28 | 30 | 0.93333333333333335 | 1 | 0.96666666666666667 |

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

Both passes returned all 30 stable ids for both candidates. They agreed on 56 of 60 candidate-criterion verdicts (30 criteria for each of 2 candidates). The four disagreements were re-evaluated by the orchestrator with both passes' evidence side by side (rows in `scoring-record.json`, `reconciliation`):

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| RISK-4 | A | MET | NOT MET | DISAGREE | MET (R1-4 covers the failed and pending backup states; pass 2 overlooked it) |
| COMP-5 | B | MET | NOT MET | DISAGREE | MET (notes_from_reviewer states what was not verified; the same kind of statement was MET for A in both passes) |
| STR-5 | B | NOT MET | MET | DISAGREE | MET (all required keys present; the extra key is additive) |
| CLR-1 | B | NOT MET | MET | DISAGREE | MET (every fix is one concrete edit; the hedges qualify a risk the card marks unmeasured) |

Disagreements re-evaluated: 4
Final verdicts changed: 4 (each final verdict differs from exactly one pass)

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| A (variant-1-original) | 0.490625 | 0.45 (27/30) | **0.940625** | 6 points won |
| B (variant-2-original) | 0.5 | 0.466667 (28/30) | **0.966667** | 2 points won |

**Margin**: 0.026 (2.6%, below the 5% threshold)
**Tiebreaker applied**: Yes, level 1 (debate performance).

Level 1: points won in the Step 2 scoring matrix (`rounds/scoring-matrix.md`). Variant A won C-002, C-007, C-009, C-010, X-003 and X-004 (6). Variant B won S-004 and C-005 (2). The other points were agreed by both advocates or went to neither. 6 of 22 against 2 of 22 is a gap of 18 percentage points, well above 5%, so level 2 is not needed. Both candidates are eligible (invariant subtotal 4/5 and 5/5).

## Selected Base: Variant A (variant-1-original, reviewer 1, analyzer, haiku class)

### Selection Rationale

The combined scores are within 5% (0.940625 against 0.966667), and the protocol's first tiebreaker is debate performance. Variant A won three times as many contested points as Variant B (6 against 2): the repair that obeys the plan gate for the task order (C-002, X-004), the per-slice reading of the slice gate (C-007), the retry-diff acceptance case (C-009) and the `--limits` interface (C-010, X-003). Variant A also found the one finding both advocates called the most valuable in either card: `superclaude evidence check` has no way to run on files that are written but not staged (R1-1). Variant B's higher raw score comes from a fuller coverage_audit and one more top-level section, not from better-held positions.

### Strengths to Preserve from Base
1. R1-1: the check command has only `--staged` and `--range`, while Tasks 12 and 13 need it on unstaged files (Blocking(Decision)).
2. R1-3: producers before the guard, and a repair that renumbers instead of adding a forward dependency.
3. R1-8 and C-007: slice checks mapped to task groups, with no one-commit-per-task rule.
4. R1-10 and R1-11: the retry-diff fixture and the `--limits` interface.
5. Its candour about evidence: R1-7 says the existing listing code probably works and only the test is missing; F3 does not claim which helper copy this executor loads.

### Strengths to Incorporate from Non-Base Variants
1. From Variant B, R2-11: Task 9 omits the design rule that an absent or directory path is skipped and that the refusal detail is capped at `LIST_CAP`; add both with two tests (Blocking(Missing), agreed by both advocates).
2. From Variant B, R2-5: the reader rule "returns `unavailable`, never `pass`" for lost raw bytes, next to Variant A's four backup-state checks.
3. From Variant B, R2-12: tests of the policy lookup order (sentinel copies, an empty home folder) and of the `E-EVIDENCE-POLICY-MISSING` stop (Medium).
4. From Variant B, R2-9: a stop rule when the branch-history range check refuses an earlier commit of this branch (Medium, conditional).
5. From Variant B, the grade discipline: Medium for the three conditional or test-only points (history, policy tests, CR wording) instead of Blocking.
6. From Variant B, the coverage_audit leads (E-EVIDENCE-CONFLICT code, HOOK_CLASSES, one line per problem, test file names, the vacuous disposable-name clause) as Notes.
7. From Variant B, R2-1: the Task 1 fix that the script derives and prints every limit and Task 2 copies them into the module table.
