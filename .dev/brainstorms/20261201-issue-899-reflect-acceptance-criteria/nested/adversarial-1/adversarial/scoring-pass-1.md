# Scoring pass 1 (V1, V2, V3 scored in that order, as written)

Spot checks run in the repo: ID_REGEX at coverage-mapping.md:211, SKILL.md:284 and :372, panel_lint.py:34 and :187, test_panel_contract_lint.py:110-112 and :227-229, issue-feature-simple.md:19-21, worker-brief.txt:28, contract.py:65-82 and :178-193, test_issue_protocol.py:147-157, bug_report.yml:38-56, input-parse.md:43, design.md:26, SKILL.md:878 and :1919, grader-extensions.md:180. All matched what the variants cite.

## V1 (architect, option E: published criteria block)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Section 2 answers Q1-Q8 one by one |
| C2 | MET | Section 6 table: empty, placeholder, duplicates, fences, reworded block, edited issue |
| C3 | MET | Section 7: slice order, 898 workflow call untouched, 923 follow-up A |
| C4 | MET | Section 6 invariants I1-I6 each pinned by a test; section 7 eval expectations |
| C5 | MET | Section 7 follow-ups A and B; section 5 "must not be duplicated" |
| R1 | MET | Spot checks: :211, :284, panel_lint.py:34, test lines 110/112/227-229, grader-extensions.md:180 all true |
| R2 | MET | Standard-library script, hash check, existing 0.6 containment rule; fits the deterministic constraint |
| R3 | MET | "criteria block", AC-k, check/carry/render used the same way throughout |
| R4 | MET | Minor bump argued once, with the 2.0.0 alternative disclosed in section 7 |
| R5 | MET | Open-issue counts with issue numbers; density and C values per run; line citations |
| S1 | MET | Position, answers, options, design, fit, edge cases, build, risks |
| S2 | MET | Numbered sections with 4.x subsections throughout |
| S3 | MET | Fit (section 5), edge cases (6), build slices (7) and risks (8) are separate |
| S4 | MET | "(section 3)", "(section 4)", "(section 7)" pointers; Q-to-section links |
| S5 | MET | Position, options table with verdicts, chosen design, risks, "what would change my mind" |
| L1 | MET | Exit codes, status words, exact grammar and token boundary rules |
| L2 | MET | Literal block example, `gh issue view` command, three named evals |
| L3 | MET | Each section is introduced by one stated purpose |
| L4 | MET | "E-lite", "carry", and the block terms are defined where first used |
| L5 | MET | Slices 1-3 name files and tests; two follow-ups |
| K1 | MET | Section 8: unciting plans, prompt-injection surface, pin drift, reflect dependency |
| K2 | MET | Template rule plus eval; block treated as quoted data; lint test catches a missed pin |
| K3 | MET | Section 6: invalid gives warning and the 1.9.0 behaviour; script failure gives absent |
| K4 | MET | "If the script fails, status is absent, degraded_components gets criteria-block" |
| K5 | MET | criteria_status in tier_decision.yaml; 30% re-measure trigger; hash check |
| E1 | MET | Section 6: empty (items=0), one criterion, very long items |
| E2 | MET | Hash-checked carry across brainstorm, design, workflow, reflect |
| E3 | MET | multiple-blocks, unclosed, hash mismatch, unsupported-version guards |
| E4 | MET | AC-1 vs AC-10 vs AC-1.2 token boundary; 0.6 containment; contiguous ids |
| E5 | MET | Pass 2 dedup against the block; guard may still fire on long summaries |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 5/5, Risk 5/5, Edge cases 5/5.
**V1 total: 30/30**

