# Base Selection Report

Variants scored: Variant 1 = analyzer card (haiku class, `claude-gw-tier2[1m]`, verdict FAIL, 3 findings); Variant 2 = qa card (opus class, `claude-gw-tier1a[1m]`, verdict PASS, 8 findings). Scorer: debate-orchestrator (both passes run by it, one after the other, no further agents). The source requirements for the coverage metric are the plan's five tasks (T1 to T5) plus spec requirements R1 to R5 and acceptance A1 to A6: 16 items.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 (analyzer, haiku) | Variant 2 (qa, opus) |
|--------|--------|-----------------------------|----------------------|
| requirement_coverage | 0.30 | 0.750 (12 of 16) | 1.000 (16 of 16) |
| internal_consistency | 0.25 | 1.000 (0 contradictions in 12 scorable claims) | 0.933 (2 contradictions in 30 scorable claims) |
| specificity_ratio | 0.15 | 0.941 (16 concrete, 1 vague) | 0.963 (52 concrete, 2 vague) |
| dependency_completeness | 0.15 | 1.000 (every plan line, task and source line cited resolves) | 1.000 (every cited plan line, task, source line and the coverage matrix resolve) |
| section_coverage | 0.15 | 0.375 (3 of 8 finding entries) | 1.000 (8 of 8 finding entries) |
| **quant_score** | | **0.8225** | **0.9778** |

Computation detail:

- RC, Variant 1. Matched by ID or keyword: T2, T3, T4, T5 (plan_ref and `checked`: "coordinator-only flag plumbing", Task 3, Task 4, Task 5); R2, R3, R4, R5; A2 (flag plumbing), A3 (menu failure, `checked` "captured menu footer"), A4 (F2 "structured tool list"), A6 (F3 "the separate gated paid run as the last implementation task"). Not matched: T1, R1, A1 (the brief and its test are never discussed in a finding), A5 (no mention of `make lint`, `make test` or the 148-passed baseline).
- RC, Variant 2. T1 and R1 and A1 (F5), T2 and R2 (F8, `checked` "claude_command ... byte-identical"), A2 (`checked` "A2's start_worker check"), T3 and R3 and A3 (F2, F8), T4 and R4 and A4 (F1 "Add an A4 test"), T5 and R5 and A6 (F3, F7), A5 (F6 "the 148-passed baseline"). All 16 matched.
- IC, Variant 2. Two contradictions. (1) The `checked` verdict sentence "None of the findings changes a named decision, misses a required deliverable in substance or creates a safety risk" against F1's claim that the tool list "is missing in exactly the failure this plan targets" and that Task 5's "the coordinator_tools list of each case" cannot be filled. (2) The same sentence against F4's claim that the plan "never says who opens the PR required by the spec". The judge's X-001 ruling confirms the verdict does not follow from the findings. Variant 1: no opposing claims found.
- SR. Concrete: file:line citations, quoted plan or source lines, named tools, the cap value "two failed cases", counts. Vague: Variant 1 "an explicit post-run handoff"; Variant 2 "for example", "such as" in fix text.
- DC. Variant 1 cites plan lines 22, 61, 75-79, 91, 93 and `source.md:31`; all exist (checked in the plan). Variant 2 cites plan lines 22, 24, 36-37, 47, 66, 75, 93, 96, 97, `source.md:20-32,38`, `harness.py:750-771` and the matrix rows INF-003 and INF-005 (confirmed in `.dev/reflect/pre-briefFixSource-20261208152948/artifacts/coverage-matrix.md`).
- SC. The cards are YAML with no H2 headings. The content-bearing section of a card is a finding entry, so the unit is the finding entry (3 against 8). Sensitivity: counting the 8 top-level keys instead gives 1.000 for both and Variant 1 quant_score 0.9163; the selected base does not change (see Combined Scoring).

## Qualitative Scoring (50% weight) - Additive Binary Rubric

Each cell is Claim-Evidence-Verdict: the claim is the criterion, the evidence is a quote or section reference from the card (or "none found"), the verdict is the final one after the position-bias step. The criteria are read for a reviewer card that reviews a plan. "Source requirements" means the 16 items listed above.

