# Base Selection Report

Mode A, 2 variants, depth standard. V1 is `variant-1-original.md` (reviewer 1 card, persona analyzer, sonnet slot). V2 is `variant-2-original.md` (reviewer 2 card, persona qa, haiku slot). Both cards review the plan `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md` (PLAN) against its design `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md` (SOURCE). Other short names follow `adjudication.md`: WTEST `tests/skills/test_worker_contract.py`, QTEST `tests/commands/test_closeout_command.py`, CTEST `tests/skills/test_closeout_protocol.py`, COMMAND `src/superclaude/commands/closeout.md`. Card line numbers are the line numbers of the two variant files in this folder.

Facts used for scoring were re-read during this step: COMMAND:39-41, WTEST:4588, 4617-4620 and 4641-4647, QTEST:55-62, 91-104 and 131-140, CTEST:4137-4151, WTEST:2815-2826, `src/superclaude/skills/sc-closeout-protocol/SKILL.md:18, 60, 77`, `docs/designs/sc-closeout.md:144, 153, 155, 157`, `src/superclaude/skills/sc-implement-protocol/SKILL.md:97, 115`, every `uv run pytest` line in PLAN (145, 161, 175, 186, 199, 219), and PLAN:50, 98, 126, 132, 142, 165, 196, 211, 216, SOURCE:260, 310, 312, 329, 333, 436, 440. All matched the adjudication.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 (analyzer) | V2 (qa) |
|--------|--------|---------------|---------|
| requirement_coverage | 0.30 | 0.429 (6 of 14) | 0.179 (2.5 of 14) |
| internal_consistency | 0.25 | 0.957 (1 contradiction in 23 claims) | 0.923 (2 contradictions in 26 claims) |
| specificity_ratio | 0.15 | 0.920 (23 concrete, 2 vague) | 0.929 (26 concrete, 2 vague) |
| dependency_completeness | 0.15 | 0.750 (3 of 4 internal references resolve) | 1.000 (6 of 6) |
| section_coverage | 0.15 | 0.400 (2 H2 of max 5) | 1.000 (5 H2 of max 5) |
| **quant_score** | | **0.678** | **0.724** |

### Requirement Coverage (RC): computation

Source requirements are the adjudicated findings of `adjudication.md`: M-1 to M-6 and N-1 to N-8. The brief says "ten", but it names fourteen ids (six M plus eight N), so the denominator is 14. All fourteen count as requirements with equal weight, as the protocol's formula (matched / total) has no weights. A variant covers a finding when it states that defect with the right cause (1). If it states the defect but gives the wrong cause, it gets partial credit (0.5).

| Id | Grade | V1 | V2 |
|----|-------|----|----|
| M-1 O9 limit overlaps the key phrase | Blocking | 0. V1:14 says the new O9 text "keeps all six pinned phrases" and never runs the new limit through the deletion test | 1. V2 F2 (V2:34-48, 88) gives the exact mechanism: `text.replace`, the key phrase is checked first, so the message is "O9 key phrase" |
| M-2 STOP rule refuses the value-less flag | Blocking | 0. V1:21 checks only Task 5's line budget | 1. V2 F3 (V2:50-58, 89) names COMMAND:39-41 and the refused invocation |
| M-3 Task 10 omits Task 7 | Medium | 1. V1 F1 (V1:32). It assumes a dependency-ordered run, while the executor runs in source order; the defect and its cause (the missing edge) are right | 0 |
| M-4 Task 12 classifies only `settle.sh` lines | Medium | 1. V1 F3 (V1:34) | 0 |
| M-5 no run after every edit group | Medium | 0 | 0.5. V2 F1 (V2:22-32, 87) states the frequency gap against SOURCE:333 and that the three-file run is first named at Task 13. That part is right: PLAN:219 is the only three-file command, and PLAN:145-199 run single files. Its cause, "earlier groups cannot pass it", is the overreach that the adjudication rejects: Correction 2, SOURCE:436, accepts the interim failures, and the real gap is that Tasks 4 to 7 name no run |
| M-6 `docs/designs/sc-closeout.md:144-157` stale | Medium | 0. V1:25 checks PROVENANCE only | 0 |
| N-1 Task 7 bullet "carries" the no-send rule | Note | 1. V1 F2 (V1:33) | 0 |
| N-2 "terminal close stay banned" | Note | 1. V1 F4 (V1:35) | 0 |
| N-3 Will bullet not checked in Task 5 | Note | 1. V1 F5 (V1:36) | 0 |
| N-4 Task 2 omits `make_work`, `resolve_repo` and the `n=` source | Note | 1. V1 F6 (V1:37) | 0 |
| N-5 `SKILL.md:18` validated-argument list | Note | 0 | 0 |
| N-6 stray value after `--handback-clear` | Note | 0 | 0. V2:58 discusses value-required against value-less options, not a stray value |
| N-7 option row position and argument-hint end | Note | 0 | 0. V2:58 asks Task 11 to check the STOP distinction, not order |
| N-8 V2 table labels differ from its block | Note | 0 | 0. V2 contains this defect and does not state it |
| **Total** | | **6 / 14 = 0.429** | **2.5 / 14 = 0.179** |

