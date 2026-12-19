# Base Selection

Inputs: three variants (A = reviewer-1 card, B = reviewer-2 card, C = reviewer-3 card), `scoring-quant.md`, two independent qualitative passes (`scoring-qual-pass1-*.json`, `scoring-qual-pass2-*.json`), `scoring-reconciliation.json`, `scoring-record.json`, `debate-transcript.md`. Candidate IDs in original input order: A, B, C (`candidate-inputs.json`). Not blind: each card names the model it was launched on, but the two evaluators were told to ignore model names and read only the cards, the plan and the spec.

## Quantitative Scoring (50% weight)

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC | 0.3 | 0.6154 | 0.2692 | 0.6154 |
| IC | 0.25 | 1.0000 | 0.9655 | 1.0000 |
| SR | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| DC | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| SC | 0.15 | 0.8000 | 1.0000 | 0.8000 |
| quant_score | 1.00 | 0.8546 | 0.7721 | 0.8546 |

Detail: A: tasks covered 16 of 26, claims 12, refs 91/91, concrete 131, vague 0, sections 8; B: tasks covered 7 of 26, claims 29, refs 41/41, concrete 71, vague 0, sections 10; C: tasks covered 16 of 26, claims 24, refs 80/80, concrete 201, vague 0, sections 8

