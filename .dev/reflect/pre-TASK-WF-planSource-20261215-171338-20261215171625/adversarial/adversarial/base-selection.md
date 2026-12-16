# Base Selection Report

Candidates (original invocation order, `candidate-inputs.json`): variant-1 (reviewer 1, analyzer persona, sonnet class), variant-2 (reviewer 2, qa persona, haiku pin, self-reported GPT-5.5).

## Quantitative Scoring (50% weight)

Deterministic script `tools/quant_metrics.py`; run twice with identical output (`quant-scores.json`). Source requirements are the nine things the reviewer brief asks of a card (audit plan against spec, cite file and line, findings-v2 block, grade by consequence, state what was and was not checked, give a recommendation naming a target, verify claims by reading, review coverage, close with a self-report line). The intra-variant contradiction counts are 0 for variant-1 and 1 for variant-2 (X-004: its table and findings block disagree on severity).

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
| requirement_coverage | 0.30 | 0.7778 (7 of 9) | 0.7778 (7 of 9) |
| internal_consistency | 0.25 | 1.0000 (0 contradictions in 29 claims) | 0.9565 (1 contradiction in 23 claims) |
| specificity_ratio | 0.15 | 1.0000 (28 concrete, 0 vague lines) | 1.0000 (22 concrete, 0 vague lines) |
| dependency_completeness | 0.15 | 1.0000 (no internal references) | 1.0000 (no internal references) |
| section_coverage | 0.15 | 0.6000 (3 of 5 sections) | 1.0000 (5 of 5 sections) |
| **quant_score** | | **0.8733** | **0.9225** |

## Position-Bias Mitigation