For information only, not used: weighting blocking 3, Medium 2 and Note 1 (22 points in all) gives V1 8/22 = 0.364 and V2 7/22 = 0.318. V1 still leads, by a much smaller margin, because V2 holds both blocking findings.

### Internal Consistency (IC): computation

V1 has 23 scorable claims: 17 in the analysis (V1:9-25, counting each trace bullet and the verdict) and 6 finding claims (V1:32-37). It has 1 contradiction:
- V1:9 "no blocking defect and six minor ones" and V1:27 "F1 to F6, all minor" are opposing claims to V1:32, which gives F1 `"severity":"MAJOR"`. The severity of F1 is stated two ways. Note that `diff-analysis.md` S-004 says V1's prose and block agree; this step found that they do not.
- IC = 1 - 1/23 = 0.957.

V2 has 26 scorable claims: 16 in F1 to F3 (V2:22-58), 3 table rows (V2:64-66), 4 in the verdict and adherence summary (V2:12-13, 70-73), 3 block claims (V2:87-89), and the method note V2:80. It has 2 contradictions:
- F1 is "MEDIUM" in the table (V2:64), but "Blocking (Missing)" in the same row and `"blocking":true` at V2:87.
- F3 is "MEDIUM" in the table (V2:66), but `"blocking":true` at V2:89.
- This is X-002 / N-8, counted once per finding. F2's "HIGH" against MAJOR is not a contradiction.
- The table's deviation categories (Drift, Regression) and the block categories use different schemes, so they are not counted as contradictions. They are scored under Correctness 3 and Structure 5.
- IC = 1 - 2/26 = 0.923.

### Specificity Ratio (SR): computation

Each substantive statement is classified as concrete or vague, never both; a hedged statement is vague. Headings, metadata lines 1-5 and the self-report lines are excluded.
- V1 has 25 statements: the 23 claims, plus V1:25 and the F3 claim each split in two. 2 are vague: V1:25 "Task 13's PROVENANCE edit may be a no-op", and the F3 claim (V1:34) "Tasks 3 to 5 add Markdown that may name a gh pr command". SR = 23/25 = 0.920.
- V2 has 28 statements: the 26 claims, plus V2:32's recommendation and V2:78. 2 are vague: V2:78 "substantially represented", which names no lines, and V2:32 "an explicit, consistent grouping and checking schedule", which does not say what the schedule is. V2:26 "not merely" is a negated contrast followed by concrete facts, so it is classed concrete. SR = 26/28 = 0.929.

### Dependency Completeness (DC): computation

Only references inside the card count. PLAN, SOURCE, test and DD/REQ/INF/Correction ids are external and excluded.
- V1 has 4 internal references: "F1 to F6 ... in the findings block below" (V1:27), "F1 is the most consequential" (V1:27), the findings block itself, and "the three run files" (V1:24). The last one is not resolved: the card never says which three files it means as a set, even though it names three test files one by one. DC = 3/4 = 0.750. If that phrase were counted as resolved, DC would be 1.000 and quant 0.716; the selection would not change.
- V2 has 6 internal references, all resolved: the short names PLAN and SPEC, defined at V2:15-18; F1, F2 and F3, referred to from the table at V2:64-66 and defined at V2:22, 34 and 50; and "identified above" (V2:64), which points back to F1's prose. DC = 6/6 = 1.000.

### Section Coverage (SC): computation