### Completeness (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|-----------|----|-------------|----|-------------|
| C1 Covers all explicit requirements | NOT MET | 12 of 16 items touched; nothing on T1, R1, A1, A5 (searched F1 to F3 and `checked`) | MET | F5 (Task 1, R1, A1), F8 (Task 2), F2/F8 (Task 3), F1 (Task 4), F3/F7 (Task 5), F6 "148-passed baseline" |
| C2 Addresses edge cases and failure scenarios | MET | F2 "Task 3 makes wait_relay raise on the exact question-menu failure"; F3 "an ordinary assertion failure only increments the existing counter" | MET | F1 menu-raise path; F7 "the blocked path that the first criterion allows"; F2 wrapped menu text |
| C3 Includes dependencies and prerequisites | MET | F2 "Task 4 records ... after wait_relay returns, but Task 3 makes wait_relay raise"; F1 "Keep the separate gated paid run as the last implementation task" | MET | `checked` "uses handle \"h\", so the plan's screen patch is needed to keep the live Orca from being called" |
| C4 Defines success or completion criteria | MET | F2 fix "Add a free test that raises the menu HarnessError through the real case context and checks the saved coordinator_tools list" | MET | F2 fix "Have Task 5's report say whether the check ever matched or missed on a real screen"; F7 fix "Make the line 97 criterion conditional on go.md existing" |
| C5 Specifies out-of-scope items | MET | `checked` "No commands were run and no files were changed. Installed flag parsing, test results and paid behavior remain unverified." | NOT MET | No statement of what was not run or not checked; `checked` lists only what was read (searched all findings and `checked`) |
| **Subtotal** | **4/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|-----------|----|-------------|----|-------------|
| K1 No factual errors or hallucinated claims | MET | F2 `test_terminal_asks_real.py:125-126` (`wait_relay` before `check_scan`) and F3 `budget.py:37` (`MAX_FAILED_CASES = 2`) both checked against the live files | NOT MET | F3 says "Task 5 lists V2, V3, title and sweep"; plan line 93 has no V2 or V3 (grep of the plan: no match). The code facts in F1 (call sites 318, 378, 525, 601, 662; `Suite.save` at 750-771) are correct |
| K2 Approaches feasible within constraints | MET | F2 fix (record at case end, test through the real case) is feasible; F3 offers a spec-compatible branch "obtain an explicit spec decision to retain the existing two-failure policy" next to the first-failure stop | MET | F1 fix "in the `finally` of `case` before `suite.save`, or in Suite.save when `self.coordinator.transcript` is set" |
| K3 Terminology used consistently | MET | Grades Blocking with tags Missing, Decision, Drift used the same way in all three findings | MET | Grades Medium and Note used the same way in all eight findings |
| K4 No internal contradictions | MET | IC 1.000: no opposing claims found | NOT MET | `checked` "None of the findings ... misses a required deliverable in substance" against F1 "the list is missing in exactly the failure this plan targets" and F4 "never says who opens the PR required by the spec" |
| K5 Claims supported by evidence or rationale | NOT MET | F3 premise: Task 5 needs a first-failure stop. No evidence found that the spec asks for one; `source.md:24` says run C0 to C6 once and "a failure is a finding", and the plan stops through the cap of two (`budget.py:37`). F1 is graded Blocking though the PR is a step after the run (`source.md:31` "after the run") | MET | Every finding carries a quoted line or file:line; F1 states the deciding fact "Suite.save copies the coordinator transcript and screen (harness.py:750-771)" |
| **Subtotal** | **4/5** | | **3/5** | |

