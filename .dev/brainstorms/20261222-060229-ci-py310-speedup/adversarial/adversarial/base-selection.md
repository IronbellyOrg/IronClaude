# Base Selection Report

Blind comparison: variants are named A, B and C; the mapping to model and persona is in `return-contract.yaml` only.

## Quantitative Scoring (50% weight)

# Quantitative layer (scoring-protocol A.1), variants A, B, C

Script: `.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/scoring/quant.py` (rules in its header). Output: `quant.json`. Two runs of `uv run --no-project python -I quant.py` gave byte-identical output.

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC Requirement Coverage | 0.30 | 0.8750 | 1.0000 | 1.0000 |
| IC Internal Consistency | 0.25 | 0.9862 | 0.9934 | 1.0000 |
| SR Specificity Ratio | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| DC Dependency Completeness | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| SC Section Coverage | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| **quant_score** | | **0.9591** | **0.9984** | **1.0000** |

## RC
- Source set used: 8 items from the seed brief: the 4 ids REQ-1420001..REQ-1420004 plus its 4 Success Criteria bullets (the seed text itself names only REQ-1420002 to 004; the id set of four was fixed by the task).
- Id rule: exact string found in the variant. All three variants hit all 4 ids (each quotes them in section 10).
- Bullet rule: a bullet counts if one 3-word window of it (at least 2 non-stopword words) appears as 3 consecutive words in the variant.
- A: 7/8. It misses the regression-gate bullet (`make test`, `make lint`, `make verify-sync`; 0 of 11 windows found). B: 8/8. C: 8/8.

## IC
- IC = 1 - internal contradictions / scorable claims. Claims = statements with a concrete indicator and no vague indicator: A 145, B 152, C 46.
- Contradictions counted are same-variant only, from the diff-analysis X rows: A 2 (X-006 the 0.5 to 0.9 s per run figure against 402 s; X-008 ledger actions "drop, merge, move" against S-03 "fewer runs"), B 1 (X-006 "about 4 minutes" against 402 worker-seconds), C 0.
- X-001 (B), X-002, X-003, X-004, X-007 are cross-variant disagreements. X-005 and X-001 are claims contradicted by the repo (A and B for X-005, B for X-001), not internal conflicts, so they are not in IC. Sensitivity if they were counted: A 0.9793, B 0.9803, C 1.0000 (`ic_if_external_errors_counted` in the JSON).
- A manual pass over the three variants found no further internal conflict (the arithmetic in A and B checks out).

## SR
- Formula block of A.1: concrete / (concrete + vague), counted over statements. Statements: non-heading, non-frontmatter lines, table rows as one statement, other lines split into sentences, minimum 5 words (A 299, B 301, C 278).
- Concrete = digit (ids like FR-001 removed first), backtick span, URL, named entity from a fixed list, or a threshold word. Vague = the A.1 word list.
- A: 145 concrete, 0 vague. B: 152, 0. C: 46, 0. No statement contains an A.1 vague word, so SR is 1.0 for all three.
- A.1 also words SR as concrete statements over all substantive statements. That reading (not used for the score) gives A 0.485, B 0.505, C 0.166 (`sr_alt_concrete_over_substantive`).

## DC
- References: ids FR, NFR, S, D, G, R, B (occurrences other than their definition line) plus "section N" mentions. REQ ids and URLs are excluded as external.
- A: 141/141 resolved (119 id references, 22 section references). B: 128/128 (110 + 18). C: 18/18 (18 id references, no section references).
- Definition = bold id at line start, heading id, table first cell, or "- G1." bullet. No unresolved reference in any variant.

## SC
- H2 headings: A 10, B 10, C 10; max 10, so all 1.0. All three have the same ten sections.

## Limits
These counts cannot see: whether a statement is true (the repo contradictions X-001 and X-005 are invisible), whether a requirement is covered in substance rather than by shared words or ids, vague wording outside the short A.1 word list (so SR is saturated at 1.0), prose-level contradictions without a flagged X row, and references by term or name ("see the ledger"). C is penalised by nothing here although it states fewer numbers (46 claims against 145 and 152), because IC and SR are ratios; C's score rests on the zero contradiction count, and its IC and SR values are the least informative of the three.

