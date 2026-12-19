# Base Selection Report

Pipeline Step 3 (position-bias resolution and base selection). Orchestrator only; no debate content added.

- Variant 1 = `variant-1-original.md` (reviewer-1 card, analyzer persona, haiku slot). "V1:NN" is a line of that file.
- Variant 2 = `variant-2-original.md` (reviewer-2 card, qa persona, opus slot). "V2:NN" is a line of that file.
- Inputs: `scoring-pass-1.md` (input order: Variant 1, then Variant 2), `scoring-pass-2.md` (reverse order), `diff-analysis.md`, `debate-transcript.md` (Round 2 final grades and the Scoring Matrix), `invariant-probe.md`.
- Method: `~/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md` A.1 to A.5.
- Date: 2026-12-01 (no clock read; no shell commands were run).

## Quantitative Scoring (50% weight)

The two passes counted claims and statements independently, so the metric values differ. Per the instruction, each metric is the average of the two passes' values (as each pass reported them, to 3 decimals).

| Metric | Weight | V1 pass 1 | V1 pass 2 | **V1 avg** | V2 pass 1 | V2 pass 2 | **V2 avg** |
|--------|--------|-----------|-----------|------------|-----------|-----------|------------|
| requirement_coverage | 0.30 | 1.000 (7/7 targets: Tasks 1-6 and Constraints) | 1.000 (7/7) | **1.000** | 1.000 (7/7) | 1.000 (7/7) | **1.000** |
| internal_consistency | 0.25 | 0.891 (1 - 5/46; X-003, X-004, S-001 counted on 3 rows) | 0.927 (1 - 3/41; X-003, X-004, S-001 counted once) | **0.909** | 1.000 (0/71) | 1.000 (0/76) | **1.000** |
| specificity_ratio | 0.15 | 0.905 (38/42) | 0.965 (55/57) | **0.935** | 0.914 (64/70) | 0.959 (71/74) | **0.9365** |
| dependency_completeness | 0.15 | 1.000 (46/46) | 1.000 (37/37) | **1.000** | 0.989 (91/92; `test_sweep_command.py:162-168` slip) | 0.989 (87/88; same slip) | **0.989** |
| section_coverage | 0.15 | 1.000 (4 H2 of max 4) | 1.000 | **1.000** | 0.750 (3 H2 of max 4) | 0.750 | **0.750** |
| **quant_score** | | 0.9585 | 0.9765 | **0.9675** | 0.9480 | 0.9547 | **0.9513** |

Computation of the averaged scores:
- V1: 1.000 x 0.30 + 0.909 x 0.25 + 0.935 x 0.15 + 1.000 x 0.15 + 1.000 x 0.15 = 0.3000 + 0.22725 + 0.14025 + 0.1500 + 0.1500 = **0.9675** (equals the mean of the two pass scores, 0.9585 and 0.9765).
- V2: 1.000 x 0.30 + 1.000 x 0.25 + 0.9365 x 0.15 + 0.989 x 0.15 + 0.750 x 0.15 = 0.3000 + 0.2500 + 0.1405 + 0.1484 + 0.1125 = **0.9513**.

## Position-Bias Mitigation

Per A.5: where both passes agree, the agreed verdict is used; where they disagree, the criterion was re-evaluated here with both passes' evidence, and the verdict below is final. "Changed" means the final verdict differs from the pass-1 (input-order) verdict.