Two independent passes of the 30-criterion rubric: pass 1 in input order (variant-1, then variant-2), pass 2 in reverse order, each written to `scoring/pass{1,2}-variant-N.json` and checked by `tools/merge_passes.py` (30 rows each, ids complete). Pass 1 totals: variant-1 23, variant-2 21. Pass 2 totals: variant-1 24, variant-2 19. Disagreements: 3 of 60 criterion-variant pairs (variant-1 COMP-5; variant-2 CORR-2 and RISK-5), resolved by one explicit comparison re-evaluation each (`scoring/reconciliation.json`): COMP-5 MET (the explicit "Not Read" exclusion list is the card's statement of what was out of scope); CORR-2 NOT MET (the card proposes no approach whose feasibility could be judged); RISK-5 NOT MET (it names detection gaps but proposes no monitoring or validation mechanism). Verdicts changed by re-evaluation: 2 (variant-1 COMP-5 from pass 1 NOT MET; variant-2 CORR-2 from pass 1 MET).

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Covers all explicit requirements from the source input (reviewer brief obligations) is met in variant-1 | Section 'What the reviewer checked' lists files read and plan citations compared (net.py, test_sentinel_pins.py, harness.py :561-628, callsites.py); eleven findings F1-F11 audit plan vs spec with spec/plan line citations; a 'findings-v2' block is present; findings carry severity and blocking flags. | NOT MET | Covers all explicit requirements from the source input (reviewer brief obligations) is met in variant-2 | No evidence found - searched 'Sources', 'Notes', 'Failure details': it audits plan vs spec and emits a findings-v2 block, but 'No commands or tests were run' and the only repo file cited is net.py:83-99, so the 'verify repo claims' obligation is not evidenced. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in variant-1 | F2: 'a failed create leaves no job' (remove-then-create); F6: 'A mode-000 directory is both' unreadable and unwritable; F4: no create-disabled option in orca automations create. | MET | Addresses edge cases and failure scenarios is met in variant-2 | F1 failure details: failed replacement after removal; F3: 'one connected, matched terminal passing the identity check, no standing record, a corrupt waiting-state file'. |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in variant-1 | F5: 'Task 9 declares only Depends on: Task 7 ... but its acceptance expects --help to list record and clear, which Task 8 adds; Task 10 and Task 16 inherit the hole.' | NOT MET | Includes dependencies and prerequisites is met in variant-2 | No evidence found - searched 'Deviations', 'Failure details', 'Notes': no task-dependency or prerequisite finding is raised. |
| COMP-4 | Defines success/completion criteria | NOT MET | Defines success/completion criteria is met in variant-1 | No evidence found - searched sections 'What the reviewer checked', 'Findings (prose)', 'Findings block': no overall verdict (pass/fail) or completion condition is stated; only per-finding blocking flags and 'No gate-rule violation found'. | MET | Defines success/completion criteria is met in variant-2 | 'Reviewer verdict: FAIL, three blocking findings and one non-blocking coverage finding. Total deviations 4.' and 'Adherence summary: Spec units audited 48 ... fully adherent 44'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in variant-1 | Re-evaluated with both passes: variant-1 states 'Not Read, so [INFERRED] from the brief's hunks only: tests/cli/test_cli_registration.py :34 and the count 20; the catalogue.md line-15 paths cell; ledger.py:75; orca_worktree.py:718; ccsession :791 and :824' and the calibration notes confirm the list; for a review card, the explicit list of what was excluded from checking is its statement of out-of-scope items. Pass 1 treated it as a verification gap only; the criterion is met by the explicit exclusion list. | MET | Specifies what is explicitly out of scope is met in variant-2 | Notes: 'The no-Coder-edit prohibition is carried by the plan constraints; its unmapped matrix row is not missing work.' and 'The spec allows dropping the simulated scheduled-run test; the plan does so.' |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | No factual errors or hallucinated claims is met in variant-1 | Cited plan lines verified against the plan: F1 lines 194/201 (exists for keyless row), F2 lines 196/203 (failed create leaves no job), F5 lines 150/155 (Task 9 Depends on Task 7 only), F8 lines 73/100, F9 line 260; spec line 347 and 349 quotes match source.md. | MET | No factual errors or hallucinated claims is met in variant-2 | F1: 'the installer treats an absent job as a new creation (net.py:83-99)' matches net.py install_net (existing None -&gt; create_args); plan lines 194/201/196/203 and spec 347/349 quotes match source.md. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in variant-1 | F3 tests feasibility of the plan's policy-pin step: 'shape_ok treats any placeholder word as matching (callsites.py:190-197) ... the test at test_callsite_inventory.py:496-502 then fails'; F4 shows the enabled=False acceptance cannot be met without a disabled option. | NOT MET | Technical approaches are feasible with stated constraints is not met in variant-2 | Re-evaluated with both passes: the F1 failure details trace the recovery path (failed replacement, next install call, enabled-by-default builder at plan lines 180 and 186), which is risk analysis, but the card proposes no approach or fix whose feasibility under stated constraints could be judged (the card has no recommendations section); pass 2 is right that nothing feasible-or-not is stated. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in variant-1 | Same severity vocabulary (MAJOR/MINOR, blocking true/false) in prose and findings-v2 block; prose '(blocking)', '(MAJOR, non-blocking)' match block fields for F1-F11. | NOT MET | Terminology used consistently and accurately throughout is met in variant-2 | No evidence found - searched 'Deviations' table vs 'Findings block': table uses HIGH/MEDIUM and category 'Drift'; block uses CRITICAL/MAJOR and categories data-loss/contradiction/missing-requirement for the same F1-F4. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in variant-1 | Prose and block agree for every finding (F1,F2 blocking true; F3-F7 MAJOR non-blocking; F8-F11 MINOR); no opposing claims found in the card. | NOT MET | No internal contradictions is met in variant-2 | No evidence found - searched 'Deviations' table vs 'Findings block': F1 and F3 are both 'HIGH' in the table but CRITICAL (F1) and MAJOR (F3) in the block; F4 table 'Medium' and 'Drift' vs block MAJOR missing-requirement. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in variant-1 | Each finding states a mechanism and cites lines, e.g. F3: 'harness argv is ("automations","remove",&lt;arg&gt;,"--json") (harness.py:618)'; every block entry has citations with line_start/line_end. | MET | Claims supported by evidence or rationale within the document is met in variant-2 | Table 'Evidence' column cites 'Spec lines 12, 349; plan lines 196, 203'; 'Failure details' gives the mechanism for F1-F3. |
| Subtotal |  | 5/5 |  |  | 2/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in variant-1 | Order: what was checked -&gt; findings prose -&gt; machine findings block -&gt; reviewer self-report; checks precede findings that depend on them. | MET | Logical section ordering is met in variant-2 | Order: verdict -&gt; Sources -&gt; Deviations table -&gt; Failure details -&gt; Adherence summary -&gt; Notes -&gt; Findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in variant-1 | Single level of '##' sections ('What the reviewer checked', 'Findings (prose)', 'Findings block') with flat F1-F11 bullets; no orphaned subsections. | MET | Consistent hierarchy depth is met in variant-2 | '##' sections with one '### Failure details' under Deviations; no orphan subsections. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in variant-1 | Verification record, human-readable findings and the findings-v2 JSON block are separate sections. | MET | Clear separation of concerns between sections is met in variant-2 | Sources, Deviations table, Failure details, Adherence summary, Notes and the findings-v2 block are distinct sections. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in variant-1 | Stable ids F1-F11 cross-reference the prose and the findings-v2 block; findings cite plan lines and REQ ids (refs field). | MET | Navigation aids present is met in variant-2 | Ids F1-F4 link the table, 'Failure details' ('F1: ...', 'F3: ...') and the findings block; 'Sources' lists plan, spec and matrix paths. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in variant-1 | Card has persona/model_class/model header, 'What the reviewer checked', and a ```findings-v2 block with id, severity, blocking, category, lens, claim, refs, citations per the reviewer brief. | MET | Follows conventions of the artifact type is met in variant-2 | Card header (persona/model_class/model), deviations table, and a ```findings-v2 block with id, severity, blocking, category, lens, claim, refs, citations. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in variant-1 | Findings state definite behaviours: 'Task 12 chooses remove-then-create and accepts that a failed create leaves no job'; uncertainty is labelled explicitly ('[INFERRED]'). | MET | Unambiguous language is met in variant-2 | Findings state definite conditions ('the answer step can write the first record, then the alert step reads the corrupt file'); only the Notes hedge once ('can reasonably be read as applying to that task's branch'). |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in variant-1 | F10-style and other findings name files, lines and argv, e.g. 'bind_run takes a Budget argument (probes.py:482) ... discover_project_run() takes no runner (relay.py:244)'. | MET | Concrete rather than abstract is met in variant-2 | Names a concrete input combination for F3 and cites 'plan lines 106, 115, 123; spec line 85' and 'src/superclaude/cli/asks/net.py:83-99'. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-1 | Sections 'What the reviewer checked' (what was read, what held, what was inferred), 'Findings (prose)', 'Findings block' each have one obvious purpose. | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-2 | 'Sources' (inputs), 'Deviations' (findings table), 'Adherence summary' (counts), 'Notes' (what was read and not run) each have one clear purpose. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is met in variant-1 | No evidence found - searched 'What the reviewer checked' and 'Findings (prose)': ASK_CONTROL, shape_ok, bind_run, G11, install_net, 'ask-net', 'Run rule' are used without definition. | NOT MET | Acronyms and domain terms defined on first use is met in variant-2 | No evidence found - searched all sections: 'Drift', 'Blocking (Safety)/(Decision)', 'identity_mismatch_suspected', 'coverage matrix', 'exists' and 'standing record' are used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in variant-1 | Blocking flags on F1/F2 ('Correcting this changes a required behaviour and an acceptance check'); F8: 'scope the assertion to the no-terminal branch'; F10 names the missing method. | MET | Actionable next steps or decision points clearly identified is met in variant-2 | 'Reviewer verdict: FAIL, three blocking findings and one non-blocking coverage finding'; each deviation labelled 'Blocking (Safety)' or 'Blocking (Decision)'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is met in variant-1 | No evidence found - searched 'Findings (prose)' and 'Findings block': severities (impact) are given for F1-F11, but no probability or likelihood is assessed for any risk. | NOT MET | Identifies at least 3 risks with probability and impact assessment is met in variant-2 | No evidence found - searched 'Deviations', 'Failure details': severity (impact) is given, but no probability or likelihood is assessed. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is met in variant-1 | No evidence found - searched 'Findings (prose)': only F8 states a fix; F1-F7, F9-F11 state the problem without a mitigation. | NOT MET | Provides mitigation strategy for each identified risk is met in variant-2 | No evidence found - searched 'Deviations', 'Failure details': findings state what diverged but no mitigation or fix is offered for F1-F4. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in variant-1 | F2: plan 'accepts that a failed create leaves no job'; quotes spec F4 recovery requirement: 'create or verify the new job before the old one is removed, or stop with the old job intact'. | MET | Addresses failure modes and recovery procedures is met in variant-2 | F1: 'after a failed replacement the plan relies on the next ordinary install call to recreate the missing job ... recovery can turn on a job that was off, contrary to spec line 183.' |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in variant-1 | F1: 'If real Orca omits reuseSession when it is false, an old fresh-session job never reaches needs-migration'; F4: orca automations create may have no create-disabled option; F3: 'only if Orca offers' another removal shape. | MET | Considers external dependencies and their failure scenarios is met in variant-2 | F1 covers Orca automation removal followed by failed creation; Notes: 'A search under .dev found no automation-help capture; the reviewer did not claim a create-disabled option is unavailable.' |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in variant-1 | 'Citations that held' vs 'Not Read, so [INFERRED]' record separates verified from unverified claims; F10 flags the missing baseline method for the test-failure comparison. | NOT MET | Includes monitoring or validation mechanism for risk detection is not met in variant-2 | Re-evaluated with both passes: F4 and F3 identify missing detection (a coverage matrix with no rows for the migration repairs; no planned acceptance test combining the conditions) but the card proposes no monitoring or validation mechanism of its own, and states 'No commands or tests were run, no live Orca state checked'; naming a gap is not including a mechanism. |
| Subtotal |  | 3/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is met in variant-1 | No evidence found - searched 'Findings (prose)' and 'Findings block': F7 'handle-less list' is a missing field, not an empty/single/maximum collection boundary. | NOT MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is met in variant-2 | No evidence found - searched 'Deviations', 'Failure details': F3's single matched terminal is a state combination, not an empty/single/maximum boundary analysis. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in variant-1 | F6: Task 1 maps unreadable state directory to unknown/exit 0 while Task 7 exits 3; 'Task 6 does not say what happens when the waiting-state write fails'; F8: Task 4 writes the first-seen record while Task 5 asserts 'the function' writes no file. | MET | Handles state variable interactions across component boundaries is met in variant-2 | F3: 'The answer step writes the first record, then the alert step reads the corrupt file; returning unknown afterwards cannot undo the write.' |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in variant-1 | F4: no outcome when create has no disabled option; F7: Task 4 never pins unknown for a handle-less list; F6: write-failure of the alert step unstated. | MET | Identifies guard condition gaps is met in variant-2 | F2: absent session-reuse field treated as unchanged ('exists') against spec 'a missing reuseSession counts as not reused'; F1: nothing retains the deleted job's disabled setting. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) is met in variant-1 | No evidence found - searched 'Findings (prose)' and 'Findings block': the only count mentions ('the count 20', 'five commands') are citation checks, not divergence analysis. | NOT MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) is met in variant-2 | No evidence found - searched 'Adherence summary', 'Deviations': counts (48 units, 44 adherent) are tallies, not divergence analysis. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in variant-1 | F3: removal template with an id placeholder combined with shape_ok placeholder matching admits the harness argv and fails test_callsite_inventory.py:496-502; F5: Task 9 acceptance interacts with Task 8 registration. | MET | Considers interaction effects when features or components combine is met in variant-2 | F1: removal-then-create combined with the enabled-by-default argument builder can recreate a disabled job as enabled; F3: answer step + alert step + corrupt state file. |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 24 | 30 | 0.80000000000000004 | 0.87333300000000003 | 0.83666649999999998 |
| variant-2 | 19 | 30 | 0.6333333333333333 | 0.92246399999999995 | 0.77789866666666663 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 3/5 | true |
| variant-2 | 3/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1
<!-- END VALIDATED SCORING -->