## Qualitative Scoring (50% weight) - Additive Binary Rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Covers all explicit requirements from source input is met in Variant A | Section 10 maps REQ-1420001 to REQ-1420004 to FR-010, FR-012, FR-013, FR-015, section 7 and S-01 to S-10; owner ROI quote is in section 7; regression gate and serial hook file are FR-007. | MET | Covers all explicit requirements from source input is met in Variant B | Section 10 maps REQ-1420001 to REQ-1420004 to FR-003..FR-014, section 6, section 7, S-01..S-10; also the brief's regression gate (make test, make lint, make verify-sync) in the closing paragraph. | MET | Covers all explicit requirements from source input is met in Variant C | Section 10 maps each of REQ-1420001 to REQ-1420004 to FR-001..FR-012, NFR-001/002/005, the ledger rules and the ten portfolio entries; FR-011 covers make test, make lint, make verify-sync; FR-007 the serial hook lane. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in Variant A | Section 8 risk table (stale timing data, silent never-run test, flaky timing tests, required check stops reporting); FR-005 new test file with no timing data; NFR-006 stale file still passes completeness check. | MET | Addresses edge cases and failure scenarios is met in Variant B | Section 8 risks R1-R13 (flaky timing tests, queued shards, stale durations, lanes overlap not exact, serial file picked up by a shard, single noisy baseline); NFR-008 failure signal kept. | MET | Addresses edge cases and failure scenarios is met in Variant C | S-02 risk 'stale timings, new tests, empty shards, matrix-axis multiplication'; NFR-010 'successful, failed, skipped, cancelled and incomplete candidate jobs produce the intended overall result, not a false green'; section 8 risks. |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in Variant A | FR-008 'make sync-dev before pytest' (89 files read mirrors); NFR-001 uv.lock and dependency_baseline.txt; section 5 'S-03 and S-04 land first' before S-02; section 1 repo facts. | MET | Includes dependencies and prerequisites is met in Variant B | NFR-005 uv.lock and dependency_baseline.txt, 'Preferred order: no new package, then a workflow-only install'; NFR-004 'make sync-dev runs in every job'; section 5 ordering principle (debt work before sharding). | MET | Includes dependencies and prerequisites is met in Variant C | NFR-006 uv.lock and scripts/dependency_baseline.txt with full paths; NFR-007 'Materialize and verify mirrors before any consuming test'; FR-009 verify marker lanes 'before' removing swarm items; section 6 baseline metadata. |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria is met in Variant A | FR-013 'at most one fifth of the baseline'; section 6 'Pass: ratio at most 0.2 on the median of 3 final runs'; NFR-002 five green runs; every FR has an AC line. | MET | Defines success/completion criteria is met in Variant B | Section 6 'The target is one fifth of the baseline median'; 'Zero unexplained differences is the pass condition'; every FR has a 'Check:' line; FR-014 ten-row results table. | MET | Defines success/completion criteria is met in Variant C | Section 2 'Reading A... success requires L &lt;= B/5'; 'Reading B... J &lt;= B/5'; FR-001 'never PASS by substitution'; FR-012 final hosted-runner links; section 7 'ledger is complete only when its identifier changes explain the manifest comparison'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in Variant A | Section 1 Non-goals: 'Paid larger runners... Changing the lint, doctor-check or swarm-marker-matrix jobs... Coverage reporting'; NFR-009 'No new CI features... no dashboards, no caching layers'. | MET | Specifies what is explicitly out of scope is met in Variant B | Section 1 Non-goals: 'Paid larger runners... Changing product code to make tests faster, unless a test exposes real product slowness; that becomes a separate issue'; NFR-002 forbids reruns and continue-on-error. | MET | Specifies what is explicitly out of scope is met in Variant C | Section 1: 'This is a specification... not permission to implement changes or remove tests'; 'Do not change product behavior to make its tests faster'; 'Do not weaken failure reporting, the serial hook lane, paid-test safeguards or mirror checks'. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | No factual errors or hallucinated claims is met in Variant A | Checked arithmetic is right: 1,219 - 992 = 227 s; 402+370+414+633+181 = 2,000; 45,032 - 44,876 = 156; 1,130/4 about 282 s. Unverified facts are flagged UNVERIFIED (ruleset, runner page). No error found. | MET | No factual errors or hallucinated claims is met in Variant B | Arithmetic checks out: 992/1,147/1,219 s one-fifths about 198/229/244 s; 238+228+176+91+90 = 823; 633 sum for four files; 3.8 minutes spread. Front matter lists what was grep-checked; unchecked items flagged UNVERIFIED. | MET | No factual errors or hallucinated claims is met in Variant C | Section 2 'converting that source value gives 1,219 s and a one-fifth limit of 243.8 s' is correct; per-file seed numbers (264, 238, 157, 105, 90, 91, 176 s) match the brief; unmeasured numbers labelled UNVERIFIED. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in Variant A | Section 5 combination arithmetic: 'cannot be met by working on the ten slowest files alone'; NFR-003 standard runners only; FR-007 keeps serial file serial; FR-010 gate job keeps the check name. | MET | Technical approaches are feasible with stated constraints is met in Variant B | R10: 'Reading B is not reachable without dropping most heavy tests' with plan to 'report that to the owner with numbers'; section 2 'Whether that is reachable... is UNVERIFIED'; NFR-005 keeps uv.lock unchanged via workflow-only install. | MET | Technical approaches are feasible with stated constraints is met in Variant C | Section 2 corrects the research claim as 'too strong as a universal claim' and requires measurement; S-02 notes 'identifier slices of this single file may still pay full module import cost'; section 8 'report an unmet target if safe changes cannot reach it'. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in Variant A | Section 3 defines 'Kept suite'; [A]/[B] tags used throughout; shard/lane/tier used consistently; batches B1-B10 and strategies S-01..S-10 kept apart; ledger terms drop/merge/move defined in section 7. | MET | Terminology used consistently and accurately throughout is met in Variant B | Reading A/B, shard, lane, 'combining job' used consistently; 'worker-seconds' defined in section 5; ledger actions drop/merge/move/reduce defined in section 7; Reading labels in the R table. | MET | Terminology used consistently and accurately throughout is met in Variant C | B, J, L are defined in section 2 and reused uniformly in FR-001 and section 6 and 10; 'Reading A/B' used uniformly; collection, worker startup and first-test setup are kept distinct (section 6). The letter B also naming 'Reading B' is a notation clash, not an inconsistent use of one term. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | No internal contradictions is not met in Variant A | Section 5 says 'each tried on its own batch', but S-01 uses B9 and S-02 uses B9 then B10 ('the whole kept suite'), which contains B1-B9; S-02 and S-01 share a batch. Only the B1/B8 overlap is acknowledged. The REQ-1420004 'different batches' claim conflicts with this. | NOT MET | No internal contradictions is not met in Variant B | S-05 says collection cutting 'is the only strategy that shrinks the fixed cost under Reading B', but S-04 says 'Build the reduced grid lazily rather than at import, so collection cost falls too'. Also S-01 batch (47 slowest tests) overlaps S-03 despite 'each on a different batch'. | MET | No internal contradictions is met in Variant C | Section 5 requires 'primary batches must be disjoint at saved test-identifier level' and each S-01..S-10 names a different file or split of the guard file (S-03 benchmark vs S-04 non-benchmark items); readings handled identically in sections 2, 3, 6. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in Variant A | Section 1 cites test.yml line 47, guard file lines 1029, 1032, 1046, 1146; tests/identity/conftest.py line 18; each strategy gives Mechanism, Expected saving basis and Measure; research findings numbered. | MET | Claims supported by evidence or rationale within the document is met in Variant B | Front matter 'checked_by_this_variant'; cites test.yml lines 47, 80, 137-142; guard file lines 1029-1032, 1033-1045 'worst observed CI max was 1,166 ms against a 3.5 s limit'; pyproject.toml line 113 for -v. | MET | Claims supported by evidence or rationale within the document is met in Variant C | Each strategy has a 'Basis:' line (e.g. S-06 'seed reports about 157 worker-seconds; direct code exercises scratch repositories'); section 2 gives reasoning for rejecting the 544 s floor claim; run 50974996309 linked. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering (prerequisites before dependents) is met in Variant A | Order is 1 Problem, 2 Two Readings, 3 FR, 4 NFR, 5 Strategies, 6 Measurement, 7 Ledger, 8 Risks, 9 Decisions, 10 AC mapping; readings are defined before requirements that use [A]/[B] tags. | MET | Logical section ordering (prerequisites before dependents) is met in Variant B | Sections 1-10: problem, two readings, FR, NFR, strategies (with ordering principle), measurement, ledger, risks, decisions, AC mapping; the readings in section 2 precede requirements tagged [A]. | MET | Logical section ordering (prerequisites before dependents) is met in Variant C | Sections 1-10: goals and evidence, two readings with variables B/J/L, FR, NFR, strategies, measurement, ledger, risks, decisions, AC mapping; variables defined in section 2 before use in FR-001. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth (no orphaned subsections) is met in Variant A | Ten numbered H2 sections; FR-/NFR-/S- ids as bold list items; section 6 and 7 use bold run-in headings; no orphaned subsections. | MET | Consistent hierarchy depth (no orphaned subsections) is met in Variant B | Ten numbered H2 sections with a front-matter block; FR/NFR/S ids as bold items; section 7 ledger as a table; no orphaned subsections. | MET | Consistent hierarchy depth (no orphaned subsections) is met in Variant C | Ten numbered H2 sections; strategies as H3 S-01..S-10 with identical bullet fields; section 6 and section 10 use H3 subheads consistently; no orphaned subsections. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in Variant A | Requirements (3-4), strategies (5), measurement (6), ledger rules (7), risks (8), decisions (9) each in own section; the three-component table in section 3 separates timing record, partition, completeness check. | MET | Clear separation of concerns between sections is met in Variant B | FR (3), NFR (4), strategy portfolio (5), measurement plan (6), ledger rules (7), risk table (8), decisions (9), criteria mapping (10) each hold one concern. | MET | Clear separation of concerns between sections is met in Variant C | FR (3) vs NFR (4) vs strategy portfolio (5) vs measurement plan (6) vs ledger rules (7) vs risks (8) vs decisions (9); section 6 splits baseline, timers and reconciliation, and final verdicts. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in Variant A | Section 10 acceptance-criteria mapping table links REQ ids to FR/NFR/S ids and sections; frequent cross-references ('see FR-012', 'section 7', 'decision D2'). | MET | Navigation aids present is met in Variant B | Section 10 'Covered by:' lists FR/NFR/S ids per REQ; section 5 ends with 'What each reading needs from the portfolio'; many cross-references (FR-011, section 6, D2). | MET | Navigation aids present is met in Variant C | Section 10 'Maps to target evaluation (FR-001), benchmark integrity (FR-008)...' for each REQ with 'Acceptance evidence'; evidence-source list with full paths in section 1; FR cross-references. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in Variant A | Requirements spec form: numbered FR-001..FR-015 and NFR-001..NFR-009 each with an 'AC:' acceptance check, open decisions D1-D8, traceability table to the source criteria. | MET | Follows conventions of the artifact type is met in Variant B | Requirements spec with FR-001..FR-014 and NFR-001..NFR-008 each followed by 'Check:', risk table R1-R13, open decisions D1-D7, traceability to REQ ids. | MET | Follows conventions of the artifact type is met in Variant C | Requirements spec: FR-001..FR-012 and NFR-001..NFR-010 each with 'Acceptance check:'; open decisions in section 9; section 10 states 'Requirement identifiers below are traceability labels, not additional requirements'. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in Variant A | Requirements use fixed numbers and checks: 'median of 3 final runs', 'ratio at most 0.2', 'one fifth', 'five consecutive runs', AC lines. Hedges ('likely', 'for example') are confined to flagged unknowns. | NOT MET | Unambiguous language is not met in Variant B | Requirement values are left undefined: FR-009 'a ceiling the design derives from the target (for example, a fraction...)' so its check has no number; FR-003 'a run count whose job cost is recorded'; S-03 'to a handful'; S-10 'may be near zero'. None is tracked as an open decision. | MET | Unambiguous language is met in Variant C | Requirements are imperative with acceptance checks (FR-006 'union equals the expected item set, intersections show no unintended duplicates'). Undecided values (sample count, benchmark sampling, repeatability rule) are listed as owner decisions in section 9; remaining hedges sit in labelled UNVERIFIED hypotheses. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in Variant A | Names files, lines and flags: 'tests/hooks/test_launch_level_guard.py lines 1029, 1032', '--dist worksteal', '--durations=0', 'make verify-deps', 'workflow_dispatch'; S-03 gives 'about 362 worker-seconds at N=10'. | MET | Concrete rather than abstract is met in Variant B | S-10 gives 'replace -v with -q -rfE'; names 'pyproject.toml line 113'; S-03 names 'LARGE_RUNS', 'LARGE_LIMIT_S = 3.5'; FR-006 'collects zero items marked imm or inv'; section 6 lists exact recorded fields. | MET | Concrete rather than abstract is met in Variant C | Section 5 names exact files per strategy (S-08 tests/skills/test_issue_orca_worktree.py), a concrete mechanism (S-01 xdist --dist worksteal), and measures; FR-007 names the serial hook file; FR-008 requires a deliberately over-limit negative control. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in Variant A | Section 2 opens 'This spec does not choose. Both readings are carried through every section'; section 3 opens with 'organising idea: three small, named components'; section 7 'makes each such choice visible and reversible'. | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in Variant B | Section 1 'This variant's reading of the problem: The slowness is mostly accumulated test debt'; section 2 'This spec does not choose'; section 5 'Ordering principle. Remove waste first, restructure last'. | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in Variant C | Section 2 'Keep separate verdicts for both readings throughout design and measurement'; section 5 'Exactly 10 strategies follow... disjoint'; section 7 first line 'Every dropped, merged or moved item needs its own identifiable record'. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in Variant A | AC, Kept suite, B1-B10 are defined, but 'xdist' (section 1: 'every xdist worker collects'), 'worksteal' (S-01), swarm markers 'imm'/'inv' (FR-011) and 'node id' are used with no definition anywhere; ROI first appears as a bare quote in section 7. | NOT MET | Acronyms and domain terms defined on first use is not met in Variant B | 'xdist' (section 5 S-01, never explained), 'imm'/'inv' (section 1), 'worksteal', 'JUnit XML' and 'node id' have no definition; ROI appears in the section 7 quote and section 10 with no expansion. 'Worker-seconds' is defined in section 5 only after use in section 1. | NOT MET | Acronyms and domain terms defined on first use is not met in Variant C | B, J, L and UNVERIFIED are defined (section 2, NFR-001), but 'xdist' (S-01), 'worksteal', swarm markers 'imm'/'inv' (S-05), 'node identifier' and 'mirrors' (FR-011/NFR-007) are used with no definition; ROI appears bare in the section 10 quote. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in Variant A | Section 9 lists D1-D8 with owner or design step and effect; D1 neutral order 'S-03, S-04, S-05 first'; each strategy has a 'Measure:' action. | MET | Actionable next steps or decision points clearly identified is met in Variant B | Section 9 D1-D7 with owner or design assignee and effects; each strategy has 'Measured:' line; R10 gives the action 'report that to the owner with numbers before any large drop'. | MET | Actionable next steps or decision points clearly identified is met in Variant C | Section 9 lists eight owner or design decisions (e.g. 'Does splitting count?', 'Who may approve coverage losses?', 'What is the repeatability rule?') and closes 'An unresolved reading leaves final acceptance conditional'. |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in Variant A | No evidence found - searched sections 5 (Risk lines) and 8 (Risks and Mitigations): 12 risks listed with Where and Mitigation columns but no probability or impact rating. | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in Variant B | No evidence found - searched sections 5 (Risk lines) and 8 (R1-R13 table with Reading and Mitigation columns): risks are listed without probability or impact ratings. | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in Variant C | No evidence found - searched sections 5 (Risk lines) and 8 (14 bullets): each risk has a consequence sentence and a mitigation but no probability or impact rating. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Provides mitigation strategy for each identified risk is met in Variant A | Section 8 table gives a Mitigation cell for every row, e.g. 'A test silently never runs' -&gt; 'FR-006 completeness check fails the workflow'; 'Stale timing data' -&gt; 'FR-005 default; NFR-006 refresh route'. | MET | Provides mitigation strategy for each identified risk is met in Variant B | Every row R1-R13 has a Mitigation cell, e.g. R2 'FR-004 branch listing before and after; full grid kept in the S-07 lane'; R6 'NFR-003 records queue time; report workflow span beside shard time'. | MET | Provides mitigation strategy for each identified risk is met in Variant C | Each section 8 bullet pairs risk and mitigation: 'Coverage disguised as speed... Require decision-class maps and visible approval'; 'Wrong aggregate status... Exercise failure, cancellation, skip and missing-result handling'. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in Variant A | Section 7 ledger field 'Reversal: how to restore it (commit or marker to flip)'; NFR-008 'Each strategy lands as a separable change so it can be reverted alone'; FR-006 fails the run on a lost test. | MET | Addresses failure modes and recovery procedures is met in Variant B | Ledger field 'Revert path \| the commit to revert to restore it'; NFR-006 'Each strategy lands as its own change that can be reverted alone'; R10 report-to-owner fallback. | MET | Addresses failure modes and recovery procedures is met in Variant C | Section 7 'Record the implementer, reviewer, named approver, approval evidence and rollback condition'; section 6 'An interrupted run or early failure is incomplete evidence'; FR-010 'failure response'. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in Variant A | Section 8: 'Required check Test on Python 3.10 stops reporting, pull requests block'; pytest-split 'duration_based_chunks has an empty-group failure'; NFR-003 runner capacity; 'CI-only tools make local and CI differ'. | MET | Considers external dependencies and their failure scenarios is met in Variant B | R6 'Shards queue behind the account's concurrent-job limit'; R4/S-02 pytest-split 'empty groups with duration_based_chunks (pytest-split issue 26)'; NFR-003 runner capacity; R3 branch-protection name check. | MET | Considers external dependencies and their failure scenarios is met in Variant C | Section 8 'Queue-bound shards: Reading A can shorten jobs without shortening feedback'; 'Dependency drift: Unlocked workflow tools can distort comparisons'; NFR-005 runner capacity; Context7 quota error disclosed in section 6. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in Variant A | FR-006 completeness check; NFR-002 five consecutive green runs; NFR-007 failure readable in job log; D6 'who watches' the nightly lane; section 6 per-run recorded data. | MET | Includes monitoring or validation mechanism for risk detection is met in Variant B | FR-013 machine-made before/after node-id comparison 'zero unexplained differences'; NFR-001 consecutive green runs; NFR-008 deliberately failing test in throwaway branch; FR-006 lane diff. | MET | Includes monitoring or validation mechanism for risk detection is met in Variant C | FR-005 manifest comparison 'no unexplained disappearance or outcome change'; FR-006 shard completeness; NFR-010 failure-path exercises; NFR-003 repeated runs without retry masking; FR-008 deliberately over-limit negative control. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is met in Variant A | Section 8 row: 'least-duration rule (research: duration_based_chunks has an empty-group failure)'; FR-005 'appears in exactly one shard or in the single job'; section 5 'the 544 s file and the four about-100 s items cap the longest shard'. | MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is met in Variant B | S-02 risk 'empty groups with duration_based_chunks'; FR-006 'big job collects zero items marked imm or inv'; FR-009 per-item ceiling 'No single test item... runs longer than a ceiling'; 544 s file is a floor. | MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is met in Variant C | S-02 risk lists 'empty shards'; FR-006 'missing or failed shards cannot yield success'; FR-004 'positive, negative, boundary and failure cases'; section 2 treats a 'roughly 100 s item' against the 244 s limit. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in Variant A | NFR-004 'session-scoped _pollution_snapshot guard... keeps working per worker and per shard'; S-02 risk 'per-shard session fixtures repeat'; FR-008 mirrors before tests; S-09 'shared state leaking'. | MET | Handles state variable interactions across component boundaries is met in Variant B | NFR-004 'Session-scoped fixtures run once per worker and once per shard; the design lists every session-scoped fixture'; R8 widened fixtures leak state, '_pollution_snapshot stays'; S-06 matrix job differs in environment. | MET | Handles state variable interactions across component boundaries is met in Variant C | NFR-004 'Keep temporary homes, files, ports, processes and model-data state independent; retain the shared pollution safeguards'; section 8 'Shared checkout mutations'; FR-007 'no concurrent reader shares its checkout'. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps (missing validation, unguarded type assumptions) is met in Variant A | S-06: 'marked tests outside tests/swarm/ would otherwise be lost, because the matrix only runs tests/swarm/'; FR-006 check fails on missing or duplicated node ids; FR-010 name check; guard-file negative control in S-03. | MET | Identifies guard condition gaps (missing validation, unguarded type assumptions) is met in Variant B | R9 'excluding imm/inv from the big job loses some tests' with FR-006 node-id diff first; R11 'serial hook file is accidentally picked up by a shard'; S-06 risk: matrix installs .[dev] without xdist. | MET | Identifies guard condition gaps (missing validation, unguarded type assumptions) is met in Variant C | FR-009 'uncovered, multiply marked and unmarked cases are explicitly handled'; section 8 'Wrong aggregate status: A new matrix can be omitted from the summary or required checks'; NFR-009 'absent or stale duration data cannot omit tests'. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) is met in Variant A | Section 6 item 4: '45,032 - 44,876 = 156 items did not pass... no new skip may appear without a ledger line'; item 3 set difference must equal ledgered drops; section 7 'A test is counted once even if it sits in two batches'. | MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) is met in Variant B | Section 6: 'Counts are reported as: before total (45,032 items, 44,876 passed...), after total per job and lane, and the ledgered difference. paid_real skips are reported separately so they are not mistaken for drops'; 1,006 files minus ten. | MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) is met in Variant C | Section 6 'Compare both unique sets and execution multiplicities so duplicate removal does not look like coverage removal'; 'Reconcile passed, failed, skipped, expected-failure, unexpected-pass, deselected and collection-error outcomes separately'. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in Variant A | Section 5 'Combination arithmetic' (B1-B5 = 2,000, B9 still 1,130 so B needs more); 'B1 overlaps B8'; S-04 overlaps S-05; S-03/S-04 must land before S-02; section 2 'moving tests... is a split in disguise'. | MET | Considers interaction effects when features or components combine is met in Variant B | Section 5 ordering principle: matrix built before debt removal 'would be balanced against durations that are about to change'; section 6 'Turning on timing output may itself cost time... so a flag change is not counted as a gain'; NFR-006 never mix reduction with restructure. | MET | Considers interaction effects when features or components combine is met in Variant C | FR-012 'Re-measure the selected combination rather than adding isolated experiment savings'; section 5 'Effects on unmodified tests and the final combined suite are validation'; section 6 'must include the selected combination's interactions'. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| A | 27 | 30 | 0.90000000000000002 | 0.95909999999999995 | 0.92954999999999999 |
| B | 26 | 30 | 0.8666666666666667 | 0.99839999999999995 | 0.93253333333333333 |
| C | 28 | 30 | 0.93333333333333335 | 1 | 0.96666666666666667 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| A | 5/5 | true |
| B | 5/5 | true |
| C | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

