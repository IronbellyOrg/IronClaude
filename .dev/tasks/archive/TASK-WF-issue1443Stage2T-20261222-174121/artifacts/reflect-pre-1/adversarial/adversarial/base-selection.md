# Base Selection Report

Candidates (original input order, saved before evaluation in `candidate-inputs.json`): `variant-1-original` (reviewer-1 card, sonnet class, analyzer) and `variant-2-original` (reviewer-2 card, haiku class, qa).

## Quantitative Scoring (50% weight)

Computed from the card text by grep counts (command and raw counts recorded below); no model judgement except the topic matching for requirement coverage, which is listed requirement by requirement.

| Metric | Weight | variant-1-original | variant-2-original |
|--------|--------|-------------------|-------------------|
| requirement_coverage | 0.30 | 0.80 (REQ-1443003 and REQ-1443004 by ID; REQ-1443001 and REQ-1443002 by topic, "A settled row whose contract d3 reason is worktree not readable stays unread. gone_only needs the exact removed text"; REQ-1443005 ask/relay: no match) | 0.80 (REQ-1443003 by ID; REQ-1443001 by topic, INF-005/INF-009 "not merely seeding", "watcher completeness rules"; REQ-1443004 by topic, INF-003 "read failures, missing evidence"; REQ-1443005 by topic, INF-003/INF-009 "ask behavior", "ask handling"; REQ-1443002 removed worktree: no match) |
| internal_consistency | 0.25 | 1.00 (0 internal contradictions; verdict count matches findings and block) | 1.00 (0 internal contradictions; header count matches findings and block) |
| specificity_ratio | 0.15 | 0.875 (42 concrete of 48 substantive lines; 0 vague-indicator lines) | 0.6833 (41 concrete of 60 substantive lines; 0 vague-indicator lines) |
| dependency_completeness | 0.15 | 1.00 (F1-F4 references all resolve) | 1.00 (F1-F5, INF-001 to INF-010 and "See F2/F3/F4" all resolve) |
| section_coverage | 0.15 | 0.5714 (4 H2 of max 7) | 1.00 (7 H2) |
| **quant_score** | | **0.8569642857142857** | **0.8925** |

Specificity note: the formula `concrete / (concrete + vague)` gives 1.0 for both cards because neither has a vague-indicator line, so the A.1 table definition `concrete / total substantive statements` was used to keep the metric discriminating. Counts came from `grep -Ev '^(#|```|\s*$|\|---)'` (substantive lines) and a further `grep -Ec '[0-9]|`'` (concrete lines) over each variant file.

## Position-Bias Mitigation

Pass 1 evaluated variant-1-original then variant-2-original; pass 2 evaluated them in reverse order. Both passes were run by the orchestrator (judge) and are recorded in full in `scoring-record.json`. Disagreements were re-evaluated with both passes' evidence side by side; the re-evaluation verdict is final.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| RISK-5 | variant-1-original | MET | NOT MET | DISAGREE | MET (the NEXT re-review plus F2's named detection check count as a validation mechanism for a review card) |
| COMP-1 | variant-2-original | MET | NOT MET | DISAGREE | NOT MET (REQ-1443002 is never judged) |
| CORR-3 | variant-2-original | MET | NOT MET | DISAGREE | MET (MAJOR with blocking false is the findings-v2 encoding of Medium) |
| INV-4 | variant-2-original | MET | NOT MET | DISAGREE | MET (the exact triple count versus the old multiple-of-three rule is a count-divergence check) |

Disagreements re-evaluated: 4
Final verdicts changed from pass 1: 1 (COMP-1, variant-2-original)

## Scoring record validation

