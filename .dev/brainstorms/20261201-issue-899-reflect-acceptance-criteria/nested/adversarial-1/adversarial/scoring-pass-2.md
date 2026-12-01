# Scoring pass 2 (order evaluated: V3, V2, V1)

Spot checks run against the repo: every cited line range I opened matched the claim (claim.md:54-64, SKILL.md:284/999-1000/420-432, coverage-mapping.md:50-58/89-91/205-223, contract.py:65-82/178-193, panel_lint.py:34/187, test_panel_contract_lint.py:110-112/227-229, worker-brief.txt:28, design.md:21-34). The run paths cited by V1 and V2 under issue-963 exist on disk.

## V3 (variant-3-haiku-backend.md)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Section 2 answers questions 1-8 in order, each with file:line evidence |
| C2 | MET | Section 7: nothing extracted, free-form only, worker rewrites criteria, tampered carrier |
| C3 | MET | Section 8 "Wait for 923"; helper prerequisite; 898 owns the reflect call |
| C4 | MET | Section 8 "Acceptance is byte equality and exact row sets"; section 1 states the target is not universal Tier 1 |
| C5 | MET | Section 9 "Broader ID families ... remain outside this scope"; section 6 no new scorer |
| R1 | MET | Checked templates 19-21, claim.md:54-64, contract.py:65-82, test_issue_protocol.py:147-157: all accurate |
| R2 | MET | Standard-library helper, additive receipt, minor bump; no gate change, so no major bump |
| R3 | MET | "issue-criteria/1", "carry", "receipt", "declared/quote-only/empty" used the same way throughout |
| R4 | MET | "Build now" versus "waits for approved plan" is reconciled in section 8's first paragraph |
| R5 | MET | Claims carry citations; section 9 marks measurements and central direction UNVERIFIED |
| S1 | MET | Position, answers, options, contract, design, fit, failures, slices, risks |
| S2 | MET | Numbered sections 1-9 with ### subsections |
| S3 | MET | Separate sections for contract, design, central-system fit, failure modes, slicing |
| S4 | MET | "see section 9", "section 9.3", per-answer "Evidence:" lines |
| S5 | MET | Position, options table with verdicts, chosen design, change-of-mind conditions |
| L1 | MET | Fixed exit codes, exact heading text, "UNVERIFIED"/"proposed" labels mark what is a design choice |
| L2 | MET | Concrete block format, example ID REQ-899000001, named test and eval case files |
| L3 | MET | Each section opens with its purpose; section 8 lists build slices |
| L4 | MET | Step 9 defines explicit/quote-only/empty; "A-C working definitions" stated explicitly |
| L5 | MET | Section 8 five slices plus "Prepare one linked build follow-up" after 923 |
| K1 | MET | Section 9: declared is not complete, positional ID drift, re-claim friction, artifact size |
| K2 | MET | Each risk has a mitigation or trigger, e.g. "change the projection only if hand-labelled nested cases..." |
| K3 | MET | Section 7 "Rollback: stop emitting new blocks/receipts together"; revision stop |
| K4 | MET | "Missing helper": claim stops, standalone reflect reports helper-unavailable |
| K5 | MET | "Observe after shipping": receipt state, hashes, counts, grouped by source hash |
| E1 | MET | `empty` status; "Reject more than 999,999 rows"; duplicates at distinct positions kept |
| E2 | MET | Carry chain summary to brainstorm to design to workflow, verified by URL, hash and block bytes |
| E3 | MET | Unclosed fences, duplicate delimiters, reserved delimiters in text, ID collisions rejected |
| E4 | MET | Six-digit ordinal width, 999,999 cap, 0.6 containment boundary, `AC-1` style span checks |
| E5 | MET | "explicit criteria plus other prose ... do not suppress that inference"; checked box does not waive coverage |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 5/5, Risk 5/5, Invariant/Edge 5/5. **V3 total 30/30.**