C
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated the variants in input order (A, B, C); pass 2 evaluated them in reverse order (C, B, A), each by an independent evaluator that did not see the other. Per criterion, an agreed verdict stands; a disagreement was re-evaluated once with both passes' evidence side by side, and that verdict is final.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| CLR-4 | A | MET | NOT MET | disagree | NOT MET |
| CORR-4 | A | NOT MET | MET | disagree | NOT MET |
| CLR-1 | B | NOT MET | MET | disagree | NOT MET |
| CLR-4 | B | MET | NOT MET | disagree | NOT MET |
| CLR-1 | C | NOT MET | MET | disagree | MET |
| CLR-2 | C | NOT MET | MET | disagree | MET |
| CLR-4 | C | MET | NOT MET | disagree | NOT MET |
| CORR-3 | C | NOT MET | MET | disagree | MET |

- Disagreements found: 8 of 90 criterion-variant pairs (82 agreed).
- Final verdicts that differ from pass 1: 6 (the rest of the 8 differ from pass 2).
- This mitigates position bias; it does not establish factual correctness of the evidence cited.

## Combined Scoring

| Variant | Quant (50%) | Qual (50%) | Combined | Correctness met | Invariant met | Eligible | Debate points won |
|---|---|---|---|---|---|---|---|
| C | 1.0000 | 28/30 = 0.9333 | 0.9667 | 5/5 | 5/5 | yes | 19 |
| B | 0.9984 | 26/30 = 0.8667 | 0.9325 | 4/5 | 5/5 | yes | 14 |
| A | 0.9591 | 27/30 = 0.9000 | 0.9295 | 4/5 | 5/5 | yes | 12 |