Render command: `uv run --no-project --no-sync python -I ~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py <artifacts>/scoring-record.json --candidates <artifacts>/candidate-inputs.json --render-report`, exit 0. The block below is its stdout, unedited. Final gate: the same script with `--report <artifacts>/base-selection.md`; its stdout is saved as `validated-scoring.json` (result recorded in `return-contract.yaml`).

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements is not met in Variant 1 | No evidence found for REQ-1443005 (ask detection and relay): searched In plain words, What I checked, Findings, Findings block; grep for ask/relay finds nothing | NOT MET | Covers all explicit requirements is not met in Variant 2 | Re-evaluated with both passes: INF rows and ask coverage exist, but REQ-1443002 (a finished dispatch with a removed worktree does not block seeding, source.md:64) is never judged; the card names REQ-1443003 only |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Edge cases and failure scenarios are met in Variant 1 | What I checked, Task 2: 'The odd-count case (b"a.txt\\0filter\\0") is still refused'; 'Failing closed on an empty tracked entry' | MET | Edge cases and failure scenarios are met in Variant 2 | Acceptance-check audit, Task 2: 'Existing filter tests use complete attribute triples, including the two-path binary-input case' |
| COMP-3 | Includes dependencies and prerequisites | MET | Dependencies and prerequisites are met in Variant 1 | What I checked, Task 1: 'The only other _git caller is src/superclaude/cli/sweep/commands.py:534'; 'GitFake.__call__ (tests/sweep/conftest.py:78) is the only probes._git stand-in' | MET | Dependencies and prerequisites are met in Variant 2 | F1: 'The current file has no module-level import of probes; its import is inside the method at tests/sweep/conftest.py:78-79' |
| COMP-4 | Defines success/completion criteria | MET | Success/completion criteria are met in Variant 1 | DONE/NEXT table: 'The planner fixes Task 4's second test and Task 5's acceptance reason, then the plan is re-reviewed.' | MET | Success/completion criteria are met in Variant 2 | DONE/NEXT table: 'Repair the three blocking findings before executing the plan.' |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | Explicit out-of-scope statement is not met in Variant 1 | No evidence found: searched all sections; only 'I did not call codegraph (stale index)', a tool limit, not a scope boundary | MET | Explicit out-of-scope statement is met in Variant 2 | Header: 'Review scope: Plan before execution, not an implementation diff.'; Review limits: 'No files were changed, and no tests or commands were run.' |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors is not met in Variant 1 | What I checked, Task 1: 'Adding limit to it is enough' is false: conftest.py:78-79 imports probes inside the method, so limit=probes.OUTPUT_LIMIT raises NameError (debate X-003, conceded by the V1 advocate) | NOT MET | No factual errors is not met in Variant 2 | F3 says 'The specification explicitly includes sync verification in the validation work' but source.md:27 is inside the unmeasured effort-estimate block (source.md:21-22); INF-008 rated 'Covered' although Task 4's second test cannot pass (debate C-001, conceded) |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Feasible technical approaches are met in Variant 1 | F1 fix: 'create zz-last.dat on disk, add it to the index, and make it stat-dirty before the control'; F2 fix: enforce OUTPUT_LIMIT in the stand-in or remove the sentence | MET | Feasible technical approaches are met in Variant 2 | F1: 'make the constant available when defining the method or choose a default that does not require that import'; F4: 'make its replacement reader reject oversized attribute calls' |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Consistent terminology is met in Variant 1 | F1-F4 use blocking/minor consistently in prose, verdict line and findings-v2 block (MAJOR blocking true; MINOR blocking false) | MET | Consistent terminology is met in Variant 2 | Re-evaluated with both passes: the findings-v2 schema allows only CRITICAL, MAJOR or MINOR, so MAJOR with blocking false is the schema's encoding of a Medium finding; the prose and block agree once the schema is read |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in Variant 1 | Verdict 'Two blocking findings (F1, F2) and two minor notes (F3, F4)' matches Findings 1-4 and the block; IC metric 1.0 | MET | No internal contradictions is met in Variant 2 | Header 'Three blocking findings and two non-blocking findings' matches F1-F3 blocking and F4-F5 non-blocking in prose and block; IC metric 1.0 |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence is met in Variant 1 | Every finding cites lines: F1 test_git_config_hole.py:92-96, 73-76, 176-183; F2 probes.py:1389-1399; F3 plan line 95; F4 test_git_config_hole.py:49-57 | MET | Claims supported by evidence is met in Variant 2 | F1 conftest.py:78-79, plan 34-42; F2 probes.py:438-448, source.md:18-19; F3 source.md:27, plan 108-111; F4 probes.py:1389-1399; F5 source.md:43-51 |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in Variant 1 | Order: verdict, In plain words, What I checked, Findings, Findings block | MET | Logical section ordering is met in Variant 2 | Inputs, Blocking findings, Non-blocking findings, Independent assessment, Acceptance-check audit, Review limits, Findings block |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy is met in Variant 1 | One H1 then four H2 sections; bullets nest under task labels; no orphaned headings | MET | Consistent hierarchy is met in Variant 2 | H1 then H2 sections with H3 per finding under Blocking and Non-blocking; no orphaned H3 |
| STR-3 | Clear separation of concerns between sections | MET | Separation of concerns is met in Variant 1 | 'What I checked, and what held up' is separate from '## Findings' | MET | Separation of concerns is met in Variant 2 | Separate '## Blocking findings' and '## Non-blocking findings' sections and a separate audit |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids are met in Variant 1 | Verdict line cross-references F1-F4; each finding id matches its findings-v2 JSON id | MET | Navigation aids are met in Variant 2 | Assessment table rows cross-reference findings: 'See F2', 'See F3'; audit cites 'as described in F1', 'F4' |
| STR-5 | Follows conventions of the artifact type | MET | Artifact conventions are met in Variant 1 | Has DONE/NEXT table, '## In plain words' with Background / What each answer does / Risks, and the findings-v2 block with reviewer_model_self_report | NOT MET | Artifact conventions are not met in Variant 2 | No evidence found of the '## In plain words' opening (Background / What each answer does / Risks) required for review reports; searched all H2 sections |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in Variant 1 | Vague-indicator grep count 0; findings use definite statements ('cannot pass as written') | MET | Unambiguous language is met in Variant 2 | Vague-indicator grep count 0; e.g. 'Following that instruction raises NameError' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete language is met in Variant 1 | 42 of 48 substantive lines carry numbers or code identifiers, e.g. '90,000 paths of 100 bytes is about 9.09 MB' | MET | Concrete language is met in Variant 2 | Findings name files, line ranges and exact mechanisms, e.g. 'Python evaluates default arguments when defining the method' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Section purpose is met in Variant 1 | Headings state purpose: 'What I checked, and what held up', 'Findings', 'Findings block' | MET | Section purpose is met in Variant 2 | Headings state purpose: 'Inputs', 'Blocking findings', 'Acceptance-check audit', 'Review limits' |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Terms defined on first use is not met in Variant 1 | No evidence found: 'stat-dirty', 'check-attr', 'MiB' and 'REQ-1443003' are used without definition (Findings F1, What I checked) | MET | Terms defined on first use is met in Variant 2 | Assessment table gives a plain 'Requirement meaning' column beside each INF identifier; prose uses plain terms such as 'replacement Git reader' and 'attribute triples' |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps are met in Variant 1 | F1 'Fix: create zz-last.dat on disk...'; F2 'Either the stand-in must enforce ... or the sentence must go'; NEXT row | MET | Actionable next steps are met in Variant 2 | F1 'The plan must make the constant available...'; F3 'The final validation must include an observable sync-verification result'; NEXT row |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Three risks with probability and impact is not met in Variant 1 | No evidence found: the Risks line names misleading tests but gives no probability; searched In plain words and Findings | NOT MET | Three risks with probability and impact is not met in Variant 2 | No evidence found of probability ratings; searched Blocking findings, Non-blocking findings, Review limits |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Mitigation per identified risk is met in Variant 1 | Each blocking risk has a fix: F1 'Fix: create zz-last.dat on disk...', F2 two alternative fixes | MET | Mitigation per identified risk is met in Variant 2 | Each finding ends with a remedy, e.g. F4 'Narrow the claim ... or make its replacement reader reject oversized attribute calls' |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Failure modes and recovery are met in Variant 1 | F1: 'the marker never appears and the control fails with "control failed"'; F2: 'The test passes on the old code' | MET | Failure modes and recovery are met in Variant 2 | F1: 'raises NameError while loading the test configuration, so Task 1's acceptance command cannot collect its tests' |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | External dependency failure is met in Variant 1 | F1 names Git behaviour: 'Git only does that for a tracked file that exists on disk and is stat-dirty'; 'A missing file is reported as deleted' | MET | External dependency failure is met in Variant 2 | F1 rests on Python's default-argument evaluation; F2 on subprocess buffering: 'A child can therefore produce substantially more than 64 MiB before the check rejects it' |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Validation mechanism for risk detection is met in Variant 1 | Re-evaluated with both passes: the NEXT row names a re-review of the fixed plan, which is the validation step for a plan review card; F2 also names the check that would detect the risk (a stand-in that 'must enforce the default OUTPUT_LIMIT ... and assert batch sizes') | MET | Validation mechanism for risk detection is met in Variant 2 | Review limits: 'Runtime claims, real-Git fixture behavior and final compatibility remain unverified'; audit names which checks are observable per task |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Collection boundary conditions are met in Variant 1 | Task 2: 'each return exactly one triple per path', odd-count case refused, empty tracked entry fails closed | MET | Collection boundary conditions are met in Variant 2 | Audit, Task 2: 'complete attribute triples, including the two-path binary-input case, so the stricter triple-count rule does not inherently break those cited tests' |
| INV-2 | Handles state variable interactions across component boundaries | MET | State interactions across components are met in Variant 1 | Task 3: 'Budget binds time.monotonic as a default argument (probes.py:198), so patching probes.time.monotonic moves only the new deadline' | MET | State interactions across components are met in Variant 2 | F1: method-local import versus class-definition-time default evaluation in tests/sweep/conftest.py:78-79 |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Guard condition gaps are met in Variant 1 | F2: 'The test replaces probes._git, so no 8 MiB bound applies' (missing size guard in the stand-in) | MET | Guard condition gaps are met in Variant 2 | F4: 'Its replacement Git reader returns attribute triples for however many paths it receives, without enforcing an output limit or asserting batch sizes' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Count divergence is met in Variant 1 | Task 1: '64 * MIB is 67108864'; F3: ls-files reply 'about 10 MB, at 90,000 entries of about 111 bytes' fails before check-attr | MET | Count divergence is met in Variant 2 | Re-evaluated with both passes: the audit's check that the new exact count (three fields per path) still matches the existing fakes that the old multiple-of-three rule accepted is a count-divergence check |
| INV-5 | Considers interaction effects when features or components combine | MET | Interaction effects are met in Variant 1 | Task 2: 'Batched stdin joins to the same bytes, so test_tracked_paths_reach_check_attr_byte_for_byte still passes' | MET | Interaction effects are met in Variant 2 | F4: 'The current one-call implementation can consume that response and produce the expected read row' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 25 | 30 | 0.83333333333333337 | 0.85696428571428573 | 0.84514880952380955 |
| variant-2-original | 26 | 30 | 0.8666666666666667 | 0.89249999999999996 | 0.87958333333333338 |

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