## Margin analysis

**Margin**: 0.0588 (5.9 percentage points, above the 5% threshold).
**Tiebreaker applied**: No (top two differ by 0.05 or more). For the record, debate points won in Step 2: variant-1 11, variant-2 10, ties and both-valid 5 (`debate-wins.json`), and variant-1 has the higher correctness count (5 against 2), so the levels of the tiebreaker would also have favoured variant-1.

**Scoring record validation**: rendered with `validate_scoring.py --render-report --candidates` (exit 0), then validated against this assembled report with `--report` and the unchanged original candidate manifest; its stdout is saved as `validated-scoring.json`.

## Selected Base: Variant 1 (reviewer 1, analyzer persona, sonnet class)

### Selection Rationale

Variant-1 ranks first on the combined score (0.8367 against 0.7779) and is eligible (invariant subtotal 3, above the floor of 1). It raised both blocking findings of the plan (Task 12 remove-then-create against spec repair F4; the missing `reuseSession` rule against spec repair F2), and a wider set of non-blocking defects (Task 11 fallback, Task 9 dependency, exit-code seam, handle-less terminal list), discloses what it read and did not read, and has one consistent severity scheme. Its weaknesses were conceded in the debate: the `shape_ok` mechanism claim in its F3 is wrong (tests/engine/callsites.py:190-197), its F5 claim that Task 16 inherits the missing dependency is wrong (plan line 250), F9 is weak, and it missed that a failed recovery recreates the job enabled and the Task 10 policy contradiction.