A mapping difference between the passes explains three of the six disagreements. Pass 1 put grade accuracy (a grade a full class away from the debate's agreed grade) under Correctness criterion 5 ("claims supported by evidence"). Pass 2 put it under criterion 3 ("terminology used consistently and accurately"). The re-evaluation uses one mapping for both variants, so a mis-grade is counted once: grade accuracy goes under criterion 3 (the grade class is the card's own key term), and criterion 5 judges whether the card's factual claims carry evidence.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Changed | Re-evaluation (both passes' evidence weighed) |
|-----------|---------|--------|--------|-----------|-------|---------|-----------------------------------------------|
| Correctness 1: no factual errors | V1 | MET | NOT MET | DISAGREE | **MET** | No | Pass 2's only ground is V1:15 citing `source.md` line 26. V1:15 states what line 26 says ("classification tests should change only after that decision"), which is accurate; the debate withdrew line 26 as *support* for the gate (debate-transcript.md:166, :259), it did not find the quotation false. Pass 2 applied the same line-26 point to V2, so it does not separate the cards. No V1 card statement was shown false: R3 confirmed (:411), R2 citations confirmed (:118), F2 disposition confirmed (E-5). The withdrawn "stale Coordinator root" claim is the advocate's, not the card's. |
| Correctness 3: terminology consistent and accurate (grade accuracy here) | V2 | MET | NOT MET | DISAGREE | **NOT MET** | Yes | One grade per row and matching counts (pass 1, V2:9, :13) are true, but three grades are a full class above the agreed grade: F7 Medium vs Note (C-005, :413), F8 Medium vs Note (C-012, :420), F9 Medium vs Note (C-010, :418). Under the single mapping this fails criterion 3. V1 fails the same criterion in both passes (S-001 label vs column; R3 Blocking/HIGH vs agreed Medium). |
| Correctness 5: claims supported by evidence | V1 | NOT MET | MET | DISAGREE | **MET** | Yes | Pass 1's ground (R3 over-graded) is a grade-accuracy point, now counted under criterion 3. On evidence: every V1 row has a file:line Evidence column (V1:15-18), e.g. "`classify.py:273-279` returns finished for a first-line guard refusal" (V1:17), and the debate confirmed R3's facts (:216, :411). |
| Correctness 5: claims supported by evidence | V2 | NOT MET | MET | DISAGREE | **MET** | Yes | Pass 1's ground (F7, F8, F9 grades) is now counted under criterion 3. On evidence: a Citations column on every row (V2:15-28), [INFERRED] tags where a claim was not confirmed (V2:21, :23). The one citation slip (`test_sweep_command.py:162-168`, V2:19) is already scored in DC and in criterion 1. |
| Structure 5: follows artifact-type conventions | V2 | NOT MET | MET | DISAGREE | **MET** | Yes | Pass 1 required the 4-category deviation taxonomy. That taxonomy is the post-execution (UC-2) convention; this run is a pre-execution (UC-1) review of a plan that has not run (folder `pre-issuesummary-...`, plan in `.dev/tasks/to-do/`). The UC-1 convention is a findings table with a grade, consequence and citations per row, which V2:13 has. V1's "Drift" on every row is itself flagged as a misfit (X-004, conceded at :120). |
| Risk Coverage 1: at least 3 risks with probability and impact | V2 | NOT MET | MET | DISAGREE | **MET** | Yes | Pass 1 found one likelihood statement; pass 2 cited three: "The risk of a break is low" (V2:19, F5), "Owner authorization is required (plan:87), which reduces this risk" (V2:23, F9), "probably no contract, so the note likely appears" (V2:21, F7). Each sits on a row with a stated consequence (impact). Qualitative likelihood meets the criterion; three rows qualify. V1 gives no likelihood anywhere (both passes NOT MET). |

Disagreements re-evaluated: **6**
Final verdicts changed (relative to pass 1): **5** (one re-evaluation kept the pass-1 verdict; the other five side with pass 2).
All other 54 criterion-variant pairs agreed between the passes and use the agreed verdict.

## Qualitative Scoring (50% weight): Additive Binary Rubric (final verdicts after resolution)