- Margin between the top two: 0.0341 (below the 0.05 tiebreaker threshold).
- Tiebreaker applied: yes, level 1 (debate points won): Variant C won 19 debate points against 14 for the next best.
- Edge case floor: every variant meets the 1/5 minimum on Invariant & Edge Case Coverage, so none is ineligible (see the validated block).
- Selected base by the validated record: Variant C.

## Selected Base: Variant C

### Selection Rationale

- Highest combined score (0.9667 against 0.9325 and 0.9295) and the highest qualitative total (28 of 30). It is the only variant that meets all five Correctness criteria after reconciliation (A and B meet four); all three meet all five Completeness criteria.
- It also won the most debate points (19 of 54, against 14 and 12), so the tiebreaker agrees with the score order, not against it.
- Its distinguishing strength in the debate was test-quality and evidence discipline: outcomes recorded as NOT DEMONSTRATED instead of passing by substitution, disjoint primary test manifests for the ten strategies, real benchmark execution, and complete identifier, outcome and multiplicity accounting.
- The quantitative layer barely separates the variants (0.96 to 1.00): its heuristics (grep rules for requirement coverage, specificity and references) cannot see substance, so the ranking rests on the qualitative layer and the debate.

### Strengths to Preserve from Base

- NOT DEMONSTRATED outcomes and the rule that no design turns an open owner decision into an acceptance rule (the 5x split-counts question stays open).
- Ten code-grounded strategies with disjoint primary manifests, and multi-file manifests for the two scheduling trials.
- Benchmark integrity, duplicate removal only after outcome comparison, tier trigger, owner, failure response and run evidence.
- Counting by execution multiplicity with seven outcome categories; elapsed saving kept apart from total runner work; dependency declaration with recorded versions; mirror, paid-test and offline safeguards.