## Combined Scoring

The authoritative component and combined scores are in the validated block above. Margin analysis only:

**Margin**: 3.44 percentage points between the two combined scores (below the 5% threshold)
**Tiebreaker applied**: Yes, level 1 (debate performance). From the Step 2 scoring matrix in `debate-transcript.md`: variant-2-original won 6 diff points (S-003, C-002, C-003, C-008, X-002, X-003), variant-1-original won 3 (S-002, C-001, C-006); 6 neither, 2 unresolved. The point counts are not within 5% of each other, so level 1 decides and levels 2 and 3 are not used. Both candidates pass the invariant floor (5/5 each).

## Selected Base: variant-2-original (reviewer-2 card, haiku:qa)

### Selection Rationale

The two cards are close (combined scores within 5%), so the debate decides: variant-2-original won twice as many debate points. Its decisive wins are the `GitFake` default-argument defect (C-003, X-003), which the variant-1 card had called fine and its own advocate conceded, and the correct non-blocking grade for the Task 5 batching claim (C-002, X-002). Its structure (separate blocking and non-blocking sections, a per-requirement table and a per-task audit) also holds more of what the merged card needs. Its weaknesses are real and are fixed in the merge, not inherited: two of its three blocking grades did not survive the debate (bounded reading, sync verification), it missed the Task 4 positive-control defect, and it lacks the plain-words opening.

### Strengths to Preserve from Base

1. F1 (`GitFake` `limit=probes.OUTPUT_LIMIT` with a method-local import raises `NameError` at conftest load) as a blocking finding with its citations.
2. F4 (Task 5 batching sentence false) with its non-blocking grade and its note that Tasks 3 and 4 pin batching.
3. The independent per-requirement assessment table and the per-task acceptance-check audit, with the four rows the debate corrected (INF-001, INF-007, INF-008, INF-010).
4. The review-limits statement (nothing run, runtime unmeasured).

### Strengths to Incorporate from Non-Base Variants

1. From variant-1-original, Findings F1 and the Task 4 bullet of What I checked: the Task 4 second-test positive-control defect (blocking), narrowed per the debate (drop "the helper cannot add the extra tracked path").
2. From variant-1-original, Findings F2: the exact mechanism showing the old code passes Task 5 (`probes.py:1389-1399`), merged into base F4, plus its distinct citations.
3. From variant-1-original, Findings F3: the Task 4 old-code failure is the `ls-files` reply, not `check-attr` (MINOR).
4. From variant-1-original, In plain words and What I checked: the plain-words opening and the line-cited positive checks of Tasks 1, 2, 3 and 5, narrowed so they no longer say the `GitFake` change "is enough".