### Structure (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|-----------|----|-------------|----|-------------|
| S1 Logical ordering | MET | F1 Constraints, F2 Tasks 3 to 5, F3 Task 5: plan order | MET | F1 to F5 Medium, F6 to F8 Note: grade order, Notes last |
| S2 Consistent hierarchy depth | MET | Same seven fields in every finding | MET | Same seven fields in every finding |
| S3 Separation of concerns | MET | One concern per finding; `checked` holds the read list | MET | `checked` holds the confirmed points apart from the findings |
| S4 Navigation aids | MET | `id` F1 to F3 and a `plan_ref` per finding | MET | `id` F1 to F8 and a `plan_ref` per finding |
| S5 Follows the card conventions | MET | persona, model_class, model, verdict, self_confidence, findings, checked, reviewer_model_self_report all present | MET | Same fields all present; F6 `plan_ref` points to the coverage matrix named in the brief's slice, accepted after re-evaluation |
| **Subtotal** | **5/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|-----------|----|-------------|----|-------------|
| L1 Unambiguous language | MET | F1 fix "Add an explicit post-run handoff assigning the required pull request to the coordinator"; no hedges found | NOT MET | F1 fix "for example in the `finally` of `case` ... or in Suite.save ... or change Task 5"; F5 "Pin a phrase such as"; F2 "may wrap" leave the choice open |
| L2 Concrete rather than abstract | MET | Named files, lines, symbols in each fix | MET | Named files, lines, symbols in each fix |
| L3 Clear purpose per section | MET | Each claim opens with its one-sentence point | MET | Each claim opens with its one-sentence point |
| L4 Terms defined on first use | MET | The grade words and `HarnessError` are the brief's vocabulary and code names, each used with its context | NOT MET | "INF-003", "INF-005", "A4", "A2" and "V2, V3" are used without a gloss (F1, F3, F6) |
| L5 Actionable next steps | MET | A `fix` in every finding | MET | A `fix` in every finding |
| **Subtotal** | **5/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|-----------|----|-------------|----|-------------|
| R1 At least 3 risks with likelihood and impact | MET | F2 (likely on "the exact question-menu failure", impact: failed case loses the list); F3 (default two-failure cap, impact: later paid cases still spend); F1 (PR deliverable unowned) | MET | F1 (fires on the targeted failure, impact: Task 5 list unfillable); F2 (on a narrower terminal, impact: falls back to the full wait); F5 (impact: a brief without the clause passes) |
| R2 Mitigation per risk | MET | A `fix` for F1, F2, F3 | MET | A `fix` for F1 to F8 |
| R3 Failure modes and recovery | MET | F2 fix records the list "in the case-finalization or evidence-saving path"; F3 "report later cases as skipped with a reason" | MET | F1 fix at the end of every case; F7 blocked path |
| R4 External dependencies and their failure | NOT MET | Only "Installed flag parsing ... remain unverified" in `checked`; no failure scenario worked out | MET | F8 "Task 2 also has no branch for the case where `claude --help` lists a different flag spelling" |
| R5 Detection or validation mechanism | MET | F2 "free test ... through the real case context"; F3 "test it before spending" | MET | F1 "Add an A4 test for the menu-raise path"; F2 "Task 5's report say whether the check ever matched or missed" |
| **Subtotal** | **4/5** | | **5/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|-----------|----|-------------|----|-------------|
| E1 Collection boundaries (empty, single, max) | NOT MET | No finding or `checked` line on empty or missing data (searched F1 to F3 and `checked`) | MET | `checked` "timing.records (it raises on a missing file, so tool_names must catch that, as the plan says)"; F1 "C6 passes `notes.setdefault(ask_id, {})`" |
| E2 State across component boundaries | MET | F2 "wait_relay raise ... bypasses the new recording statement"; F3 the counter and `suite.halted` | MET | `checked` "a HarnessError raised in the probe leaves wait_for before any sleep and sets suite.halted through case" |
| E3 Guard condition gaps | MET | F2 (recording statement unguarded on the raise path); F3 (stop guard) | MET | F2 (substring guard on wrapped text); F5 (clause unpinned); F7 (unconditional criterion) |
| E4 Count divergence | MET | F3 "default is two failed cases" against the first failure | MET | F1 "delivered_within_limit only at ... (C1, C2, C4, C5, C6)": five of seven cases |
| E5 Interaction effects | MET | F2 Task 3 raise against Task 4 recording | MET | F1 Task 3 against Task 4; `checked` "the new brief pins do not break the model-id or absolute-path checks" |
| **Subtotal** | **4/5** | | **5/5** | |

Edge Case Floor Rule: both variants score at least 1/5 (V1 4/5, V2 5/5); both are eligible as base.

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness | 4/5 | 4/5 |
| Correctness | 4/5 | 3/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 5/5 | 3/5 |
| Risk Coverage | 4/5 | 5/5 |
| Invariant & Edge Case Coverage | 4/5 | 5/5 |
| **qual_score** | **26/30 = 0.8667** | **25/30 = 0.8333** |

## Position-Bias Mitigation

Pass 1 evaluated Variant 1 then Variant 2 (input order). Pass 2 evaluated Variant 2 then Variant 1 (reverse order), each criterion read again from the card text without the Pass 1 verdicts in view. The 30 criteria per variant (60 verdicts) gave 54 agreements and 6 disagreements. Each disagreement was re-evaluated with both passes' evidence side by side.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| K1 No factual errors | V2 | MET | NOT MET | DISAGREE | NOT MET: Pass 2 checked each item of F3's list against plan line 93 and found "V2, V3" absent from the plan |
| K5 Claims supported | V1 | MET | NOT MET | DISAGREE | NOT MET: Pass 2 found no source line asking for a first-failure stop (`source.md:24` asks one run, a failure is a finding); the evidence shown in F3 only proves the cap of two |
| K2 Approaches feasible | V1 | MET | NOT MET | DISAGREE | MET: the first-failure stop in F3's fix cuts C3 to C6, but the same fix offers a spec-compatible branch |
| S5 Card conventions | V2 | MET | NOT MET | DISAGREE | MET: F6's `plan_ref` names the coverage matrix of the brief's slice, a listed review artifact |
| R1 Risks with likelihood and impact | V1 | MET | NOT MET | DISAGREE | MET: F2 and F3 state when the risk fires and what it costs, the same standard as applied to V2 |
| E1 Collection boundaries | V2 | MET | NOT MET | DISAGREE | MET: `checked` names the missing-file case of `timing.records` and the empty list the plan requires |