- V1 has 2 H2 headings: `## Analysis (analyzer lens)` and `## Findings block`.
- V2 has 5 H2 headings: `## Analysis`, `## Deviations`, `## Adherence summary`, `## Notes` and `## Findings block`.
- The maximum is 5, so V1 = 0.400 and V2 = 1.000.

### quant_score

- V1 = 0.30(0.4286) + 0.25(0.9565) + 0.15(0.920) + 0.15(0.750) + 0.15(0.400) = 0.1286 + 0.2391 + 0.1380 + 0.1125 + 0.0600 = **0.678**
- V2 = 0.30(0.1786) + 0.25(0.9231) + 0.15(0.9286) + 0.15(1.000) + 0.15(1.000) = 0.0536 + 0.2308 + 0.1393 + 0.1500 + 0.1500 = **0.724**

Honest reading: V2's quantitative lead comes from the form metrics, SC and DC (0.150 of weighted lead). V1 leads clearly on RC (0.075 weighted) because it found more of the adjudicated findings. Most of those are Medium findings and notes, though.

## Qualitative Scoring (50% weight): Additive Binary Rubric

The artifact type is a reviewer card for a pre-execution plan review. Criteria are read for that type: "requirements" are the adjudicated findings and the review brief, and "risks" are plan defects. Each cell gives the verdict and its evidence; the claim is the criterion named in the row. These are the final verdicts after the position-bias step. Pass 1 and pass 2 differences are listed in the next section.

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Covers all explicit requirements | NOT MET | Misses both blocking findings, M-1 and M-2, plus M-5, M-6 and N-5 to N-8 (RC 6/14). V1:9 says "no blocking defect" | NOT MET | Misses M-3, M-4, M-6 and N-1 to N-8 (RC 2.5/14) |
| Addresses edge cases and failures | MET | F1: "Run in dependency order, the pin would fail" (V1:32). F3: "An unlisted hit would fail Task 12's full-file acceptance" (V1:34). V1:13 covers the missing `dispatch=` case | MET | F2: the deletion path raises "O9 key phrase" (V2:42-46). F3: a valid invocation is refused (V2:58) |
| Includes dependencies and prerequisites | MET | F1 is a dependency defect (V1:32). V1:16-19 checks Task 1 against Task 2 and Task 8's forced edits | MET | F1: compatibility edits deferred to Tasks 8, 11 and 12 (V2:24-30) |
| Defines success or completion criteria | NOT MET | No verdict line, no recommended action, and no statement of what would make the plan pass. Searched V1:7-27 | MET | "Verdict: FAIL" (V2:13). "Recommended action: Correct the verification schedule, the overlapping O9 deletion check, and the no-value STOP rule before executing the plan" (V2:82) |
| Specifies out-of-scope items | NOT MET | No scope exclusion found. Searched V1:7-27 | MET | "I did not count the expressly deferred live checks or owner questions as omitted implementation work" (V2:79). "No command or test was run" (V2:80) |
| **Subtotal** | **2/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| No factual errors or hallucinated claims | NOT MET | The headline "no blocking defect" (V1:9) is refuted on the real test: WTEST:4617-4620 and 4641-4647 make Task 12's acceptance unpassable (M-1). V1's own advocate conceded this (debate-transcript.md:28) | MET | F2's mechanism matches WTEST:4588, 4617-4620 and 4641-4647. F3 matches COMMAND:41. F1's "first requires the combined three-file check at Task 13" matches PLAN:219, because 145-199 are single-file runs. The over-grading of F1 is a grading error, not a false fact (see the re-evaluation) |
| Technical approaches feasible | MET | The implied repairs are feasible: "Task 13's dependencies were corrected to add 7; Task 10's were not" (V1:32) implies adding the edge. "nothing tells the implementer to add it" (V1:35). Its tracing method is grounded in real test lines | MET | "This can be corrected in place without changing the command's line budget. Task 11 should also check that distinction" (V2:58). This matches the adjudicated repair for M-2 |
| Terminology consistent | NOT MET | Severity words conflict: "all minor" (V1:27) against `"severity":"MAJOR"` (V1:32) | NOT MET | Table severities MEDIUM and HIGH against block MAJOR (V2:64-66 against 87-89). The deviation category "Regression" (V2:65) is used in a pre-execution review where nothing has regressed |
| No internal contradictions (cross-check with IC) | NOT MET | IC found 1 contradiction (F1's severity) | NOT MET | IC found 2 contradictions (F1 and F3 are MEDIUM and blocking) |
| Claims supported by evidence | MET | Every finding carries plan or spec citations with quotes (V1:32-37). The trace bullets cite test lines (V1:14-23) | MET | Every finding cites test and command lines (V2:28-29, 40-44, 56; block V2:87-89) |
| **Subtotal** | **2/5** | | **3/5** | |

### Structure (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Logical section ordering | MET | Analysis (V1:7), then Findings block (V1:29) | MET | Analysis, Deviations, Adherence summary, Notes, then Findings block (V2:20, 60, 68, 75, 84) |
| Consistent hierarchy depth | MET | Two H2 headings with bold labels inside; nothing orphaned | MET | H3s F1 to F3 sit only under Analysis (V2:22, 34, 50); nothing orphaned |
| Clear separation of concerns | MET | "What traces cleanly" (V1:11) is kept apart from "Defects found" (V1:27) and the block | MET | Narrative, table, summary and notes are separate sections |
| Navigation aids | MET | "in the findings block below" (V1:27) and the ids F1 to F6 | MET | Short-name key (V2:15-18), F-ids cross-referenced in the table, "identified above" (V2:64) |
| Follows artifact-type conventions | NOT MET | The brief's format check caps claims at 300 characters. F2 is 379, F3 is 346 and F6 is 301 (measured with jq). The card had to be re-asked (debate-transcript.md:12) | NOT MET | 10 absolute citation paths where the brief requires repo-relative ones (V2:87-89). Deviation taxonomy labels are used in a pre-execution review (V2:64-66). It was re-asked (debate-transcript.md:12) |
| **Subtotal** | **4/5** | | **4/5** | |

### Clarity (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Unambiguous language | NOT MET | A reader cannot tell whether F1 is minor (V1:27) or MAJOR (V1:32) | NOT MET | A reader cannot tell whether F1 and F3 are MEDIUM (V2:64, 66) or blocking (V2:13, 87, 89) |
| Concrete rather than abstract | MET | Line-level claims throughout, for example "The command is 98 lines now. One option row plus one Will bullet gives exactly 100" (V1:21) | MET | "`text.replace(limit, \"\")`", "`O9 key phrase`, not `O9 limit`" (V2:38, 46) |
| Each section has a clear purpose | MET | V1:9 states the scope of the analysis; the block holds the findings | MET | Each H2 can be summed up in one sentence (V2:20-90) |
| Acronyms and terms defined on first use | NOT MET | DD-1, O9, `NEVER_IN_A_SCRIPT`, "the 13-token set" and "the three run files" are never defined (V1:9, 14, 16, 24) | NOT MET | Defines PLAN and SPEC (V2:15-18), but O9 (V2:34) and INF-148 (V2:32) are undefined |
| Actionable next steps | NOT MET | No recommended action or decision point. Searched V1:7-27 | MET | "Recommended action: ..." (V2:82) |
| **Subtotal** | **2/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| 3 or more risks with probability and impact | NOT MET | Six defects with an impact label, but no likelihood except conditions on F1 and F3 (V1:32, 34) | NOT MET | Three defects with severity. Only F2 carries a certainty ("follows directly from the checked source", V2:80) |
| Mitigation for each risk | NOT MET | No mitigation for F2, F3, F5 or F6 (V1:33, 34, 36, 37) | MET | The recommended action (V2:82) names a correction for each of F1, F2 and F3. F3's mitigation is specific (V2:58) |
| Failure modes and recovery | NOT MET | Failure modes are named (V1:32, 34), but no recovery or repair step is given | MET | Failure modes (V2:46, 58) with recovery: "corrected in place" and "Task 11 should also check that distinction" (V2:58) |
| External dependencies and their failure | MET | Checks the real test files and `settle.sh` (V1:16-22). F6 names `gh issue view` and `settle.sh:259` | MET | Checks the real test and command files (V2:28-29, 40-44, 56) |
| Monitoring or validation mechanism | MET | F5 names the test that catches the drift, QTEST:139 (V1:36). F1 names the pin that would fail (V1:32) | MET | F3: "Task 11 should also check that distinction" (V2:58). F1 asks for a checking schedule (V2:32) |
| **Subtotal** | **2/5** | | **4/5** | |

### Invariant and Edge Case Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Boundary conditions for collections | MET | "The `worker-release` count is 0 after Task 1 and 1 after Task 2" (V1:18). Missing `dispatch=` value (V1:13). Line cap "exactly 100" (V1:21) | MET | The empty-value boundary: an option with no value against "a flag with no value" (V2:52-58) |
| State interactions across components | MET | Task 7 writes the text that Task 10 pins (V1:32). `cmd_check` reads only the first ISSUE and TASK lines (V1:20) | MET | The new limit and the key phrase interact under the deletion test (V2:36-46). The command gate and the skill (V2:58) |
| Guard condition gaps | MET | F4, the ban list has no entry (V1:35). F6, the unguarded gate 8 issue source (V1:37) | MET | F3, the STOP-rule guard (V2:50-58) |
| Count divergence | MET | 98 + 2 = 100 lines (V1:21). Count 0 to 1 of `worker-release` (V1:18). 19 `kept` tokens (V1:12) | NOT MET | No count or range analysis. "without changing the command's line budget" (V2:58) asserts this without a count |
| Interaction effects when features combine | MET | `shared-handle` shares a sentence with `waiting-on-person` in the closed vocabulary (V1:14). Release-before-hand-back against the no-send rule (V1:33) | MET | The overlap of two pins under `text.replace` (V2:42) |
| **Subtotal** | **5/5** | | **4/5** | |

### Qualitative Summary

| Dimension | V1 | V2 |
|-----------|----|----|
| Completeness | 2/5 | 4/5 |
| Correctness | 2/5 | 3/5 |
| Structure | 4/5 | 4/5 |
| Clarity | 2/5 | 3/5 |
| Risk Coverage | 2/5 | 4/5 |
| Invariant and Edge Case Coverage | 5/5 | 4/5 |
| **qual_score** | **17/30 = 0.567** | **22/30 = 0.733** |

## Edge Case Floor Check

| Variant | Invariant and Edge Case score | Floor (1/5 or more) | Eligible as base |
|---------|-------------------------------|---------------------|------------------|
| V1 | 5/5 | passes | yes |
| V2 | 4/5 | passes | yes |

V1's 5/5 credits what it considered, not what it caught. It examined pin interactions (V1:14), but it missed the one interaction that blocks the plan (M-1).

## Position-Bias Mitigation

Pass 1 scored V1 then V2 on each criterion. Pass 2 scored V2 then V1. Agreement was 54 of 60 verdicts. The six disagreements were re-evaluated by setting both passes' evidence side by side; the re-evaluation verdict is final.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation |
|-----------|---------|--------|--------|-----------|-------|---------------|
| Correctness 1, no factual errors | V2 | MET | NOT MET | DISAGREE | MET | Pass 2 read F1's "defers ... to Task 13" as ignoring the runs at Tasks 1 and 8 to 12. PLAN:145-199 are single-file runs and PLAN:219 is the only three-file run, so the statement is true. "Earlier groups cannot pass it" is also true per Correction 2 (SOURCE:436). Over-grading is not a factual error |
| Correctness 2, feasible approach | V1 | MET | NOT MET | DISAGREE | MET | Pass 2 found no explicit repair. V1:32 states the repair by analogy (Task 13 was corrected to add the edge), and V1:35 states the gap. Both are feasible and cited |
| Risk 1, probability and impact | V1 | MET | NOT MET | DISAGREE | NOT MET | Neither pass could cite a likelihood for four of the six findings. Binary, no partial credit |
| Risk 1, probability and impact | V2 | MET | NOT MET | DISAGREE | NOT MET | Only F2 carries a certainty (V2:80). F1 and F3 carry none |
| Clarity 4, terms defined | V2 | NOT MET | MET | DISAGREE | NOT MET | Pass 2 credited the PLAN and SPEC key (V2:15-18). O9 and INF-148 stay undefined (V2:32, 34) |
| Invariant 4, count divergence | V2 | NOT MET | MET | DISAGREE | NOT MET | Pass 2 credited "without changing the command's line budget" (V2:58). It is an assertion with no count, and no range or off-by-one analysis appears |

Disagreements re-evaluated: 6. Final verdicts changed from pass 1: 2 (Risk 1 for V1 and for V2, both MET to NOT MET).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (sonnet:analyzer) | 0.339 | 0.283 | **0.622** | not needed (would have been 9 diff-point wins of 19) |
| V2 (haiku:qa) | 0.362 | 0.367 | **0.728** | not needed (would have been 6 diff-point wins of 19) |

- **Margin**: 0.106 (10.6 points), above the 5% threshold.
- **Tiebreaker applied**: No.

The tiebreaker was not reached. Had it run, V1 would have won it on diff-point count: 9 wins against 6, with 4 shared. V2's six wins include every point whose adjudicated grade is blocking (C-008, C-009, X-003) and the overall verdict (S-002, X-001). V1's nine wins are Medium points, Notes and form points.

## Selected Base: V2 (haiku:qa, reviewer 2 card)

### Selection Rationale

- V2 wins on both layers: quant 0.724 against 0.678, and qual 0.733 against 0.567. Combined it scores 0.728 against 0.622, clear of the tiebreaker band.
- What decides the qualitative layer, and what matters for a pre-execution review, is that V2 holds the only two findings that block the plan.
  - M-1, the O9 limit overlap: V2 F2 gives a precise and correct mechanism, verified at WTEST:4588, 4617-4620 and 4641-4647.
  - M-2, the STOP rule: V2 F3, verified at COMMAND:41 and QTEST:100.
- V2 also gives the merged card the frame it needs:
  - a FAIL verdict;
  - a recommended action;
  - an explicit statement of what was out of scope and that nothing was run;
  - a five-section layout that has room for both blocking repairs.
- V1 is the better audit of cross-task consistency. It also follows the brief's citation format more closely (repo-relative paths), though its claims break the 300-character cap. But its headline verdict, "no blocking defect", is wrong. Taking V1 as base would mean rewriting its verdict, adding the two blocking findings and adding a recommended action. That is a larger and riskier rewrite than adding V1's six findings to V2.
- Weaknesses of the base the merge must correct:
  - absolute citation paths (V2:87-89);
  - table and block severities that disagree (N-8);
  - deviation-taxonomy labels ("Drift", "Regression") in a pre-execution review;
  - F1 graded blocking where the adjudication grades it Medium (M-5), with its cause narrowed to "Tasks 4 to 7 name no run; Correction 2 accepts the interim failures";
  - no repair given for F2;
  - the "three blocking" count, which becomes "two blocking, four Medium, eight notes".

### Strengths to Preserve from Base

1. The F2 mechanism text (V2:34-48): key phrase checked first, `text.replace(limit, "")`, "O9 key phrase" in place of "O9 limit". This becomes the evidence of M-1.
2. The F3 analysis (V2:50-58), with the in-place, budget-neutral fix and the Task 11 check. This becomes the core of M-2, with the adjudicated wording added.
3. The verdict line and the recommended-action line (V2:13, 82), restated for the adjudicated counts and repairs.
4. The out-of-scope and method notes (V2:77-80).
5. The section layout: Analysis, a findings table, Adherence summary, Notes, Findings block (V2:20, 60, 68, 75, 84).
6. The short-name key for PLAN and SPEC (V2:15-18), with the paths made repo-relative.

### Strengths to Incorporate from Non-Base Variants

1. From V1 F1 (V1:32): Task 10 lacks the Task 7 edge. This becomes M-3 (Medium), with the source-order executor fact from `src/superclaude/skills/sc-implement-protocol/SKILL.md:115`.
2. From V1 F3 (V1:34): the write-verb scan walks Markdown under three roots. This becomes M-4 (Medium, conditional).
3. From V1 F2, F4, F5 and F6 (V1:33, 35-37): these become N-1 to N-4.
4. From V1's "What traces cleanly" list (V1:11-25): the verified-coverage summary, kept as evidence of what was checked. V1:14's O9 sentence must be qualified, because the six old pins hold but the new limit breaks the deletion test (M-1).
5. From V1's citation form: repo-relative paths, as required by the findings-v2 contract.
6. From `invariant-probe.md` (not a variant, but an input to the merge):
   - INV-006 becomes M-6;
   - INV-007, INV-008 and INV-010 become N-5, N-6 and N-7;
   - INV-003 and INV-005 become the repair scope of M-1 and M-2.
7. From `diff-analysis.md` X-002 / S-004: this becomes N-8.