Limits of this layer, stated plainly: the variants are findings lists, so the A.1 metrics are proxies (RC counts the plan tasks a card names or cites, IC counts intra-card contradictions, SC counts top-level keys). SR and DC are 1.0 for all three. RC is lower for B because its saved card keeps only its 5 gap rows and 2 acceptance issues and drops the task numbers of the 33 rows it judged delivered (an orchestrator distillation loss, not a defect of reviewer 2's audit; its raw reply listed them). IC for B is 0.9655: its extraction note states the dropped-row line offsets the wrong way round. The computation is deterministic (`reflect_quant.py`, run twice, identical md5).

## Qualitative Scoring (50% weight): Additive Binary Rubric

Both passes used the 30 stable criterion IDs of `scoring-protocol.md` A.2 for every variant, including INV-1 to INV-5. The generated block below is the single authoritative scoring record: all six dimensions, every claim, evidence and final verdict, dimension subtotals, totals, component and combined scores, the Edge Case Floor Check and the selected ID. It is produced by `validate_scoring.py --render-report` and compared by `--report`; do not edit it.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input is not met in Variant A | No evidence found: checked says 'Not read: plan Tasks 1 to 6 and 24 to 26, the requirements document'; audit reads only Tasks 7 to 24. | MET | Covers all explicit requirements from source input is met in Variant B | checked: 'plan and spec re-read from disk; coverage matrix and the validated inferred rows ... every task's acceptance section'; 38 unmatched rows classified. | NOT MET | Covers all explicit requirements from source input is not met in Variant C | No evidence found: checked lists 'Not checked: requirements sections, the sweep join field, how /sc:implement orders tasks'; spec read only at lines 110-121. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in Variant A | F3: mirror copy with no remaining-time check must stop with `mirror_pending` instead of exceeding the 45-second budget. | MET | Addresses edge cases and failure scenarios is met in Variant B | INF-091: unrelated ledger damage must still allow an answer; 'exit 3 with no append when the required asked line or open set cannot be read'. | MET | Addresses edge cases and failure scenarios is met in Variant C | R3-2: the script runs under `uv run --no-project`, where the package cannot be imported, and tests would not notice. |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in Variant A | F1: 'Task 19 depends only on Task 18 but registers the commands of Tasks 17, 20 and 21'; F4 lists missing Depends-on lines. | MET | Includes dependencies and prerequisites is met in Variant B | INF-115: Tasks 20 and 21 both depend on Task 19 and edit decision_commands.py; fix 'make Task 21 depend on Task 20'. | MET | Includes dependencies and prerequisites is met in Variant C | R3-5 fix: 'Add Task 15 to Task 17; Tasks 8 and 10 to Task 20; Tasks 15 and 20 to Task 21; Task 11 to Task 14'; R3-6 adds Task 19 to Task 23. |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria is met in Variant A | F2 fix: 'Add a check that `superclaude asks repair &lt;source&gt; &lt;dir&gt;` runs and exits 0, 2 or 3'; F3 fix adds an acceptance check. | MET | Defines success/completion criteria is met in Variant B | INF-065 fix: 'test that an exhausted budget starts no further copy'; INF-099 fix: fixtures assert every writable root is temporary. | MET | Defines success/completion criteria is met in Variant C | R3-2 fix: 'Add a check that imports the script with src/ off sys.path'; R3-3: 'the allowlist grows by exactly one read-only template'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in Variant A | checked: 'Not read: plan Tasks 1 to 6 and 24 to 26, the requirements document, real source files.' | NOT MET | Specifies what is explicitly out of scope is not met in Variant B | No evidence found: searched for 'not read', 'not checked', out of scope; only 'Nothing run.' in checked. | MET | Specifies what is explicitly out of scope is met in Variant C | checked: 'Not checked: requirements sections, the sweep join field, how /sc:implement orders tasks.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | No factual errors or hallucinated claims is met in Variant A | F3 claim that Task 12 holds the time check is correct (Task 12 line 172: 'under a time check against the module budget'); citations are line-specific. | MET | No factual errors or hallucinated claims is met in Variant B | INF-065: 'Task 11 covers reader exhaustion' matches plan line 166 (budget_s, behind: True); Makefile:322-330 cited for verify-sync. | MET | No factual errors or hallucinated claims is met in Variant C | R3-1 cites plan:265, plan:276, plan:289 for Task 19/20/21 dependencies; these match the plan's Depends-on lines. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in Variant A | F1 fix: Task 19 registers only `outstanding`; Tasks 17, 20, 21 each register their own command and extend the pinned test. | MET | Technical approaches are feasible with stated constraints is met in Variant B | ACCEPTANCE-01 fix: 'Task 22 runs make sync-dev before make verify-sync; plan line 23 forbids hand edits ... not regeneration'. | MET | Technical approaches are feasible with stated constraints is met in Variant C | R3-3 fix gives the exact template `("-C", "&lt;root&gt;", "worktree", "list", "--porcelain")` because 'a tick runs in /'. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately is met in Variant A | Grades use one scheme throughout: 'Blocking (Decision)', 'Blocking (Missing)', 'Medium'; classifications Necessary deviation/Drift. | MET | Terminology used consistently and accurately is met in Variant B | Every row uses id, status: gap, task, grade, claim, citation, evidence, fix with grades 'Blocking (Missing)' / 'Blocking (Decision)'. | MET | Terminology used consistently and accurately is met in Variant C | Ids R3-1 to R3-8 use the same classification/grade fields: Drift, Blocking (Decision), Blocking (Missing), Medium, Note. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in Variant A | Summary says 'Four findings: three Blocking, one Medium'; F1 to F3 are Blocking and F4 is Medium. | MET | No internal contradictions is met in Variant B | Summary: 5 gaps (INF-065, 091, 098, 099, 115) plus 2 contradictions; gaps and acceptance_issues lists match; 5 + 3 = 8 spans. | MET | No internal contradictions is met in Variant C | Summary lists four defects (Task 19, 16, 3, 22) and R3-1 to R3-4 are the four Blocking entries. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale is met in Variant A | F2 evidence quotes source.md:96, source.md:145, plan:237 and plan:265 for the missing `asks repair` command. | MET | Claims supported by evidence or rationale is met in Variant B | INF-099 evidence quotes source.md:268 'Tests use temporary worktrees and private state directories and never real owner approvals'. | MET | Claims supported by evidence or rationale is met in Variant C | R3-2 evidence: worktree_cleanup.py:32, imports at 37-56, worktrees.md:53, conftest.py:27 'spec_from_file_location'. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in Variant A | Order: summary, deviations F1 to F4 (Blocking before Medium), checked, confidence. | MET | Logical section ordering is met in Variant B | Order: summary, gaps, acceptance_issues, extraction_note, checked, confidence. | MET | Logical section ordering is met in Variant C | Order: summary, Blocking R3-1 to R3-4, Medium R3-5 to R3-7, Note R3-8, checked, confidence. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in Variant A | Every deviation has the same keys: id, task, classification, grade, claim, citation, evidence, fix. | MET | Consistent hierarchy depth is met in Variant B | gaps and acceptance_issues entries share the same flat keys; extraction_note follows the same grade/claim shape. | MET | Consistent hierarchy depth is met in Variant C | All eight deviations share the same keys: id, task, classification, grade, claim, citation, evidence, fix. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in Variant A | Separate fields for claim, citation, evidence and fix; 'checked' and 'confidence' kept apart from findings. | MET | Clear separation of concerns between sections is met in Variant B | Separate lists: 'gaps' (unmatched rows), 'acceptance_issues' (plan contradictions), 'extraction_note' (extraction defect). | MET | Clear separation of concerns between sections is met in Variant C | Each deviation targets one task or defect; 'checked' and 'confidence' are separate from findings. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in Variant A | Finding ids F1 to F4, task field and cross-reference 'folds T1 D1 and D2'; each finding carries a file:line citation. | MET | Navigation aids present is met in Variant B | Stable ids INF-065 to INF-115 and ACCEPTANCE-01/02 tie rows to the coverage matrix; each has a citation line. | MET | Navigation aids present is met in Variant C | Ids R3-1 to R3-8, 'Confirms D1' cross-reference to the earlier card, and a file:line citation on every entry. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in Variant A | Reviewer card with deviations carrying 'classification: Necessary deviation / Drift', grade, citation, fix, checked, confidence. | MET | Follows conventions of the artifact type is met in Variant B | The card is a YAML `card:` with reviewer, persona, summary, gaps, acceptance_issues, extraction_note, checked and confidence, the shape its brief asked a qa reviewer for (variant-2-original.md:1-8); the missing `classification` field is not part of that shape. | MET | Follows conventions of the artifact type is met in Variant C | Reviewer card with 'deviations' using classification 'Drift', grade, citation, evidence, fix, checked, confidence. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language (no "should consider", "might", "as appropriate") is met in Variant A | A search of variant-1-original.md for "should consider", "might", "as appropriate", "as needed", "various", "best practice" finds none; both fixes name exact edits (F4: "Add Task 8 to the Depends-on of Tasks 10 and 20"); the F1 "Alternative:" is a stated option, not a hedge word. | MET | Unambiguous language is met in Variant B | Fixes are exact: 'Add a shared constraint: temporary worktree roots, temporary private state directories, synthetic approval records'. | MET | Unambiguous language (no "should consider", "might", "as appropriate") is met in Variant C | A search of variant-3-original.md for "should consider", "might", "as appropriate", "as needed", "various", "best practice" finds none; R3-6 "Add 'Depends on: Task 19' to Task 23" names an exact edit; R3-2's "either (a) ... or (b) ..." states two concrete options, not hedge words. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in Variant A | F1 names `tests/asks/test_asks.py:747` and the exact commands registered by Tasks 17, 20, 21. | MET | Concrete rather than abstract is met in Variant B | ACCEPTANCE-02: plan:23 'Edit only src/superclaude/, tests/, docs/ and scripts/' versus plan:341-346 artifact path. | MET | Concrete rather than abstract is met in Variant C | R3-3 names tests/engine/test_callsite_static.py:101-111, test_callsite_inventory.py:38 and test_registry_modules.py:56-59. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement is met in Variant A | summary field states: 'Four findings: three Blocking, one Medium'; each claim field states one defect. | MET | Each section has a clear purpose statement is met in Variant B | summary: 'Of the 38 unmatched inferred rows, 33 are delivered by a named task and 5 need plan edits'. | MET | Each section has a clear purpose statement is met in Variant C | summary: 'Four defects would make a check the plan states fail' then names Tasks 19, 16, 3, 22. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in Variant A | No evidence found: 'T1 card', 'D1', 'D3', 'D4' and 'Click' are used in the summary without definition. | NOT MET | Acronyms and domain terms defined on first use is not met in Variant B | No evidence found: 'INF-', 'inferred rows', 'WP6', 'NFR' used with no definition. | NOT MET | Acronyms and domain terms defined on first use is not met in Variant C | No evidence found: 'D1', 'ASK_GIT', 'ASK_ROOT_GIT', 'WP6', 'Decide' used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in Variant A | Each finding has a 'fix' field; F1 and F2 graded 'Blocking (Decision)' / 'Blocking (Missing)' with exact edits. | MET | Actionable next steps or decision points clearly identified is met in Variant B | Every gap has a fix, e.g. INF-098: 'require make test, make lint and make verify-sync after each completed package and at the end'. | MET | Actionable next steps or decision points clearly identified is met in Variant C | R3-2 grade 'Blocking (Decision)' offers options (a) CLI subcommand or (b) stdlib-only prefix compare, plus a required check. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in Variant A | No evidence found: grades give severity only; searched for probability or likelihood per finding; only an overall 'confidence: 0.78'. | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in Variant B | No evidence found: grades give severity only; searched for probability or likelihood; only an overall confidence of 0.92. | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in Variant C | No evidence found: grades give severity only; searched for probability or likelihood; only overall confidence 0.82. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Provides mitigation strategy for each identified risk is met in Variant A | F1 to F4 each include a 'fix:' entry, e.g. F3 'Add to Task 15 a remaining-time check ... and the `mirror_pending` reason token'. | MET | Provides mitigation strategy for each identified risk is met in Variant B | All seven findings carry a 'fix' field, e.g. INF-115 'Add a shared-file serialization constraint'. | MET | Provides mitigation strategy for each identified risk is met in Variant C | R3-1 to R3-8 each carry a 'fix' field, e.g. R3-4 'Task 22 runs `make sync-dev` then `make verify-sync`'. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in Variant A | F3: an exhausted budget must stop with `mirror_pending` and copy nothing further; F2 checks exit codes 0, 2 or 3. | MET | Addresses failure modes and recovery procedures is met in Variant B | INF-091: 'answering succeeds despite unrelated damage; exit 3 with no append when the required asked line or open set cannot be read'. | MET | Addresses failure modes and recovery procedures is met in Variant C | R3-2: script should 'refuse retire on a nonzero exit' of the CLI subcommand; failure when package import is unavailable. |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | Considers external dependencies and their failure scenarios is not met in Variant A | No evidence found: searched for make, uv, git, Makefile, external tools; the card covers only internal task dependencies. | MET | Considers external dependencies and their failure scenarios is met in Variant B | ACCEPTANCE-01: `make verify-sync` fails until `make sync-dev` runs; Makefile:322-330 compares source with generated copies. | MET | Considers external dependencies and their failure scenarios is met in Variant C | R3-2: `uv run --no-project` standard-library-only runtime cannot import superclaude; R3-4: `make verify-sync` fails until `make sync-dev`. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in Variant A | F3 fix: 'add an acceptance check that an exhausted budget copies nothing further'; F2 adds a CLI run check. | MET | Includes monitoring or validation mechanism for risk detection is met in Variant B | INF-099 fix: 'fixtures assert that every writable root is temporary'; INF-065 adds a test that an exhausted budget starts no copy. | MET | Includes monitoring or validation mechanism for risk detection is met in Variant C | R3-2 fix: 'Add a check that imports the script with src/ off sys.path'; R3-3 names the pin tests to update. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | Addresses boundary conditions for collections is not met in Variant A | No evidence found: searched for empty, single, maximum, zero; no collection boundary case is discussed. | NOT MET | Addresses boundary conditions for collections is not met in Variant B | No evidence found: searched for empty, single, maximum, zero; no collection boundary case is raised. | NOT MET | Addresses boundary conditions for collections is not met in Variant C | No evidence found: searched for empty, single, maximum, zero; no collection boundary case is raised. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in Variant A | F4: Tasks 10 and 20 add sites to Task 8's static allowed list and extend its property test without declaring the dependency. | MET | Handles state variable interactions across component boundaries is met in Variant B | INF-115: Tasks 20 and 21 edit decision_commands.py and asks/module.py; design says 'must not run in parallel'. | MET | Handles state variable interactions across component boundaries is met in Variant C | R3-7: decision_adapter.py 'risks becoming a second question-row model beside QuestionRecord'; R3-5 shared decision_store.py edits. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in Variant A | F3: Task 15 calls `copy_mirror` 'with no remaining-time check'; F1: Task 19 registers commands that do not yet exist. | MET | Identifies guard condition gaps is met in Variant B | INF-065: 'Task 15 has no remaining-time check and no `mirror_pending` token'; INF-091: no damage-case guard in Task 20. | MET | Identifies guard condition gaps is met in Variant C | R3-2: tests load the script inside the project env 'and would not notice' the unguarded package import; R3-3 unnamed pin tests. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) is not met in Variant A | No evidence found: pass 2 cites F1's pinned command-list test (tests/asks/test_asks.py:747), which is a set of command names changing as tasks land, not a count, range or off-by-one case; no card line checks a count or an inclusive or exclusive bound. | MET | Covers count divergence scenarios is met in Variant B | extraction_note: constraints dropped because 'cited lines were one line early (source.md:37 to 41, actually quoted at 36 to 40)'. | MET | Covers count divergence scenarios is met in Variant C | R3-3: one test 'pins the asks package to exactly two git calls'; R3-8: range 'lines 22 to 36' too short, should be 22 to 70. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in Variant A | F1: Task 19 registers the commands of Tasks 17, 20 and 21 and pins an 'updated command-list test' that cannot be correct yet. | MET | Considers interaction effects when features or components combine is met in Variant B | ACCEPTANCE-01: editing the source output style interacts with the .claude copy and the plan's rule against editing .claude. | MET | Considers interaction effects when features or components combine is met in Variant C | R3-3: a new `git worktree list` call and ASK_GIT template 'break three engine pin tests Task 3 does not name'. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  | 4/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| A | 24 | 30 | 0.80000000000000004 | 0.85461500000000001 | 0.82730750000000008 |
| B | 26 | 30 | 0.8666666666666667 | 0.77214899999999997 | 0.81940783333333334 |
| C | 26 | 30 | 0.8666666666666667 | 0.85461500000000001 | 0.8606408333333333 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| A | 3/5 | true |
| B | 4/5 | true |
| C | 4/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

C
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated A, B, C; pass 2 evaluated C, B, A. They disagreed on 4 of 90 criterion-variant pairs (A CLR-1, A INV-4, B STR-5, C CLR-1). Each was re-evaluated with both passes' evidence side by side (`scoring-reconciliation.json`): A CLR-1 MET, A INV-4 NOT MET, B STR-5 MET, C CLR-1 MET (a search of the three cards for hedge words from CLR-1 found none). Each re-evaluation overturned one pass: A CLR-1, A INV-4 and C CLR-1 sided with pass 1, B STR-5 with pass 2. This reduces position bias; it does not establish factual correctness.

## Combined Scoring

| Variant | quant | qual (met/30) | combined | invariant met (floor >= 1) | eligible | correctness | disagreements | debate points won |
|---|---|---|---|---|---|---|---|---|
| A | 0.8546 | 0.8000 (24/30) | 0.8273 | 3/5 | True | 5/5 | 2 | 3 |
| B | 0.7721 | 0.8667 (26/30) | 0.8194 | 4/5 | True | 5/5 | 1 | 6 |
| C | 0.8546 | 0.8667 (26/30) | 0.8606 | 4/5 | True | 5/5 | 1 | 7 |

- Top two eligible: C (0.8606) and A (0.8273)
- Margin: 0.0333 (3.33 percentage points); tiebreaker needed: yes
- Tiebreaker result: level 1 (debate performance): C won 7 points, A won 3 (of 22)
- Selected base: Variant C
- Floor suspended: False

## Selected Base: Variant C (reviewer-3 card, refactorer persona)

### Selection Rationale

- Highest combined score among eligible variants; all three variants pass the invariant floor (A 3 of 5, B 4 of 5, C 4 of 5), so none was excluded.
- C and A are inside the 5 percent band on combined score, so the A.4 tiebreaker applied: C won more of the 22 diff points by plurality of winner votes in Round 2 than A (see Margin analysis above); correctness subtotals are 5 of 5 for all three.
- C is also the card that read the most real code (asks, engine, sweep, observe, scripts, tests) and its findings stood up in Round 2 and Round 3.
- Caveat the merge must carry: C raised 3 of the 8 blocking findings (C-001, C-005, C-006; C-001 was also raised by A, C-005 by B), but the three cards found different things. A alone found that no task creates `asks repair` (C-002); B alone found the Task 20 damage rule (C-008), the test-isolation rule (C-010), the per-package gate (C-009) and the Task 25 scope contradiction (C-011); the Round 2.5 probe and Round 3 added the coordinator-own-transcript check for Task 20 (INV-005), which no card raised. The base gives the skeleton; the refactor plan takes the rest.

### Strengths to Preserve from Base

- A-001 (REJECT, L2): `/sc:implement` honours the Depends-on lines and the task numbers as the only ordering (it is not known whether it runs strictly in numbered order or 
- C-005 (BLOCKING, L2): Task 22 runs `make verify-sync` without `make sync-dev`; plan line 23 forbids touching `.claude/`
- C-006 (BLOCKING, L2): Task 16 has `scripts/worktree_cleanup.py` call package code (`decision_store.retire_copy`); the script is standard-library only and runs under `uv run
- C-007 (MEDIUM, L3): Task 3 adds a git template but names only two of the engine pin tests; needs `-C <root>` form
- C-014 (NOTE, L1): Wrong line range for Policy objects in Task 3 (`policy.py:22-36` should reach 70)
- S-002 (NOTE, L1): Classification vocabulary
- X-004 (REJECT, L1): Intra-C: R3-4 and R3-6 cite `source.md:117` for facts that are at `source.md:277` (calibrator found it; fixed in the card file)

### Strengths to Incorporate from Non-Base Variants

#### From Variant A (won points)

- C-001 (BLOCKING, L2): Task 19 registers commands of Tasks 17, 20, 21 that do not exist yet (plan:265, 276, 289)
- C-002 (BLOCKING, L2): No task creates the `asks repair` Click command (source.md:96, 145; plan:237)
- X-001 (BLOCKING, L2): Is the registration of the four commands in Task 19 a defect or delivered work?

#### From Variant B (won points)

- C-003 (BLOCKING, L3): Task 15 has no remaining-time check and no `mirror_pending` token (source.md:215; plan:211)
- C-008 (BLOCKING, L3): Task 20: what an owner answer does when unrelated ledger damage exists (source.md:256)
- C-009 (MEDIUM, L2): Regression gate: design says after every package and at the end (source.md:268); plan line 20 says whole change
- C-010 (BLOCKING, L3): Test-isolation rule (temporary worktrees, private state, no real owner approvals; source.md:268) absent from the plan
- C-011 (MEDIUM, L2): Task 25 writes `./artifacts/worker-contract-patch.md` in the package; plan line 23 limits edits to `src/superclaude/`, `tests/`, `docs/`, `scripts/`
- X-003 (REJECT, L1): Intra-B: the card's own severity column says MEDIUM for findings whose text says Blocking (raw output rows 1, 2, 3, 5, 6, 7); the reviewer gave two di

#### Points with no unique plurality winner (taken from the agreed disposition)

- A-002 (NOTE, L2): A defect in the plan that the design (source.md) itself shares is a defect to fix in the plan only. The design's own WP5 and section 7 list the regist
- C-004 (NOTE, L2): Missing Depends-on lines and shared-file serialization (Tasks 10, 14, 17, 20, 21; source.md:281)
- C-012 (NOTE, L2): Task 23 has no Depends-on line; design orders it after the outstanding command (source.md:277)
- C-013 (NOTE, L2): Task 26 read-first list omits `observe/questions.py` and `observe/adapter.py`; risk of a second question-row model
- S-001 (NOTE, L2): Card organization
- X-002 (NOTE, L2): Grade of the same topic: Tasks that edit one file without an order (shared-file serialization)

Round 3 rules that apply on top of every winner above (the two HIGH invariant closures and the fold-ins): INV-003 the Task 16 fix is a new `asks retire-copy` subcommand that the script reaches through its own command allowlist, run against the script's own checkout (`uv run --project <checkout> --no-sync superclaude asks retire-copy ...`), placed once in `_apply_removal` so `retire` and `prune --apply` both get it; INV-005 `asks answer` must prove the transcript is the coordinator's own before reading it; INV-001, 002, 006, 007, 008 and 015 fold into the fixes of C-001, C-006, C-003, C-010 and C-005.
