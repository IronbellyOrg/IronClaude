# Scoring Pass 1 (input order: Variant 1, then Variant 2)

Judge: pass 1, independent. Method: `~/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md` (A.1 to A.4). Ground truth for correctness: the final agreed grades in `debate-transcript.md` (Round 2 final grades, Scoring Matrix) and the orchestrator dispositions in `invariant-probe.md`.

Variant 1 = `variant-1-original.md` (reviewer-1 card, analyzer persona). Variant 2 = `variant-2-original.md` (reviewer-2 card, qa persona). "V1:NN" and "V2:NN" are line numbers in those files.

## Quantitative

### Inputs per metric

**Requirement coverage (RC).** 7 audit targets: plan Tasks 1 to 6 and the Constraints block.

| Target | Variant 1 (checked finding or checked "correct" claim) | Variant 2 |
|---|---|---|
| Task 1 | R1, V1:15 ("Task 1 succeeds by recording the choice as unresolved", lines 30-34) | F1, V2:15 (plan:30, :34) |
| Task 2 | R1 (Task 2 depends only on Task 1, line 40); F8 disposition V1:31 (report.py:547-559 SECTIONS) | F8, V2:22; checked claim V2:32 (`_could_not_determine` only in SECTIONS) |
| Task 3 | F2 disposition V1:25 (`_captured_world`, test_cli_contract.py:1021-1037) | F7, V2:21; checked claims V2:33-34 |
| Task 4 | R3, V1:17 (plan line 64); F3 disposition V1:26 | F5, V2:19; checked claim V2:37 (sweep.md:14) |
| Task 5 | V1:36 ("Fully adherent ... Tasks 3, 4, 5") with V1:40 ("Checked ... collector bounds and command defaults") | F6, V2:20; checked claims V2:35-36 |
| Task 6 | R2 V1:16, R4 V1:18 | F2, F3, F4, F9 (V2:16-18, :23) |
| Constraints | R3, V1:17 (plan:21 "never reported as finished") | F12 V2:26 (plan:20); V2:42 (plan:19, :22, :23); checked claim V2:34 (key spec 960-967, Constraints line 21) |
| **RC** | 7/7 = 1.000 | 7/7 = 1.000 |

**Internal consistency (IC).** Claims = specific falsifiable statements, counted per sentence-level assertion in finding rows, dispositions, summary and notes.

| | Variant 1 | Variant 2 |
|---|---|---|
| Scorable claims | 46 (verdict 1; R1 4; R2 4; R3 5; R4 3; V1:20 1; F1-F9 dispositions 20; adherence summary 5; notes 3) | 71 (verdict 1; F1-F14 41; checked-claims list 18; unmatched-rows reading 11) |
| Contradictions | 5: X-003 (V1:36 lists Task 4 adherent, R3 targets plan line 64); X-004 (V1:17 category "Drift" vs V1:20 "a plan contradiction, not ... regressed"); S-001 label vs severity column on R1, R2, R4 (V1:15, :16, :18: "Blocking" text, "MEDIUM" column) counted as 3 | 0 (verdict V2:9 "2 blocking, 8 Medium, 4 Notes" matches the F1-F14 grades exactly; no opposing statements found) |
| **IC** | 1 - 5/46 = 0.891 | 1 - 0/71 = 1.000 |

**Specificity ratio (SR).** Substantive statements, concrete (number, line, named file, threshold) vs vague (hedge or abstract without anchor).

| | Variant 1 | Variant 2 |
|---|---|---|
| Substantive statements | 42 | 70 |
| Vague | 4: V1:16 "it may sweep ... or fail"; V1:24 "useful for comparable scope but is not an unconditional source requirement"; V1:27 "Omitting the table or printing an empty table both satisfy grouping"; V1:42 recommendation with no anchors | 6: V2:15 "may not meet the issue's wording"; V2:21 "probably no contract, so the note likely appears"; V2:23 "whose agent may be a dispatched worker"; V2:26 "harmless"; V2:27 consequence "None."; V2:28 "Cosmetic." |
| **SR** | 38/42 = 0.905 | 64/70 = 0.914 |

