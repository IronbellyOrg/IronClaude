# Base Selection Report

- Generated: 2026-12-03T12:38Z
- Variants: V1 = variant-1-original.md (reviewer 1 card, opus:analyzer, 10 findings N1-N10); V2 = variant-2-original.md (reviewer 2 card, haiku:qa, 6 findings QA-1..QA-6)
- Artifact type: pre-execution review verdict (reflect reviewer card)
- Source requirements for RC: the 31 diff points of diff-analysis.md (S-001..S-002, C-001..C-015, X-001..X-003, U-001..U-008, A-001..A-003) plus the 12 invariant-probe findings INV-001..INV-012 = 43
- Evaluation: dual pass by the orchestrator itself, sequential (pass 1 order V1, V2; pass 2 order V2, V1), disagreements re-evaluated with both passes' evidence

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 (opus:analyzer) | Variant 2 (haiku:qa) |
|--------|--------|---------------------------|----------------------|
| requirement_coverage | 0.30 | 0.767 (33/43: diff points 25/31, INV 8/12) | 0.512 (22/43: diff points 19/31, INV 3/12) |
| internal_consistency | 0.25 | 1.000 (0 contradictions / 17 claims) | 0.900 (1 contradiction / 10 claims) |
| specificity_ratio | 0.15 | 1.000 (0 vague indicators; every finding carries file:line, 20 file:line citations) | 1.000 (0 vague indicators; 7 file:line citations) |
| dependency_completeness | 0.15 | 1.000 (8/8 internal refs resolve) | 0.750 (3/4 internal refs resolve) |
| section_coverage | 0.15 | 1.000 (3 sections / max 3) | 0.667 (2 sections / max 3) |
| **quant_score** | | **0.930** | **0.741** |

Computation details:

- **RC, V1 covers**: S-001, S-002, C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-012, C-013, C-014, C-015, X-001, X-002, X-003, U-001..U-005, A-001, A-002 (25); INV-003 (N4), INV-006 (N10 read bound), INV-007 (N10 one format for both hooks), INV-008 (status F3), INV-009 (N7), INV-010 (N6), INV-011 (N5 class placement), INV-012 (N9) (8). Misses C-008, C-011, U-006, U-007, U-008, A-003, INV-001, INV-002, INV-004, INV-005.
- **RC, V2 covers**: S-001, S-002, C-001, C-002, C-005, C-006, C-007, C-008, C-011, C-015, X-001..X-003, U-006..U-008, A-001, A-002, A-003 (19); INV-009 (QA-5), INV-011 (QA-2 cites the class loop :807-819), INV-012 (QA-3 "writer and readers") (3).
- **IC, V1**: claims = verdict line, N1-N10, six status lines F1-F6. Verdict "four Blocking findings: N1, N2, N3, N4" matches the grades of N1-N4; no opposing claims found.
- **IC, V2**: claims = verdict line, QA-1..QA-6, three coverage-audit claims. Contradiction: QA-2 is "Blocking (Decision)" while the card itself notes "Reviewer graded this MEDIUM in the evidence column" (X-003). The header pair `model: claude-gw-tier2` / `reviewer_model_self_report: OpenAI GPT model` (C-015) is metadata about the routing, not a claim about the plan, and is not counted.
- **SR**: protocol formula concrete / (concrete + vague). Neither card contains any listed vague indicator ("appropriate", "as needed", "properly", "adequate", "should consider", "might", "various", "etc.", "best practices"), so both score 1.000. Density differs (V1 20 file:line citations in 37 lines, V2 7 in 25) but the formula does not weight it.
- **DC, V1**: verdict refs N1-N4 (4) and status refs (N2), (N3), (N8), (N4) (4), all defined. T1 F1..F6, plan lines, H6/H7 and code paths are external and excluded.
- **DC, V2**: "four Blocking, two Medium" (resolves to QA-1..QA-6), "the two omitted spans" (QA-6), "the abbreviated-option finding" (QA-4) resolve; "the evidence column" in QA-2 names a column the card does not contain (unresolved). "the 10 inferred" spec units are the plan's matrix (external, excluded).
- **SC**: sections as enumerated in diff-analysis S-001: V1 = Findings, Status of T1 findings, Not checked (3); V2 = Findings, Coverage audit (2). (A strict H2 count gives V1 2, V2 1 = 0.50; the S-001 enumeration is used because V2's findings block has no heading but is a section.)

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Each cell gives the final verdict and its CEV line: C = claim, E = evidence (quote or section), V = verdict. Pass-by-pass verdicts are in the Position-Bias Mitigation section.

### Completeness (5 criteria)

| Criterion | Variant 1 | Evidence (CEV) | Variant 2 | Evidence (CEV) |
|-----------|-----------|----------------|-----------|----------------|
| Covers all explicit requirements | NOT MET | C: not all 43 source requirements covered. E: no mention of the worker test (U-008), the older-guard test (C-008), source.md:7/:14 (C-011), the scope rule (A-003), INV-001/002/004/005 — searched Findings, Status, Not checked. V: NOT MET | NOT MET | C: not covered. E: no N1 design-table point (C-004), no `find -exec`/`rebase -x` point (C-003), no older identity hook (C-009), 3 of 12 INV — searched QA-1..QA-6, Coverage audit. V: NOT MET |
| Addresses edge cases/failures | MET | C: met. E: N3 "`git add --f .env` and `git add --forc .env` pass"; N4 "`find . -name .env -exec git add -f {} +`, `git rebase -x ...`"; N10 "a valid record plus a third line". V: MET | MET | C: met. E: QA-3 "accepts `issue..9`"; QA-4 "`--f` and `--forc` stage ignored files"; QA-2 "explicit protected and non-canonical branchless cases". V: MET |
| Includes dependencies/prerequisites | MET | C: met. E: N1 "adds the two new messages to that table only in Task 4 (plan line 70), which runs after Task 3 and which Task 3 does not depend on (plan line 68)". V: MET | MET | C: met. E: QA-1 "Task 3's required hook-suite pass lacks two migration steps"; QA-6 "explicit execution precondition". V: MET |
| Defines success/completion criteria | MET | C: met. E: N3 "add acceptance rows for --f and --forc"; N2 "add tests/cli/test_install_hooks.py to the acceptance commands"; N4 "add acceptance rows for the find -exec and rebase -x forms". V: MET | MET | C: met. E: QA-2 "require every push to be denied, but LL-PUSH-BRANCH specifically for otherwise-permitted canonical pushes"; QA-4 "acceptance adds abbreviated-option denial cases"; QA-5 "asserting worktree-level enforcement". V: MET |
| Specifies out-of-scope items | MET | C: met. E: "Not checked: git and tests not run; docs/designs/sc-issue-claim-pipeline-flag.md rows IR-1, LA-2, D5 not read." V: MET | MET | C: met. E: Coverage audit "No commands or tests were run; the abbreviated-option finding relies on the supplied scratch verification"; QA-6 "Traceability omission, not a violation". V: MET |
| **Subtotal** | **4/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | Variant 1 | Evidence (CEV) | Variant 2 | Evidence (CEV) |
|-----------|-----------|----------------|-----------|----------------|
| No factual errors / hallucinated claims | MET | C: met. E: the debate verified N1 (C-004 95%), N4 (C-003 95%, launch-level-guard.sh:715, :601-607, :727) and N5's test rows; concessions were about grades, not facts; N3 discloses "Reviewer did not run git". V: MET | MET | C: met (after re-evaluation). E: every QA claim the debate checked held (C-005, C-006 at :739-745, :807-819); the GPT self-report vs the tier2 alias is routing metadata, not a claim about the plan. V: MET |
| Technical approaches feasible | MET | C: met. E: N3 "treat any non-empty prefix of --force (--f through --force) as forced"; N4 "detect in two places: the table under `add`, and the whole-text scan next to :602-607". V: MET | MET | C: met. E: QA-1 "migrate that worker test (keep the full-level case, assert the two-line full-submit binding)"; QA-3 "forbid the substring `..` in the shared rule". V: MET |
| Terminology consistent | MET | C: met. E: one grade vocabulary throughout (Blocking (Missing/Decision), Medium, Note); level names FS/full-submit used consistently. V: MET | NOT MET | C: not met. E: QA-2 carries two grades for one finding: "Blocking (Decision)" and "(Reviewer graded this MEDIUM in the evidence column ...)". V: NOT MET |
| No internal contradictions | MET | C: met. E: IC 1.000; verdict "four Blocking findings: N1, N2, N3, N4" matches the findings. V: MET | NOT MET | C: not met. E: QA-2 Blocking vs MEDIUM (IC 0.900). V: NOT MET |
| Claims supported by evidence | MET | C: met. E: every finding N1-N10 cites file:line, e.g. N7 "orca_worktree.py:1015, :1158-1164 ... :1213-1216; launch-job-identity.sh:183-184 ... :500-502". V: MET | MET | C: met. E: QA-1 tests/hooks/test_launch_level_guard_worker.py:369-395; QA-2 launch-level-guard.sh:739-745, :807-819; QA-6 source.md:7, source.md:14. V: MET |
| **Subtotal** | **5/5** | | **3/5** | |

### Structure (5 criteria)

| Criterion | Variant 1 | Evidence (CEV) | Variant 2 | Evidence (CEV) |
|-----------|-----------|----------------|-----------|----------------|
| Logical section ordering | MET | C: met. E: verdict, then findings ordered Blocking (N1-N4), Medium (N5-N8), Note (N9-N10), then status of T1, then Not checked. V: MET | MET | C: met. E: verdict, QA-1..QA-4 Blocking, QA-5..QA-6 Medium, Coverage audit. V: MET |
| Consistent hierarchy, no orphans | MET | C: met. E: H1 title, two H2 sections, flat numbered findings. V: MET | MET | C: met (after re-evaluation). E: H1 title, one H2 "Coverage audit"; the findings block is unheaded but no subsection is orphaned. V: MET |
| Separation of concerns | MET | C: met. E: "## Findings" vs "## Status of T1 findings" vs "Not checked". V: MET | MET | C: met. E: findings vs "## Coverage audit". V: MET |
| Navigation aids | MET | C: met. E: verdict line names N1-N4; findings carry "(T1 F1)", "(T1 F2)"; status maps "F1 confirmed, wider (N2)". V: MET | NOT MET | C: not met. E: verdict gives counts only ("four Blocking, two Medium"), no ids; no cross-references between QA items. V: NOT MET |
| Follows artifact-type conventions | MET | C: met. E: header fields (persona, model_class, model, self-report, confidence), verdict, graded findings each with Evidence and Fix. V: MET | NOT MET | C: not met (after re-evaluation). E: QA-2 "(Reviewer graded this MEDIUM in the evidence column ...)": one finding carries two grades, against the one-grade-per-finding card convention (diff S-002). V: NOT MET |
| **Subtotal** | **5/5** | | **3/5** | |

### Clarity (5 criteria)

| Criterion | Variant 1 | Evidence (CEV) | Variant 2 | Evidence (CEV) |
|-----------|-----------|----------------|-----------|----------------|
| Unambiguous language | MET | C: met. E: no hedge words; N6 states an explicit decision "owner decides (a) ... or (b) ...". V: MET | NOT MET | C: not met. E: QA-2's grade is ambiguous (Blocking in text, MEDIUM in evidence). V: NOT MET |
| Concrete rather than abstract | MET | C: met. E: N4 names commands and lines (:809, :828). V: MET | MET | C: met. E: QA-3 "use `issue..9` as the concrete negative case". V: MET |
| Each section has a clear purpose | MET | C: met. E: "## Status of T1 findings" opens "F1 confirmed, wider (N2)". V: MET | MET | C: met. E: "## Coverage audit" opens "12 spec units audited". V: MET |
| Acronyms/terms defined on first use | NOT MET | C: not met. E: FS, T1, G3, H6, H7, PUSHFORM, FORCEADD, LL-BROKEN used undefined (N4, N5, N9, status). V: NOT MET | NOT MET | C: not met. E: PUSHBR (QA-2), "spec units", "the 10 inferred" used undefined. V: NOT MET |
| Actionable next steps | MET | C: met. E: every finding ends "Fix: ..." naming a task. V: MET | MET | C: met. E: every QA item ends "Fix: ...". V: MET |
| **Subtotal** | **4/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | Variant 1 | Evidence (CEV) | Variant 2 | Evidence (CEV) |
|-----------|-----------|----------------|-----------|----------------|
| >=3 risks with probability and impact | NOT MET | C: not met (after re-evaluation). E: impact is stated (N7 "every Bash call of that FS session is blocked"), probability is not stated for any risk. V: NOT MET | NOT MET | C: not met. E: grades only; no probability for any QA item. V: NOT MET |
| Mitigation for each risk | MET | C: met. E: N1-N10 each carry a Fix. V: MET | MET | C: met. E: QA-1..QA-6 each carry a Fix. V: MET |
| Failure modes and recovery | MET | C: met. E: N7 "Fails closed"; N9 "fails closed at H7"; N6 residual script-push path. V: MET | MET | C: met (after re-evaluation). E: QA-5 names the failure mode (older guard reading a two-line record) and the safe outcome "asserting worktree-level enforcement". V: MET |
| External dependencies and failure scenarios | MET | C: met. E: N3 git long-option prefix matching; N7 older installed identity hook; "state that `superclaude install` refreshes both together". V: MET | MET | C: met. E: QA-4 git option abbreviation; QA-5 pre-change guard. V: MET |
| Monitoring/validation mechanism | MET | C: met. E: N7 "add a version line to the identity hook and check it"; N2 tests/cli in acceptance commands. V: MET | MET | C: met. E: QA-5 compatibility test; QA-4 denial cases. V: MET |
| **Subtotal** | **4/5** | | **4/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Variant 1 | Evidence (CEV) | Variant 2 | Evidence (CEV) |
|-----------|-----------|----------------|-----------|----------------|
| Collection boundaries (empty, single, max) | MET | C: met. E: N10 "guard reads at least one byte more than the longest valid record"; N9 "255 characters (handoff.py:170), the plan caps at 200". V: MET | NOT MET | C: not met (after re-evaluation). E: QA-3 only restates the plan rule's "length" clause; no size boundary is analysed — searched QA-1..QA-6, Coverage audit. V: NOT MET |
| State interactions across components | MET | C: met. E: N7 guard version stamp read (orca_worktree.py:1158-1164) but identity hook only checked registered (:1213-1216); N10 "one exact format for both hooks". V: MET | MET | C: met. E: QA-5 older guard against the record written by Task 1; QA-1 worker test vs Task 1 writer. V: MET |
| Guard condition gaps | MET | C: met. E: N3 prefix gap; N4 "only sees a git word in command position". V: MET | MET | C: met. E: QA-3 `issue..9` accepted by shared rule; QA-4 abbreviations. V: MET |
| Count divergence / off-by-one | MET | C: met. E: N10 "A read capped at the exact valid length would accept a valid record plus a third line"; N1 rename of `test_design_table_holds_all_eighteen_ids`. V: MET | NOT MET | C: not met. E: no count or range analysis — searched QA-1..QA-6, Coverage audit. V: NOT MET |
| Interaction effects when features combine | MET | C: met. E: N5 "`git push origin HEAD` (:2317) ... would give LL-PUSH-BRANCH if the new class precedes PUSHFORM in the loop (launch-level-guard.sh:809)". V: MET | MET | C: met. E: QA-2 "protected destinations keep their earlier protected-class denial (launch-level-guard.sh:739-745, :807-819)". V: MET |
| **Subtotal** | **5/5** | | **3/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness | 4/5 | 4/5 |
| Correctness | 5/5 | 3/5 |
| Structure | 5/5 | 3/5 |
| Clarity | 4/5 | 3/5 |
| Risk Coverage | 4/5 | 4/5 |
| Invariant & Edge Case Coverage | 5/5 | 3/5 |
| **qual_score** | **27/30 = 0.900** | **20/30 = 0.667** |

### Invariant & Edge Case Floor Check

| Variant | Invariant & Edge Case score | Floor (>=1/5) | Eligible as base |
|---------|-----------------------------|---------------|------------------|
| V1 | 5/5 | passed | yes |
| V2 | 3/5 | passed | yes |

Floor not suspended (no variant at 0/5).

## Position-Bias Mitigation

Pass 1 order: V1, V2. Pass 2 order: V2, V1. All 60 criterion verdicts (30 per variant):

| # | Criterion | V1 P1 | V1 P2 | V2 P1 | V2 P2 | V1 final | V2 final |
|---|-----------|-------|-------|-------|-------|----------|----------|
| 1.1 | Covers all requirements | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET |
| 1.2 | Edge cases/failures | MET | MET | MET | MET | MET | MET |
| 1.3 | Dependencies/prerequisites | MET | MET | MET | MET | MET | MET |
| 1.4 | Success criteria | MET | MET | MET | MET | MET | MET |
| 1.5 | Out of scope | MET | MET | MET | MET | MET | MET |
| 2.1 | No factual errors | MET | MET | NOT MET | MET | MET | MET (re-eval) |
| 2.2 | Feasible approaches | MET | MET | MET | MET | MET | MET |
| 2.3 | Terminology consistent | MET | MET | NOT MET | NOT MET | MET | NOT MET |
| 2.4 | No contradictions | MET | MET | NOT MET | NOT MET | MET | NOT MET |
| 2.5 | Claims supported | MET | MET | MET | MET | MET | MET |
| 3.1 | Logical ordering | MET | MET | MET | MET | MET | MET |
| 3.2 | Consistent hierarchy | MET | MET | NOT MET | MET | MET | MET (re-eval) |
| 3.3 | Separation of concerns | MET | MET | MET | MET | MET | MET |
| 3.4 | Navigation aids | MET | MET | NOT MET | NOT MET | MET | NOT MET |
| 3.5 | Artifact conventions | MET | MET | MET | NOT MET | MET | NOT MET (re-eval) |
| 4.1 | Unambiguous language | MET | MET | NOT MET | NOT MET | MET | NOT MET |
| 4.2 | Concrete | MET | MET | MET | MET | MET | MET |
| 4.3 | Section purpose | MET | MET | MET | MET | MET | MET |
| 4.4 | Terms defined | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET |
| 4.5 | Actionable next steps | MET | MET | MET | MET | MET | MET |
| 5.1 | >=3 risks, probability+impact | NOT MET | MET | NOT MET | NOT MET | NOT MET (re-eval) | NOT MET |
| 5.2 | Mitigation per risk | MET | MET | MET | MET | MET | MET |
| 5.3 | Failure modes/recovery | MET | MET | NOT MET | MET | MET | MET (re-eval) |
| 5.4 | External dependencies | MET | MET | MET | MET | MET | MET |
| 5.5 | Monitoring/validation | MET | MET | MET | MET | MET | MET |
| 6.1 | Collection boundaries | MET | MET | NOT MET | MET | MET | NOT MET (re-eval) |
| 6.2 | Cross-component state | MET | MET | MET | MET | MET | MET |
| 6.3 | Guard gaps | MET | MET | MET | MET | MET | MET |
| 6.4 | Count divergence | MET | MET | NOT MET | NOT MET | MET | NOT MET |
| 6.5 | Interaction effects | MET | MET | MET | MET | MET | MET |

### Disagreement log (re-evaluated with both passes' evidence)

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation reasoning |
|-----------|---------|--------|--------|-----------|-------|-------------------------|
| 2.1 No factual errors | V2 | NOT MET (header self-report "OpenAI GPT model" vs `model: claude-gw-tier2`, read after V1's matching self-report) | MET (no QA claim about the plan was refuted in the debate) | DISAGREE | MET | The criterion concerns claims in the artifact's subject matter. The self-report is routing metadata: a gateway alias can map to a non-Claude model, so it is not shown to be false. No QA finding was refuted (C-005, C-006 verified). |
| 3.2 Consistent hierarchy | V2 | NOT MET (findings sit under H1 with no heading while Coverage audit has an H2) | MET (no orphaned subsection) | DISAGREE | MET | The criterion is "no orphaned subsections"; none exists. The missing findings heading is a navigation issue, already scored NOT MET under 3.4, so not double-counted. |
| 3.5 Artifact conventions | V2 | MET (header fields, verdict, graded findings with Fix) | NOT MET (QA-2 carries two grades) | DISAGREE | NOT MET | A reviewer card gives one grade per finding; QA-2's own text concedes a second, conflicting grade in its evidence column. Pass 1 did not weigh that sentence. |
| 5.1 Risks with probability and impact | V1 | NOT MET (no probability anywhere) | MET (N7 impact "every Bash call ... blocked", "Fails closed") | DISAGREE | NOT MET | The criterion needs both probability and impact; V1 states impact only. Pass 2 credited impact statements as if they were both. |
| 5.3 Failure modes and recovery | V2 | NOT MET (read after V1's explicit "Fails closed" wording) | MET (QA-5 names failure mode and safe outcome) | DISAGREE | MET | QA-5 states the failure mode (older guard reading a two-line record) and the required safe behaviour ("worktree-level enforcement"); that meets the criterion on its own terms. Pass 1 was anchored on V1's wording. |
| 6.1 Collection boundaries | V2 | NOT MET (no size boundary analysed) | MET (QA-3 mentions "length") | DISAGREE | NOT MET | QA-3 quotes the plan rule's list "(characters, first character, length, reserved names)"; it analyses the `..` substring, not a size boundary. No empty, single or maximum case is examined. |

Disagreements re-evaluated: 6 (1 for V1, 5 for V2)
Final verdicts changed relative to pass 1: 4 (V2 2.1, V2 3.2, V2 5.3 NOT MET -> MET; V2 3.5 MET -> NOT MET)
Final verdicts kept from pass 1: 2 (V1 5.1, V2 6.1)
Net effect on scores versus pass 1 alone: V1 unchanged (27/30); V2 +2 (18/30 -> 20/30).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (opus:analyzer) | 0.465 | 0.450 | **0.915** | 16 of 28 decided points won (57%), not needed |
| V2 (haiku:qa) | 0.370 | 0.333 | **0.704** | 12 of 28 decided points won (43%), not needed |

Debate count from the scoring matrix of debate-transcript.md: 31 points, 3 shared (A-001..A-003, winner "both"), 28 decided.

**Margin**: 0.211 (21.1 percentage points), above the 5% threshold
**Tiebreaker applied**: No

## Selected Base: Variant 1 (opus:analyzer)

### Selection Rationale

V1 leads on both layers. Quantitatively it covers 33 of 43 source requirements against 22, including both unique High-value points that V2 missed (C-003/U-001 forced add outside command position; C-004/U-002 design-table ordering) and 8 of 12 invariant-probe findings against 3. It has no internal contradiction and every internal reference resolves. Qualitatively it scores 27/30 against 20/30, with the gap in Correctness (V2's QA-2 double grade), Structure (no ids in V2's verdict line, the double grade) and Invariant & Edge Case Coverage (V1's N10 read-bound off-by-one and N9 size caps have no V2 counterpart). Both pass the edge-case floor. The debate matrix agrees (V1 won 16 of 28 decided points), though V2 won the grade disputes on C-002, C-005, C-006 and C-007, which the refactor plan carries over.

### Strengths to Preserve from Base

1. Dense file:line evidence on every finding (N1-N10), including the four-file plugin-copy evidence of N2 (tests/hooks/test_launch_level_guard.py:4753-4758; tests/hooks/test_launch_level_guard_l2_tokens.py:149-151; tests/cli/test_install_hooks.py:977-980, :1142-1145).
2. N1 (design-table rows needed by Task 3 tests) and N4 (two-place forced-add detection with :601-607, :715, :727, :809, :828), both unique and High value.
3. N5's class-loop placement instruction (after PROTECTED and PUSHFORM) and its `git push origin HEAD` (:2317) case.
4. N6, N7, N8 (residual script push, older identity hook, one-word-record statements) and N10's exact-format point.
5. The "Status of T1 findings" section (F1..F6 mapping) and the "Not checked" disclosure.

### Strengths to Incorporate from Non-Base Variants

1. From V2 QA-1 (second half), U-008: the worker integration test tests/hooks/test_launch_level_guard_worker.py:369-395 that pins a branchless one-word full-submit record; Blocking (Missing) (C-005 split).
2. From V2 QA-2, C-006/X-003: plan line 59 ("every push ... by LL-PUSH-BRANCH") cannot hold; require every push denied, LL-PUSH-BRANCH only for otherwise-permitted canonical pushes; Blocking (Decision), merged with V1's class-loop placement.
3. From V2 QA-3, C-007/X-001: the `..` inconsistency graded Blocking (Decision) by the convergence ruling, with `issue..9` as the concrete negative case for the writer and both readers.
4. From V2 QA-4, C-002: Blocking (Safety) grade for the abbreviated `--force` gap and the scratch-run observation that `--f` and `--forc` stage ignored files.
5. From V2 QA-5, C-008/U-006: a compatibility test for older hooks, widened per INV-009 to cover the older identity hook as well as the older guard.
6. From V2 QA-6, C-011/U-007: source.md:7 and source.md:14 missing from the matrix, as a Note.
7. From V2 QA-1 (A-003): the plan's scope rule (plan line 23) must explicitly allow the mirror copies under plugins/superclaude/hooks/scripts/.
8. From V2 Coverage audit: the statement that no commands or tests were run and that the abbreviated-option finding rests on the scratch verification, merged into the "Not checked" disclosure.