### Strengths to Incorporate from Non-Base Variants

From Variant A (architecture):
- The runtime completeness check under both readings (no second collection, ledger as machine input), the partition with one source of truth, automatic placement of new files, a committed frozen timing file, the one-command local shard rerun (Reading A only).
- Swarm exclusion limited to node ids the swarm lanes actually collect; stable check names through a gate job that fails closed; explicit per-shard file lists bound to the exclusion source; the measured budget gate for feasibility.
From Variant B (simplification):
- The four-action ledger (drop, merge, move, reduce) with proof of remaining coverage and a revert path; the landing order (waste first, restructure last) as a merge rule; matched baseline instrumentation; no change mixes a test cut with a CI restructure; no reruns or `continue-on-error`; measure first, report to the owner before any large drop; the reviewer and owner approval split.
From the debate (all three advocates, Round 3):
- The closing requirement text for the four HIGH invariant findings (INV-006 fail-closed aggregation, INV-015 shared exclusion for explicit file lists plus a refusal in the serial hook test, INV-019 no second collection, INV-027 measured budget gate with an owner route) and for the nine MEDIUM ones, as written in `debate/round3-A.md`, `round3-B.md` and `round3-C.md`.
- Unique contributions U-001 to U-009 and U-011 to U-017 (all three advocates voted INCORPORATE); U-010 (fixture inventory) is skipped (3 to 0).