## V2 (analyzer, option E: claim extractor, reflect Pass 0 and pinned matcher)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Section 3 answers Q1-Q8 |
| C2 | MET | Section 7: both headings, empty AC section, edited issue, negation limit |
| C3 | MET | Section 8 "Wait for 923"; 898 owns the workflow call |
| C4 | MET | Section 7 targets; eval expects `coverage_pct_criteria: 0.5` |
| C5 | MET | Section 8: complexity-to-depth mapping, pre-filter re-test and bug carry wait for 923 |
| R1 | MET | worker-brief.txt:28 `--depth standard`, SKILL.md:372, panel_lint.py:187, test :112/:229 verified |
| R2 | MET | Scripts under skills/, 0.6 rule kept, stopword list pinned, minor additive fields |
| R3 | MET | Pass 0, block, criteria_shape, AC-n used consistently |
| R4 | MET | Four fields named the same in sections 3, 5 and 8; waiver kept out consistently |
| R5 | MET | Per-gate arithmetic for #915 and #926; 200-run count; file:line cites |
| S1 | MET | Position, root cause, answers, options, design, fit, measures, build, risks |
| S2 | MET | Numbered sections with subsections |
| S3 | MET | Root cause, design, fit, measurement and build are separate |
| S4 | MET | "See section 6", "section 8 names the tests", "(section 2.3)" |
| S5 | MET | Options table with verdicts, chosen design, risks, change-of-mind conditions |
| L1 | MET | Fixed block format and field list; precise counts |
| L2 | MET | Computed densities, concrete block example, named test fixtures |
| L3 | MET | Each section has one job |
| L4 | MET | Defines "labels present", options A-C working definitions, RC1-RC5 |
| L5 | MET | "Build now" list, tests, eval, 923 follow-up |
| K1 | MET | Section 9: tokenizer shift (20 to 25 matches), volatile 2-5 rows, recommend drops step |
| K2 | NOT MET | No mitigation for "design doc append may surprise" or for `/sc:recommend` dropping the step |
| K3 | MET | Script failure does not stop claim; count mismatch logged; append replaces block |
| K4 | MET | Depends on `gh` (already a claim dependency); script failure line in output |
| K5 | MET | Section 7 re-measurement method; `criteria_count_mismatch` in audit.log |
| E1 | NOT MET | Empty is covered; no single-item or maximum handling in the edge cases |
| E2 | MET | Block snapshot, re-claim replace, reflect reads only --spec |
| E3 | MET | Marker count mismatch, fenced marker ignored, stopword "not" hides negation |
| E4 | MET | 0.6 boundary and tie rule tested; AC-n kept out of ID_REGEX; tokenizer shift |
| E5 | MET | Counterfactual per gate: flag, rows 4, 5 and 6 still fire with labels |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 5/5, Risk 4/5, Edge cases 4/5.
**V2 total: 28/30**

## V3 (backend, option C: issue-criteria/1 schema and advisory receipt)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Section 2 answers Q1-Q8 |
| C2 | MET | Section 7: nothing extracted, worker rewrite, old summary, changed body, truncated carrier |
| C3 | MET | Section 8 "Wait for 923"; 898 untouched; section 5 helper dependency |
| C4 | MET | Section 8 slices: "Acceptance is byte equality and exact row sets" |
| C5 | MET | Section 9: broader ID families out of scope; 923 scoring deferred |
| R1 | MET | contract.py:65-82/:178-193, test_issue_protocol.py:147-157, bug_report.yml:38-56 all verified |
| R2 | MET | Standard-library helper, existing REQ- IDs, no gate change, advisory receipt |
| R3 | MET | "issue-criteria/1", declared conditions, carrier, receipt used consistently |
| R4 | MET | Receipt advisory in sections 5 and 7; major-bump trigger stated once |
| R5 | MET | Nearly every claim carries a file:line; measurements marked UNVERIFIED |
| S1 | MET | Position, answers, options, contract, design, fit, failure modes, build, risks |
| S2 | MET | Consistent numbered sections and subsections |
| S3 | MET | Contract, design, fit, failure modes and build are separate |
| S4 | MET | "see section 9", "section 8 names the tests" |
| S5 | MET | Options table, decision, risks, change-of-mind triggers |
| L1 | NOT MET | Vague: "Carry only the relevant matching behavior changes"; dense, hedged "proposed" phrasing |
| L2 | MET | Exact JSON shape, id format REQ-899000001, exit codes 0/2/3/4, seven eval names |
| L3 | MET | Each section has one stated purpose |
| L4 | MET | Option A-C working definitions; `explicit`/`quote-only`/`empty` defined |
| L5 | MET | Five build slices; one linked follow-up after 923 |
| K1 | MET | Section 9: declared is not complete, positional IDs, re-claim friction, body retention |
| K2 | MET | Each risk has a response, for example "preserve it and keep Pass 2" |
| K3 | MET | Section 7 failure modes plus rollback |
| K4 | MET | Missing helper gives `helper-unavailable`; body edited after claim |
| K5 | MET | "Observe after shipping": receipt state, hashes, counts, grouped by source hash |
| E1 | MET | Empty status; 999,999 row cap; duplicates at different positions |
| E2 | MET | Carry verification at every hop; stored body hash and revision stop |
| E3 | MET | Reserved delimiters, ID collision, unclosed fence, malformed metadata rejected |
| E4 | MET | Six-digit ordinals, 999,999 cap, 0.6 containment, unchanged parsed-only coverage |
| E5 | MET | More inferred rows may raise Tier 2 before lowering it; pre-filter unchanged |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk 5/5, Edge cases 5/5.
**V3 total: 29/30**

## Totals

| Variant | Total |
|---|---|
| V1 | 30/30 |
| V2 | 28/30 |
| V3 | 29/30 |