## V2 (variant-2-opus-analyzer.md)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Section 3 answers questions 1-8; question 4's carry for bugs marked UNVERIFIED but answered |
| C2 | MET | Section 7 edge cases: both headings, empty/"Not known yet", edit after claim, negation limit |
| C3 | MET | Section 9: depends on `gh`; section 8 waits on 923 and 898 |
| C4 | MET | Section 7 "Targets for this issue": criteria_shape != none for 137 of 145; no hand-computed ratios |
| C5 | MET | Option C waiver rejected; section 8 "Wait for 923" list; criteria coverage advisory, not a gate |
| R1 | MET | worker-brief.txt:28, panel_lint.py:187, test:229, coverage-mapping.md:89-91, issue-963 run paths all verified |
| R2 | MET | Extractor script plus pinned matcher script; no gate change; chain append path to design doc is loose |
| R3 | MET | Pass 0, criteria rows, `AC-n`, shape names used consistently |
| R4 | MET | Shifted numbers are admitted in section 8 ("CHANGELOG says so"), not contradicted |
| R5 | MET | Section 2.2 shows per-gate arithmetic with file:line; unknowns listed in section 9 |
| S1 | MET | Position, root cause, answers, options, design, fit, measures, slicing, risks |
| S2 | MET | Numbered sections with 2.x, 5.x subsections |
| S3 | MET | Separate root-cause, design, central-system, measurement, build sections |
| S4 | MET | "See section 6", "Section 8 names the tests", "(§2.2)" pointers |
| S5 | MET | Options table with verdicts, chosen option, what would change my mind |
| L1 | MET | Fixed block format, shape priority order, explicit tie rules |
| L2 | MET | Per-run numbers (0.5385, 0.6875), exact marker line, named test fixtures |
| L3 | MET | Each section has a stated purpose |
| L4 | NOT MET | "FR-1 and FR-4 terms", "T1 card", "RC" shorthand used without definition |
| L5 | MET | Section 8 "Build now" list, test files, eval case, linked issue for 923 |
| K1 | MET | Section 9 risks: tokenizer pin changes past numbers, 2-5 row volatility, recommend may drop step |
| K2 | NOT MET | "/sc:recommend ... may drop the append step" and design-doc surprise have no mitigation |
| K3 | MET | "If the script fails, the claim does not stop"; count mismatch logged, lines found win |
| K4 | MET | Script depends on `gh`; script failure handled as a one-line warning |
| K5 | MET | Section 7 read-only re-measurement method; `criteria_count_mismatch` audit entry |
| E1 | MET | Empty or "Not known yet" gives count 0; "With 2 to 5 rows" volatility; free-form gives `none` |
| E2 | MET | Block is a snapshot; re-claim `append` replaces; reflect reads only `--spec` |
| E3 | MET | Marker inside fenced code ignored; marker count versus lines found mismatch handled |
| E4 | MET | Exact 0.6 boundary and tie rule tested; row jumps 0.20 to 0.50 on one row |
| E5 | MET | AC heading beats Done-when; `R-12` inside a criterion not parsed; stopword "not" hides negation |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk 4/5, Invariant/Edge 5/5. **V2 total 28/30.**

## V1 (variant-1-opus-architect.md)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Section 2 answers Q1-Q8, including bugs (Q4) and the 923 split (Q7, Q8) |
| C2 | MET | Section 6 table: empty, one criterion, nested, fenced, tampered, two blocks, long items |
| C3 | MET | Section 7 slice order; 898 owns line 91; follow-up A waits on 923; reflect-script dependency named |
| C4 | MET | Invariants I1-I6 each "pinned by a test"; eval expects `criteria_status: verified`, `coverage_pct: 1.0` |
| C5 | MET | Follow-ups A and B; "Reflect never derives a tier from the number of criteria" |
| R1 | MET | SKILL.md:878/1919, grader-extensions.md:180, panel_lint.py:34, test lines 110-112 and 227-229, issue 922 run all verified |
| R2 | MET | Standard-library tool, additive fields, hash check; AC rows via new Pass 1b leave `ID_REGEX` unchanged |
| R3 | MET | "criteria block", `AC-<k>`, `criteria_status` used consistently; E versus E-lite distinguished |
| R4 | MET | Minor-bump reasoning hedged ("If the owner reads ... change in meaning, the bump is 2.0.0"), no flat contradiction |
| R5 | MET | Counts tied to named issues; section 8 lists UNVERIFIED items and corrections to the brief |
| S1 | MET | Position, answers, options, design, fit, edge cases, slicing, risks |
| S2 | MET | Numbered sections with 4.1-4.5 subsections |
| S3 | MET | Format, tool, reflect protocol, claim, carry each in own subsection |
| S4 | MET | "§3", "§7", "invariant I6 in §6", question-to-section pointers |
| S5 | MET | Options matrix with verdict row, chosen design, what would change my mind |
| L1 | MET | Strict grammar, exit codes 0/2/3, named status values |
| L2 | MET | Block example, tool command table, exact test and eval case names |
| L3 | MET | Each section has a stated purpose |
| L4 | MET | E, E-lite, "block", "carry", invariants I1-I6 each defined where introduced |
| L5 | MET | Three build slices with order, two follow-ups, rebase note after 898 |
| K1 | MET | Section 8 risks: plan writers skip AC ids, prompt-injection surface, pin moves, new dependency |
| K2 | MET | Each risk paired: template rule plus eval, treat block as quoted data, lint test, move to CLI |
| K3 | MET | Tampered block gives `invalid`, WARN, today's behaviour; script failure gives `absent` plus `degraded_components` |
| K4 | MET | Failed render is a warning, not a STOP; reflect script failure handled |
| K5 | MET | `criteria_status` in tier_decision.yaml for re-measure; 30% parsed-sparse threshold |
| E1 | MET | Section 6: empty block `items=0`, one criterion, very long criteria |
| E2 | MET | Hash-checked carry at each hop; re-claim replaces block, old plans keep snapshot |
| E3 | MET | Multiple or unclosed blocks, hash mismatch, fenced block ignored, token boundaries |
| E4 | MET | "AC-1 vs AC-10, AC-1.2" boundaries; field count 111 to 113; 0.6 containment |
| E5 | MET | "One criterion ... guard still fires"; Pass 2 overlap drop; mixed shapes merged; `AC-0.4` labels untouched |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 5/5, Risk 5/5, Invariant/Edge 5/5. **V1 total 30/30.**

## Totals

V3 30/30, V2 28/30, V1 30/30.