### Completeness (5 criteria): both passes agree

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Covers all explicit requirements | MET | 7/7 targets: R1 V1:15, R2 V1:16, R3 V1:17, R4 V1:18, F2 disposition V1:25, V1:36 | MET | 7/7: F1 V2:15, F2 V2:16, F5 V2:19, F6 V2:20, F7 V2:21, Constraints rows V2:42 |
| Addresses edge cases/failures | MET | R4 blocked outcome vs bullet 2 (V1:18); empty section `report.py:328-345` (V1:27) | MET | "when every unknown row carries the note" (V2:22); ledger with several Runs (V2:16) |
| Includes dependencies/prerequisites | MET | "Task 2 depends only on Task 1 at line 40" (V1:15) | MET | "Task 2 depends only on Task 1 existing, not on the owner's answer" (V2:15) |
| Defines success/completion criteria | MET | Four fixes (V1:42) | MET | "Before execution add: ..." (V2:46) |
| Specifies out-of-scope items | MET | "No shell commands, tests, live sweeps or writes were performed" (V1:40) | MET | "Not checked: ... No tests were run." (V2:48) |
| **Subtotal** | **5/5** | | **5/5** | |

### Correctness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| No factual errors | MET (re-evaluated) | See position-bias row 1 | NOT MET (agreed) | V2:16 "the root decides which transcript folders are read" withdrawn as overstated (:255); V2:15 INF-002/005 "not really covered" withdrawn (:274); V2:19 mischaracterises `test_sweep_command.py:162-168` (:296) |
| Feasible approaches | MET (agreed) | "Narrow the claim" (V1:17); "Make success metadata conditional" (V1:18); confirmed sufficient by INV-028, INV-029 | MET (agreed) | `--run <id>` (V2:16), the agreed Blocking fix; "narrowing the Goal is the smaller fix" (V2:20) |
| Terminology consistent and accurate (incl. grade accuracy) | NOT MET (agreed) | Blocking labels next to MEDIUM/HIGH severity column (V1:15-18; S-001, conceded :116); R3 Blocking/HIGH vs agreed Medium (:190, :330) | NOT MET (re-evaluated) | See position-bias row 2 |
| No internal contradictions | NOT MET (agreed) | X-003: V1:36 "Fully adherent ... (Tasks 3, 4, 5)" vs R3 on plan line 64 (Task 4); X-004 | MET (agreed) | IC = 1.000; V2:9 counts match the grades on V2:15-28 |
| Claims supported by evidence | MET (re-evaluated) | See position-bias row 3 | MET (re-evaluated) | See position-bias row 4 |
| **Subtotal** | **3/5** | | **3/5** | |

### Structure (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Logical section ordering | MET | V1:9 verdict, :11 Deviations, :22 dispositions, :34 summary, :38 notes | MET | V2:9 verdict, :11 Findings, :40 matrix rows, :44 action, :48 not checked |
| Consistent hierarchy depth | MET | One H1, four H2, no H3 | MET | One H1, three H2, no H3 |
| Separation of concerns | MET | Own findings (V1:13-18) apart from Tier 1 dispositions (V1:24-32) | MET | Findings (V2:13-28), checked claims (V2:30-38), matrix (V2:42), action (V2:46) |
| Navigation aids | MET | "as R2" (V1:24), "This exposes R3" (V1:32) | MET | "feeds F1" (V2:26), "(F13)", "(F6)" (V2:42) |
| Follows artifact-type conventions | MET (agreed) | Finding table with class labels and evidence (V1:13-18) | MET (re-evaluated) | See position-bias row 5 |
| **Subtotal** | **5/5** | | **5/5** | |

### Clarity (5 criteria): both passes agree

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Unambiguous language | NOT MET | Label vs column on V1:15-18 leaves each grade ambiguous; "it may sweep ... or fail" (V1:16) | MET | One grade per row (V2:13-28); uncertainty tagged [INFERRED] (V2:21, :23) |
| Concrete rather than abstract | MET | "Make success metadata conditional on a live sweep actually occurring" (V1:18) | MET | Exact command text (V2:16, :46) |
| Clear purpose per section | MET | Headings V1:11, :22, :34, :38 | MET | Headings V2:11, :40, :44 |
| Terms defined on first use | NOT MET | "Tier 1 findings F1-F9" (V1:22), "Drift", "SECTIONS" undefined | NOT MET | "INF-002", "INF-005" (V2:15), "T1 F3" (V2:19) undefined |
| Actionable next steps | MET | V1:42 | MET | V2:46 |
| **Subtotal** | **3/5** | | **4/5** | |