### Strengths to Preserve from Base

1. The "what was checked / what held up / not read" disclosure (S-002, C-014).
2. Both blocking findings with their spec citations (C-001, C-002) and the non-blocking findings F4 to F7 and F10 (C-004 to C-007, C-010).
3. A single severity scheme (S-003).

### Strengths to Incorporate from Non-Base Variants

1. From Variant 2: the recovery-path harm of blocking finding 1, a failed migration leaves no job and the next `install-net` run recreates it through `create_args(workspace)` whose default is `--enabled` (net.py:87-89, :52), against source.md:183 (C-001, U-007).
2. From Variant 2: the write-before-read order of the first-seen record and the state file, graded Medium (C-012, X-001); the coverage-matrix gap as a Note (C-013).
3. From the debate (Round 2, both advocates): the Task 10 policy contradiction (`bind_run` and `discover_project_run` run under other policies) as a Medium finding; C-003 reduced to a Note about the removal template's id pattern.
4. From the invariant probe (INV-001 to INV-011): INV-001 to INV-003 are folded into the two blocking findings as repair conditions (the existing disabled-job test and plan line 204, the whole-reply guard of plan line 194, the old job's id and duplicate-name behaviour); INV-004 to INV-006 and INV-011 become Medium or Note items.
5. Corrections to the base: drop F3 as written, F5's claim about Task 16 and F9; keep the reviewer-identity mismatch of variant-2 as a provenance flag, not a plan finding.