Disagreements re-evaluated: 6
Final verdicts changed from Pass 1: 2 (K1 for V2, K5 for V1); changed from Pass 2: 4

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| 1 (analyzer, haiku) | 0.4113 | 0.4333 | **0.8446** | 0 of 15 points won outright (4 split) |
| 2 (qa, opus) | 0.4889 | 0.4167 | **0.9056** | 11 of 15 points won outright = 73% (4 split) |

**Margin**: 6.1 points (above the 5% threshold)
**Tiebreaker applied**: No

Sensitivity check, not used for the decision: if section_coverage counts the 8 top-level YAML keys (1.000 for both), Variant 1 scores 0.8915 and Variant 2 scores 0.9056. The margin is then 1.4 points, below the threshold, and the tiebreaker applies: debate performance (Step 2 Scoring Matrix) gives Variant 2 eleven outright wins and Variant 1 none, so Variant 2 is selected on that route too. Convergence was 40% (NOT_CONVERGED), so base selection rests on these scores and not on a converged debate.

## Selected Base: Variant 2 (qa card, opus class, `claude-gw-tier1a[1m]`)

### Selection Rationale

- Coverage: Variant 2 touches all 16 source items (all five tasks, R1 to R5, A1 to A6); Variant 1 misses Task 1, R1, A1 and A5 (RC 1.000 against 0.750). This is the largest gap in the quantitative layer.
- Debate evidence: Variant 2 won 11 of 15 diff points outright, among them S-001 (85%), C-004 (80%), C-005 (75%), C-006 (80%), C-007 (85%), C-002 (70%), X-003 (70%) and A-001 (85%). Variant 1 won none outright; the four split points (C-001, C-003, X-001, X-002) were each ruled by the judge at 65 to 70% with a mixed result.
- Qualitative layer: close (Variant 1 26/30, Variant 2 25/30). Variant 2 is stronger on Risk Coverage (the flag-spelling and wrapped-text dependencies) and on edge cases (missing file, five of seven cases); Variant 1 is stronger on Correctness (internal consistency) and Clarity.
- The weaknesses of Variant 2 that cost it points are fixable in the merge by taking small pieces from Variant 1: the verdict and grade of the recording defect (K4, X-001, X-002), the explicit statement of what was not run (C5), and the plain wording (L1, L4). Variant 1's weaknesses (three findings, two over-graded, the first-failure stop) are not fixable by adding material, because the card is short and its Blocking grades were not upheld (X-003, C-003).

### Strengths to Preserve from Base

1. The three-tier grading (Medium and Note below Blocking) that follows the review brief's grading rule (S-001, 85%; A-002 STATED).
2. The findings Variant 1 lacks, all with a quoted source line: C-004 wrapped menu text, C-005 first-time gates table, C-006 unpinned "only tool" clause, C-007 coverage matrix gaps, C-008 unconditional report criterion, C-009 fixture and flag-spelling (U-002 to U-007).
3. The deciding fact for the recording defect: `Suite.save` copies the coordinator transcript and screen on every case exit (`harness.py:750-771`), so R4 stays met whatever grade the defect gets (A-001 REJECT, 85%).
4. The `checked` paragraph with its list of confirmed points (start_worker coverage of the sender and C2 launches, C4's four-argument call unchanged, the model-id and absolute-path pins unaffected, `timing.records` raising on a missing file).
5. The call-site count in F1 (`delivered_within_limit` runs only in C1, C2, C4, C5, C6; C6 nests under the ask id), which shows Task 5's per-case list cannot be filled from the notes.

### Strengths to Incorporate from Non-Base Variants

1. From Variant 1, F2 (`plan_ref` "Task 3, line 61; Task 4, lines 75-79; Task 5, line 93"): the Blocking grade for the Task 4 recording placement, with the fix "Record the tool list in the case-finalization or evidence-saving path ... Add a free test that raises the menu HarnessError through the real case context" (C-001, X-002; judge 70%, Blocking with R4 still met through `Suite.save`).
2. From Variant 1, `verdict: FAIL` (X-001; judge 65%): one Blocking finding stands, so the merged verdict is FAIL.
3. From Variant 1, F1: the missing owner of the pull request, kept at Medium with the one-line fix from Variant 2's F4 (C-002, X-003, A-003 QUALIFY; judge 70%).
4. From Variant 1, F3: the unclear stop wording at plan line 91 and the evidence `budget.py:37`, `budget.py:201-204`, `test_terminal_asks_real.py:94-99`, re-graded Medium, with the fix "stop means do not start another run" and the cap named, not a new first-failure stop (C-003; judge 70%, split; U-001).
5. From Variant 1, `checked`: "No commands were run and no files were changed. Installed flag parsing, test results and paid behavior remain unverified." (fills Completeness C5 of the base).