### Risk Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| >= 3 risks with probability and impact | NOT MET (agreed) | Impact on V1:15-18; no likelihood anywhere (searched V1:13-42) | MET (re-evaluated) | See position-bias row 6 |
| Mitigation for each risk | MET (agreed) | R1/R2 via V1:42; R3 V1:17; R4 V1:18 | NOT MET (agreed) | No fix on F4, F7, F8, F9, F10 (V2:18, :21-24); "can be fixed in the same pass or left as notes" (V2:46) |
| Failure modes and recovery | MET | V1:18 rejected blocked execution, conditional fix | MET | V2:16 "can measure the wrong Run or Runs. Fix: ..." |
| External dependencies and failures | MET | V1:16 bound Run and ledger; V1:40 Run availability not verified | MET | V2:16 bound Run and ledger; V2:23 worker contract |
| Monitoring/validation mechanism | MET | V1:26 command-file tests pinned at `test_sweep_command.py:523-532` | MET | V2:18 "git status or a worktree list before and after the run"; V2:19 tests to run |
| **Subtotal** | **4/5** | | **4/5** | |

### Invariant and Edge Case Coverage (5 criteria, sixth dimension): both passes agree

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Collection boundaries | MET | Empty unknown section, `report.py:328-345` (V1:27) | MET | Every unknown row carries the note: `NO_RECORDS`, empty table, or nothing? (V2:22) |
| State interactions across components | MET | Bound Run vs ledger vs root default (V1:16) | MET | Bound Run, ledger, `--root` default (V2:16); `_force_unknown` vs `_rule_fallback` (V2:24) |
| Guard-condition gaps | MET | Guard-refused branch returns finished without a contract (V1:17) | MET | No owner-answer guard before Task 2 (V2:15); unrunnable no-write check (V2:18) |
| Count divergence | NOT MET | No count-mismatch finding (searched V1:13-42) | MET | Singular "names the Run id" vs several ledger Runs (V2:16); `(N)` rows or ids (V2:28) |
| Interaction effects | MET | Constraint line 21 + Task 4 text vs Task 2's no-classification-change rule (V1:17) | MET | Task 5 docstring vs design doc (V2:20); gate missing across Tasks 2-4 (V2:15) |
| **Subtotal** | **4/5** | | **5/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness | 5/5 | 5/5 |
| Correctness | 3/5 | 3/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 3/5 | 4/5 |
| Risk Coverage | 4/5 | 4/5 |
| Invariant and Edge Case Coverage | 4/5 | 5/5 |
| **qual_score** | **24/30 = 0.8000** | **26/30 = 0.8667** |

(Pass 1 alone gave 23 and 24; pass 2 alone gave 23 and 26.)

## Edge Case Floor Check

| Variant | Dimension 6 score | Floor (>= 1/5) | Eligible as base |
|---------|-------------------|----------------|------------------|
| Variant 1 | 4/5 | Pass | Yes |
| Variant 2 | 5/5 | Pass | Yes |

Floor not suspended (no variant scored 0/5).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| Variant 1 (reviewer-1, analyzer) | 0.9675 x 0.50 = 0.4838 | 0.8000 x 0.50 = 0.4000 | **0.8838** | 5 of 24 diff points won (20.8%) |
| Variant 2 (reviewer-2, qa) | 0.9513 x 0.50 = 0.4757 | 0.8667 x 0.50 = 0.4333 | **0.9090** | 13 of 24 diff points won (54.2%) |

**Margin**: 0.9090 - 0.8838 = 0.0252 (2.5 percentage points; 2.8% relative), below the 0.05 threshold.
**Tiebreaker applied**: Yes. **Deciding level: 1 (debate performance).**