**Dependency completeness (DC).** References to plan lines, source lines, code lines and F/R numbers; resolved = target exists and says what the card claims (checked against the debate's citation re-checks and spot Reads of commands.py:222-292, report.py:547-612, source.md).

| | Variant 1 | Variant 2 |
|---|---|---|
| References | 46 (plan 11; source 5; code/test 17; F/R cross-refs 13) | 92 (plan, source, analysis, code, test, design-doc lines and F/INF/T1 cross-refs) |
| Unresolved | 0 | 1: V2:19 cites test_sweep_command.py:162-168 as tests that "check that sentences are present"; debate citation re-check (debate-transcript.md:296) found those lines pin "no `src/superclaude/` path" and "no forbidden advice" |
| **DC** | 46/46 = 1.000 | 91/92 = 0.989 |

**Section coverage (SC).** H2 headings: Variant 1 has 4 (Deviations; Disposition of Tier 1 findings; Adherence summary; Notes and limits). Variant 2 has 3 (1. Findings; 2. Unmatched rows; 3. Recommended action). Max = 4.

### Metric table and quant_score

| Metric | Weight | Variant 1 | V1 weighted | Variant 2 | V2 weighted |
|---|---|---|---|---|---|
| RC | 0.30 | 1.000 | 0.3000 | 1.000 | 0.3000 |
| IC | 0.25 | 0.891 | 0.2228 | 1.000 | 0.2500 |
| SR | 0.15 | 0.905 | 0.1357 | 0.914 | 0.1371 |
| DC | 0.15 | 1.000 | 0.1500 | 0.989 | 0.1484 |
| SC | 0.15 | 1.000 | 0.1500 | 0.750 | 0.1125 |
| **quant_score** | | | **0.9585** | | **0.9480** |

## Qualitative

CEV applied per criterion: MET only with the cited card line or quote; otherwise NOT MET.

### 1. Completeness

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| Covers all explicit requirements from source input (7 targets) | MET | RC table above: R1, R2, R3, R4, F2 and F8 dispositions, V1:36 cover all 7 | MET | RC table above: F1, F2, F5, F6, F7, F8, F12, checked claims |
| Addresses edge cases and failure scenarios | MET | V1:18 R4 blocked outcome vs bullet 2; V1:27 "entirely empty unknown section at report.py:328-345" | MET | V2:22 F8 "when every unknown row carries the note"; V2:16 ledger with several Runs |
| Includes dependencies and prerequisites | MET | V1:15 "Task 2 depends only on Task 1 at line 40" | MET | V2:15 "Task 2 depends only on Task 1 existing, not on the owner's answer" |
| Defines success/completion criteria | MET | V1:42 "resolve the owner gate, select and disclose the live scope explicitly, preserve the guard-refused exception, and separate successful-run acceptance from blocked acceptance" | MET | V2:46 "Before execution add: an owner-confirmation gate ... (F1); `--run <id> ...` (F2); a measurement method ... (F3)" |
| Specifies what is explicitly out of scope | MET | V1:40 "No shell commands, tests, live sweeps or writes were performed. Live Run availability and historical baseline contents were not verified." | MET | V2:48 "Not checked: whether the captured fixture world really produces a row ... No tests were run." |
| **Subtotal** | **5/5** | | **5/5** | |

### 2. Correctness

Mapping used: a finding the debate showed false or a withdrawn factual claim fails criterion 1; a grade off the agreed grade by a full class fails criterion 5.

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| No factual errors or hallucinated claims | MET | No V1 card statement was shown false: R3 confirmed (debate-transcript.md:411, test_report.py:1310-1313); R2 citations confirmed (:118); F2 disposition confirmed by E-5. The withdrawn "stale Coordinator root" claim was the advocate's, not in the card | NOT MET | V2:19 mischaracterises test_sweep_command.py:162-168 (debate-transcript.md:296 "Slip"); V2:16 "the root decides which transcript folders are read" withdrawn as overstated (:255); V2:15 INF-002/005 "not really covered" withdrawn as speculative (:274) |
| Technical approaches feasible with stated constraints | MET | V1:17 "Narrow the claim to the ordinary missing-contract fallback"; V1:18 "Make success metadata conditional"; both confirmed sufficient by INV-028 and INV-029 | MET | V2:16 fix `--run <id>` is the agreed Blocking fix (INV-001, INV-005); V2:20 "narrowing the Goal is the smaller fix" agreed Medium |
| Terminology used consistently and accurately | NOT MET | V1:15-18 Blocking labels with MEDIUM/MEDIUM/HIGH/MEDIUM severity column (S-001, conceded debate-transcript.md:116); every row "Drift" while V1:20 calls R3 "a plan contradiction" (X-004) | MET | V2:13 single "Grade" column; V2:9 counts match the grades used |
| No internal contradictions (cross-check IC) | NOT MET | IC = 0.891; X-003: V1:36 "Fully adherent ... (Tasks 3, 4, 5)" vs R3 on plan line 64 (Task 4) | MET | IC = 1.000; no opposing statements found |
| Claims supported by evidence (grades within one class of the agreed grade) | NOT MET | V1:17 R3 graded Blocking / HIGH; agreed grade Medium (debate-transcript.md:190, :330, :411) | NOT MET | V2:21 F7 Medium vs agreed Note (C-005, :413); V2:23 F9 Medium vs agreed Note (C-010, :418); V2:22 F8 Medium vs agreed Note (C-012, :420) |
| **Subtotal** | **2/5** | | **3/5** | |

C-004 (V1 R4 Blocking) is unresolved in the debate (:412), so it was not scored as a grade mismatch for either card.

### 3. Structure

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| Logical section ordering | MET | V1:9 verdict, V1:11 Deviations, V1:22 Tier 1 dispositions, V1:34 Adherence summary, V1:38 Notes, V1:42 Recommendation | MET | V2:9 verdict, V2:11 Findings, V2:30 checked claims, V2:40 matrix rows, V2:44 action, V2:48 not checked |
| Consistent hierarchy depth | MET | One H1 (V1:7) and four H2 (V1:11, :22, :34, :38), no H3 | MET | One H1 (V2:7) and three H2 (V2:11, :40, :44), no H3 |
| Clear separation of concerns | MET | Own findings (V1:13-18) kept apart from Tier 1 dispositions (V1:24-32) and summary (V1:36) | MET | Findings (V2:13-28), verified-correct claims (V2:30-38), matrix reading (V2:42), action (V2:46) |
| Navigation aids (cross-references) | MET | V1:24 "as R2"; V1:29 "as R1"; V1:32 "This exposes R3" | MET | V2:19 "agrees with T1 F3"; V2:26 "feeds F1", "feeds F2"; V2:42 "(F13)", "(F6)" |
| Follows conventions of the artifact type (reflect-reviewer card: 4-category deviation taxonomy) | MET | V1:13 "Category" column with "Drift"; V1:36 "Drift findings: 4. Regression: 0." | NOT MET | V2:13 header "# \| Grade \| Finding \| Consequence \| Citations": no deviation-taxonomy category on any row; searched V2:11-48 |
| **Subtotal** | **5/5** | | **4/5** | |

### 4. Clarity

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| Unambiguous language | NOT MET | V1:15-18 a reader cannot tell whether R1, R2, R4 are Blocking or MEDIUM (label vs column); V1:16 "it may sweep ... or fail" | MET | One grade per row (V2:13-28); uncertain items are labelled, e.g. V2:21 "Medium [INFERRED] ... I did not confirm that" |
| Concrete rather than abstract | MET | Every row cites file:line, e.g. V1:17 "classify.py:273-279 ... test_classify.py:627-635" | MET | V2:46 exact command `--run <id> --root ...`; V2:20 "orchestrator-mode.md:304 and :343" |
| Each section has a clear purpose | MET | Headings V1:11, :22, :34, :38 each name one job | MET | Headings V2:11, :40, :44 each name one job |
| Acronyms and domain terms defined on first use | NOT MET | "Tier 1 findings F1-F9" (V1:22), "Blocking (Missing)/(Decision)" (V1:15) and "SECTIONS" (V1:31) used without definition; searched V1:1-42 | NOT MET | "INF-002", "INF-005" (V2:15), "T1 F3" (V2:19), "WC" terms used without definition; searched V2:1-48 |
| Actionable next steps or decision points | MET | V1:42 four concrete fixes | MET | V2:46 three named fixes with the command text |
| **Subtotal** | **3/5** | | **4/5** | |

### 5. Risk Coverage

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| At least 3 risks with probability and impact | NOT MET | Impact given ("The affected outcome is ...", V1:15-18) but no probability for any risk; searched V1:13-42 | NOT MET | Impact in the Consequence column; probability only once (V2:19 "The risk of a break is low"); fewer than 3 with both |
| Mitigation for each identified risk | MET | R3 V1:17 "Narrow the claim"; R4 V1:18 "Make success metadata conditional"; R1, R2 covered by V1:42 "resolve the owner gate, select and disclose the live scope" | NOT MET | F4 (V2:18), F7 (V2:21), F8 (V2:22), F9 (V2:23), F10 (V2:24) state no fix; V2:46 "The Medium findings can be fixed in the same pass or left as notes" |
| Failure modes and recovery | MET | V1:18 "would reject a correctly blocked execution or encourage invented report metadata" with the conditional fix | MET | V2:16 "can measure the wrong Run or Runs. Fix: ..."; V2:17 "filled in by guesswork" |
| External dependencies and their failure scenarios | MET | V1:16 terminal-bound Run and ledger (Orca state) "or fail despite the intended Run being reachable"; V1:40 "Live Run availability ... not verified" | MET | V2:16 bound Run and ledger; V2:48 "which Run the Orca terminal is bound to" not checked; V2:23 worker contract |
| Monitoring or validation mechanism | MET | V1:26 "command-file tests are omitted from planned validation; wording pinned at tests/commands/test_sweep_command.py:523-532" | MET | V2:18 "names no command or check, such as git status or a worktree list before and after the run"; V2:19 test_readonly.py not run |
| **Subtotal** | **4/5** | | **3/5** | |

### 6. Invariant and Edge Case Coverage

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| Collection boundaries | MET | V1:27 "The renderer handles an entirely empty unknown section at report.py:328-345" | MET | V2:22 "when every unknown row carries the note: does the first table print `NO_RECORDS`, an empty table, or nothing?" |
| State interactions across component boundaries | MET | V1:16 Run selection from terminal binding vs ledger vs root default (commands.py:268-280, 235-238) | MET | V2:16 bound Run, Run ledger and `--root` default; V2:24 `_force_unknown` vs `_rule_fallback` |
| Guard-condition gaps | MET | V1:17 guard-refused branch "returns finished ... without requiring a contract" (classify.py:273-279) | MET | V2:21 "Its acceptance only requires pytest to pass, so a missing assertion goes unnoticed"; V2:18 unrunnable no-write check |
| Count divergence | NOT MET | No count or cardinality divergence stated; searched V1:13-42 (V1:16 lists "every Run in the ledger" but draws no count consequence) | MET | V2:16 "'names the Run id' (singular) can fail when the ledger supplies several Runs"; V2:28 "`(N)` does not say whether N counts rows or distinct ids" |
| Interaction effects | MET | V1:17 Constraint line 21 + Task 4 text vs Task 2's ban on classification change vs the guard-refused exception | MET | V2:15 "Tasks 2 to 4 can ship a layout the owner rejects"; V2:20 Task 5 docstring vs design doc it cites |
| **Subtotal** | **4/5** | | **5/5** | |

### Qualitative summary

| Dimension | Variant 1 | Variant 2 |
|---|---|---|
| Completeness | 5 | 5 |
| Correctness | 2 | 3 |
| Structure | 5 | 4 |
| Clarity | 3 | 4 |
| Risk Coverage | 4 | 3 |
| Invariant and Edge Case Coverage | 4 | 5 |
| **Total met** | **23/30** | **24/30** |
| **qual_score** | **0.7667** | **0.8000** |

## Edge case floor

| Variant | Dimension 6 score | Floor (>= 1/5) | Eligible as base |
|---|---|---|---|
| Variant 1 | 4/5 | Pass | Yes |
| Variant 2 | 5/5 | Pass | Yes |

Floor not suspended (neither variant scored 0/5).

## Pass 1 combined

| Variant | quant_score | 0.50 x quant | qual_score | 0.50 x qual | Combined |
|---|---|---|---|---|---|
| Variant 1 | 0.9585 | 0.4793 | 0.7667 | 0.3833 | **0.8626** |
| Variant 2 | 0.9480 | 0.4740 | 0.8000 | 0.4000 | **0.8740** |

- Margin: 0.8740 - 0.8626 = 0.0114, below 0.05, so the A.4 tiebreaker applies.
- Tiebreaker step 1 (debate performance, Scoring Matrix in `debate-transcript.md`): Variant 2 won 13 diff points (S-001, C-001 fix text, C-002, C-006, C-007, C-008, C-009, C-011, C-014, X-001, X-002, X-003, X-004); Variant 1 won 5 (C-003, C-005, C-010, C-012, C-013); S-002, C-004 and A-005 unresolved, A-001 to A-003 shared. Not tied, so step 1 decides.
- **Selected base for pass 1: Variant 2** (higher combined score, and it wins the tiebreaker on debate performance).
- Content to carry from Variant 1 into a merge: R3 (guard-refused contradiction, graded Medium) and R4 (blocked-outcome acceptance gap, grade unresolved), both absent from Variant 2.