- Level 1, debate points won (Scoring Matrix, `debate-transcript.md:403-430`, 24 promoted points): Variant 2 won 13 (S-001, C-001 fix text, C-002, C-006, C-007, C-008, C-009, C-011, C-014, X-001, X-002, X-003, X-004). Variant 1 won 5 (C-003, C-005, C-010, C-012, C-013). Shared: A-001, A-002, A-003. Unresolved: S-002, C-004, A-005. Not tied (even excluding X-003 and X-004, which are Variant 1 self-contradictions, it is 11 to 5), so level 1 decides.
- Level 2 (correctness count) not reached; for the record it would tie at 3/5 each.
- Level 3 (input order) not reached.
- The tiebreaker and the raw combined score point the same way.

## Selected Base: Variant 2 (reviewer-2 card, qa persona, opus slot)

### Selection Rationale

Variant 2 leads on the combined score (0.9090 vs 0.8838) and wins the level-1 tiebreaker by 13 points to 5. Its lead comes from three places:
1. **No internal contradictions** (IC 1.000 in both passes). Variant 1 has three conceded ones: X-003 (Task 4 "fully adherent" vs R3 on plan line 64), X-004 ("Drift" vs "a plan contradiction"), S-001 (Blocking labels next to a MEDIUM/HIGH column).
2. **One grade per row**, so its grades can be read and corrected row by row. Variant 1's label/column split leaves every row's grade ambiguous (Clarity 1).
3. **Breadth on the invariant dimension and in Medium findings.** Count divergence (singular Run id vs several ledger Runs), and verified findings Variant 1 missed: C-006 (tests not run), C-007 (counts with no method), C-008 (no-write check has no command), C-009 (stale design doc), C-011 (Goal overstates the group), plus a checked-claims list (U-011) and a matrix-row reading (U-012).

Variant 1's advantages are real but narrower: higher section coverage (4 vs 3 H2) and the two verified findings Variant 2 missed (R3 and R4). Both are carried into the merge (below).

### Strengths to Preserve from Base

1. The single-grade findings table, columns `# | Grade | Finding | Consequence | Citations` (V2:13), with the fix written in the Consequence column.
2. F2's precise statement that a command with no `--run` cannot select `run_93bfa00cae2b` or "the largest available Run" (V2:16; winner of C-002 and X-002 at 85% and 90%).
3. F1's fix text: an owner-confirmation gate before Task 2 plus a "wording not retained" branch (V2:15; C-001 fix text winner at 90%).
4. The verified Medium findings F3, F4, F5, F6, F10 (V2:17-20, :24; C-006 to C-009, C-011 all won by Variant 2).
5. The "Plan claims I checked and found correct" list (V2:30-38, U-011) and the matrix-row reading (V2:42, U-012), with the corrections listed in the refactor plan.
6. [INFERRED] tags and the "Not checked" disclosure (V2:21, :23, :48).

### Strengths to Incorporate from Non-Base Variant (Variant 1)

1. **R3** (V1:17, Deviations table) with the Round 2 evidence: Constraints line 21 and Task 4's sentence are false for guard-refused `failed` rows with no contract (`classify.py:273-279`, `test_classify.py:627-635`, `test_report.py:1310-1313`). Graded Medium (C-003, won by Variant 1 at 85%). Becomes M1.
2. **R4** (V1:18, Deviations table): acceptance bullet 2 is unconditional while a single `blocked:` line is allowed. Becomes B3, graded Blocking (Decision) per the judge, with the debate split recorded.
3. **Tier 1 F2 disposition** (V1:25): the existing JSON test with `_captured_world` (`test_cli_contract.py:1021-1037`) and the settled, contract-free fixture. Becomes the evidence for Note C-005.
4. **The plan-line-87 point** (V1:24): the plan allows an unmatched comparison. Kept as context in B2 (it does not cure the missing `--run`; X-002).
5. **Note-level dispositions** of the empty first table (V1:27, C-012) and the default-branch baseline (V1:28, C-013), used to word those Notes.
