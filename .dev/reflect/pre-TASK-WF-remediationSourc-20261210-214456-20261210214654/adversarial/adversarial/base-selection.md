# Base Selection Report

<!-- Step 3 of sc:adversarial Mode A, written by the debate orchestrator 2026-12-10T22:20Z. Inputs: variant-1-original.md, variant-2-original.md, diff-analysis.md, debate-transcript.md, round1-*.md, round2-*.md, invariant-probe.md, ../../artifacts/inf-rows.yaml (65 INF rows). Debate status carried forward: convergence 25/26 (96.2%), BLOCKED_BY_INVARIANTS on INV-001 and INV-009; this step force-selects by score as the transcript states. -->

- Variant 1 (V1): analyzer persona, Sonnet (self-reported), FAIL, 8 findings.
- Variant 2 (V2): qa persona, Haiku (not verified), FAIL, 2 findings.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| requirement_coverage (RC) | 0.30 | 0.538 (35/65) | 0.600 (39/65) |
| internal_consistency (IC) | 0.25 | 0.905 (1 - 2/21) | 0.700 (1 - 3/10) |
| specificity_ratio (SR) | 0.15 | 0.905 (19/21) | 0.600 (6/10) |
| dependency_completeness (DC) | 0.15 | 1.000 (8/8 + 11/11) | 1.000 (4/4 + 2/2) |
| section_coverage (SC) | 0.15 | 1.000 (4/4) | 1.000 (4/4) |
| **quant_score** | | **0.823** | **0.745** |

### Computation details

**RC.** The 65 INF rows carry ids, so RC counts an INF id as covered when a finding's `refs` list names it, or the card's body touches its specific subject (a file:line, a test or a rule named in the row). A generic count such as "Spec units audited: 66" covers nothing by itself.

- V1 refs (11): INF-009, 012, 015, 016, 018, 022, 025, 034, 039, 055, 060. Body touches (24 more): INF-002 and 008 (code of record f4aa02101, V1:8); 019 (models.py :242-244, V1:14); 020, 021 and 003 (classify :1075/:1090 checked; F1 discusses `and not stale`, V1:14, V1:25); 023 (report.py :899-919, V1:14); 026 and 045 (report-text test, V1:19); 027 and 056 (`observe` callers with the new keyword, V1:16); 005 and 029 (`coverage_excluded` closing, V1:25); 028, 048 and 051 (path.stem vs sessionId and the `orca:D1` case, V1:43); 032 (relay.py :308-323, V1:14); 040 (test construction, V1:25); 043 and 044 (exact-dict test targets, V1:15); 050 (row seen again, V1:44); 052, 053 and 054 (S9 `check()` path, V1:18). Total 35/65 = 0.538.
- V2 refs (2): INF-001, 039. Body touches (37 more): 002 and 008 (V2:11); 003, 005 and 012 (F1, V2:18); 020 and 021 (formula from the source, V2:27); 040 (test construction, V2:27); 014 (Goal repeats the other limits, V2:19); 013, 035, 036, 018, 019, 025, 037, 038, 041, 024, 043, 044, 045, 028, 048, 046, 049, 050, 056, 060, 055, 032, 033, 053, 054, 057, 058, 059 (the per-task acceptance list, V2:33). Total 39/65 = 0.600. Most of V2's extra coverage comes from one adherence sentence (V2:33) that the debate found partly wrong (X-002); IC and the qualitative Correctness dimension carry that penalty, RC does not.

**IC.** Scorable claims are the specific, falsifiable statements counted in diff-analysis.md; contradictions are claims contradicted inside the card or by the verified evidence.

- V1: 21 claims (10 "checked and found correct" bullets, 8 findings, 3 risks). Contradictions 2: the `JOIN_PATH` cause (C-001, partly held, conceded in round1-variant-1.md concession 1) and "never relayed again" (contradicted by plan:81, diff-analysis shared-assumption row 6; conceded). IC = 1 - 2/21 = 0.905.
- V2: 10 claims (F1, three F1 rationale steps, F2, "66 audited / 63 adherent", the drift count, "Tasks 1-6 each cover their acceptance items", "unmatched rows mostly stated", the notes limit). Contradictions 3: severity HIGH (V2:18) vs MAJOR (V2:43) (S-004); "Tasks 1-6 each cover their acceptance items" (X-002); "63 adherent" (X-002, X-003). IC = 1 - 3/10 = 0.700.

**SR.** Concrete = carries a file:line, a number, a named symbol or test; vague = no anchor or a hedge word ("mostly").

- V1: concrete 19 (10 checked bullets, 8 findings, risk 1 with probes :935); vague 2 (risk 2 "never relayed again" and risk 3 "a shorter `--window`", no anchor). 19/21 = 0.905.
- V2: concrete 6 (F1, F2, three rationale steps, drift line naming INF-001/INF-039); vague 4 (the 66/63 counts, "Tasks 1-6 each cover", "mostly stated", the notes limit). 6/10 = 0.600.

**DC.** Internal references only (finding ids between body and block, section cross-references, INF ids in `refs`); external paths are excluded.

- V1: body F1-F8 all present in the block (8/8); 11 `refs` all valid INF ids (11/11). 1.000.
- V2: table F1/F2 match block F1/F2 (2/2); "### F1 — Why" and the adherence summary's F1 reference resolve (2/2); 2 `refs` valid (2/2). 1.000.

**SC.** H2 headings: V1 4 (What I checked, Findings, Risks, Findings block); V2 4 (Deviations, Adherence summary, Notes, Findings block). Max 4. Both 1.000.

**quant_score.**

- V1 = 0.30×0.538 + 0.25×0.905 + 0.15×0.905 + 0.15×1 + 0.15×1 = 0.1615 + 0.2262 + 0.1357 + 0.1500 + 0.1500 = **0.823**
- V2 = 0.30×0.600 + 0.25×0.700 + 0.15×0.600 + 0.15×1 + 0.15×1 = 0.1800 + 0.1750 + 0.0900 + 0.1500 + 0.1500 = **0.745**

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Claim-Evidence-Verdict per criterion. A MET verdict cites the variant; no evidence means NOT MET. The verdicts below are the final ones after both passes (see Position-Bias Mitigation).

### Completeness (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|
| Covers all explicit requirements from the source | NOT MET | Misses the rollout limit at source.md:13 (C-010; conceded, round1-variant-1.md concession 5); searched all V1 sections | MET | Audits every unit including the rollout limit: "Spec units audited: 66 (65 inferred rows plus the omitted rollout boundary)" (V2:31); correctness of the verdicts is scored under Correctness |
| Addresses edge cases and failure scenarios | MET | F1 cut-tail path-B case (V1:25); F5 non-dict `ask_coverage` (V1:33) | MET | F1 "a cut transcript associated with a Dispatch also enters the unjoined loop" (V2:18) |
| Includes dependencies and prerequisites | MET | "Task 5 depends only on Task 1, Task 6 on Tasks 4 and 5" (V1:21); "The owner must choose before Task 3" (V1:25) | MET | "needs an explicit scope decision before execution" (V2:27) |
| Defines success or completion criteria | MET | F5 "assert `excluded_rows(payload) == frozenset()` and `check() == 0`" (V1:33); F2 replacement acceptance (V1:27) | NOT MET | Only "resolve that scope decision" (V2:43); no criterion for when it is resolved; searched Deviations, F1 rationale, Adherence summary, Notes |
| Specifies what is out of scope | MET | "did not run tests; did not check mirrored plugin copies" (V1:62); "Excluded rows appear only in JSON ... acceptable" (V1:39) | MET | "Record it as an outcome limit, not as an added release task" (V2:44); "no tests, shell or git run" (V2:38) |
| **Subtotal** | **4/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|
| No factual errors | NOT MET | `JOIN_PATH = "B"` given as the cause (V1:25), read only at classify.py:894 (C-001); "never relayed again" (V1:25, V1:44) contradicted by plan:81 | NOT MET | "Tasks 1-6 each cover their acceptance items" (V2:33) false for Task 1 (X-002) |
| Technical approaches feasible | MET | Option (a) `stale and idx not in joins.left` is buildable (C-002 held: unjoined loop skips only `joins.taken`, classify.py:1069) | MET | "Record it as an outcome limit" (V2:44) is feasible; the F1 remedy is a decision, which is feasible |
| Terminology consistent | MET | One scale CRITICAL/MAJOR/MINOR in body and block (V1:25-39, V1:50-57) | NOT MET | HIGH/LOW in the table (V2:18-19) vs MAJOR/MINOR in the block (V2:43-44) (S-004) |
| No internal contradictions | MET | No claim in V1 contradicts another V1 claim; its two errors are against external evidence | NOT MET | F1 graded HIGH (V2:18) and MAJOR (V2:43) |
| Claims supported by evidence | MET | Every finding carries file:line (V1:25-39) and the block cites them (V1:50-57) | NOT MET | "fully adherent at plan level: 63" (V2:31) has no per-unit evidence and is wrong (X-002, X-003) |
| **Subtotal** | **4/5** | | **1/5** | |

### Structure (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|
| Logical section ordering | MET | Verdict, checked, findings, risks, block (V1:10-58) | MET | Verdict, deviations, rationale, summary, notes, block (V2:7-45) |
| Consistent hierarchy depth | MET | H1 then four H2, no orphans (V1:5, :12, :23, :41, :47) | MET | "### F1" sits under "## Deviations" (V2:14, V2:21) |
| Separation of concerns | MET | Checked-correct vs findings vs residual risks are separate sections | MET | Deviations table vs adherence summary vs notes |
| Navigation aids | MET | F-ids shared by body and block; INF refs | MET | F-ids shared by table, rationale and block |
| Follows artifact-type conventions | MET | findings-v2 block with plan/spec roles and repo-relative paths (V1:50-57; round2-variant-1.md point 5) | MET | Deviations table required by the reflect-reviewer agent definition plus the findings-v2 block (round2-variant-2.md point 1; S-005 unresolved) |
| **Subtotal** | **5/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|
| Unambiguous language | MET | Direct statements, e.g. "Use `no assistant\s+record` multiline or check by reading" (V1:31) | NOT MET | "mostly stated in plan constraints or prose" (V2:34) |
| Concrete rather than abstract | MET | Exact guard expression and exact assertions (V1:25, V1:33) | NOT MET | The blocking remedy is "an explicit scope decision" (V2:27), a general direction |
| Each section has a clear purpose | MET | Section titles state purpose (V1:12, :23, :41, :47) | MET | "Deviations", "Adherence summary", "Notes", "Findings block" |
| Terms defined on first use | NOT MET | "path-A", "path-B", "S14", "A-001", `JOIN_PATH` used without definition (V1:25, V1:39) | NOT MET | "Dispatch-associated", "Drift" undefined (V2:18) |
| Actionable next steps or decision points | MET | Two options, owner chooses before Task 3, live-id check first (V1:25) | MET | Decision point "resolve that scope decision before execution" (V2:43) |
| **Subtotal** | **4/5** | | **2/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|
| At least 3 risks with probability and impact | NOT MET | Three risks (V1:43-45) but none has a probability | NOT MET | Two deviations only (V2:18-19) |
| Mitigation for each risk | NOT MET | Risks 2 and 3 (V1:44-45) have none | NOT MET | F1 has no mitigation (V2:43) |
| Failure modes and recovery | MET | Failure: unseen ask closes as `coverage_excluded`; recovery: option (a) or (b) (V1:25) | NOT MET | Failure mode named (V2:18), no recovery |
| External dependencies and their failures | NOT MET | No external system or rollout dependency named; searched all sections | MET | Release and Coder template update (V2:19) |
| Monitoring or validation mechanism | MET | Path-B test, live-id check, multiline Grep, exact asserts (V1:25, :31, :33) | NOT MET | Names the gap in the planned test (V2:27) but proposes no check |
| **Subtotal** | **2/5** | | **1/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|
| Collection boundaries (empty, single, max) | MET | Empty-set result for malformed `excluded_rows` (V1:33) | NOT MET | No collection boundary discussed |
| State interactions across components | MET | Sweep classifier to ask store via `coverage_excluded` (V1:25); `path.stem` vs `sessionId` (V1:43) | MET | Orca handle in probes vs the classifier's unjoined loop (V2:24-25) |
| Guard condition gaps | MET | Missing guard on Orca-matched tails; proposed `idx not in joins.left` (V1:25) | MET | Unconditional stale exclusion reaches Dispatch-associated tails (V2:27) |
| Count divergence (off-by-one, inclusive/exclusive) | NOT MET | No off-by-one or boundary inclusivity point; searched all sections | NOT MET | None |
| Interaction effects when features combine | MET | Stale rule × path-B join (V1:25); stale rule × S14 "every open worker terminal" (V1:39) | MET | Stale rule × production join (V2:18) |
| **Subtotal** | **4/5** | | **3/5** | |

### Qualitative Summary

| Dimension | V1 | V2 |
|---|---|---|
| Completeness | 4/5 | 4/5 |
| Correctness | 4/5 | 1/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 4/5 | 2/5 |
| Risk Coverage | 2/5 | 1/5 |
| Invariant & Edge Case Coverage | 4/5 | 3/5 |
| **qual_score** | **23/30 = 0.767** | **16/30 = 0.533** |

## Edge Case Floor Check

| Variant | Invariant & Edge Case score | Floor (>=1/5) | Eligible as base |
|---|---|---|---|
| V1 | 4/5 | passed | Yes |
| V2 | 3/5 | passed | Yes |

## Position-Bias Mitigation

Pass 1 scored V1 then V2; Pass 2 scored V2 then V1. Criteria where the passes agreed are not listed (53 of 60 verdicts agreed).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Re-evaluation | Final |
|---|---|---|---|---|---|---|
| Completeness 1, covers all explicit requirements | V2 | MET | NOT MET | DISAGREE | Pass 2 marked it down for wrong adherence verdicts; the criterion asks whether the requirements are addressed, and V2 addresses every unit including the rollout limit (V2:31). Wrong verdicts are scored under Correctness 1 and 5 | MET |
| Correctness 2, approaches feasible | V2 | MET | NOT MET | DISAGREE | Pass 2 read "no approach for F1" as infeasible; the criterion scores feasibility of what is proposed, and both proposals (a decision, a Goal note) are feasible | MET |
| Correctness 5, claims supported by evidence | V2 | MET | NOT MET | DISAGREE | Pass 1 looked only at F1 and F2; the 63/66 adherence claim (V2:31) is a scorable claim with no evidence and was conceded wrong (round1-variant-2.md concession 1) | NOT MET |
| Structure 5, artifact-type conventions | V2 | MET | NOT MET | DISAGREE | Pass 2 cited the panel brief's findings-v2-only rule; round2-variant-2.md point 1 shows the reflect-reviewer agent definition requires the taxonomy table, so V2 followed a binding contract; S-005 stays unresolved, so no penalty here. Its scale mismatch is scored under Correctness 3 and 4 | MET |
| Clarity 2, concrete rather than abstract | V2 | MET | NOT MET | DISAGREE | Pass 1 counted the concrete evidence column; the criterion is about the actions, and the only remedy for the blocking finding is a general "scope decision" (V2:27) | NOT MET |
| Risk 3, failure modes and recovery | V2 | MET | NOT MET | DISAGREE | The criterion needs both; V2 names the failure mode (V2:18) and no recovery | NOT MET |
| Risk 4, external dependencies | V1 | MET | NOT MET | DISAGREE | Pass 1 counted the live recheck data and the Orca join; neither is named as an external dependency with a failure scenario (`JOIN_PATH` is an internal constant), and V1 misses the release and template dependency (C-010) | NOT MET |

Disagreements re-evaluated: 7. Final verdicts changed from Pass 1: 4 (V2 Correctness 5, V2 Clarity 2, V2 Risk 3, V1 Risk 4). Final verdicts changed from Pass 2: 3 (V2 Completeness 1, V2 Correctness 2, V2 Structure 5).

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate points won |
|---|---|---|---|---|
| V1 (analyzer) | 0.412 | 0.383 | **0.795** | 16 |
| V2 (qa) | 0.373 | 0.267 | **0.639** | 4 |

**Margin**: 0.156 (above the 0.05 threshold).
**Tiebreaker applied**: No. For the record, every tiebreaker level would also pick V1: L1 debate points V1 16 vs V2 4; L2 Correctness V1 4/5 vs V2 1/5; L3 input order V1 first.

## Selected Base: Variant 1 (analyzer, Sonnet self-reported)

### Selection Rationale

V1 wins both layers. On the quantitative layer V2 covers more INF rows (0.600 vs 0.538), but most of that comes from one adherence sentence (V2:33) that the debate found wrong for Task 1 (X-002); V1 is more consistent (0.905 vs 0.700) and more specific (0.905 vs 0.600). On the qualitative layer the gap is Correctness (4/5 vs 1/5) and Clarity (4/5 vs 2/5): V1's findings each carry file:line evidence and an exact remedy, and V1 keeps one severity scale. The debate agrees: V1 won 16 of 26 points, and V2's own advocate recommended V1 as the base (round2-variant-2.md, "Updated assessment of Variant 1"). V1 has two conceded errors (the `JOIN_PATH` cause and "never relayed again") that the refactor plan replaces with V2's evidence.

The debate ended BLOCKED_BY_INVARIANTS on INV-001 and INV-009. Selecting a base does not resolve them; the refactor plan carries both into the merged card as findings.

### Strengths to Preserve from Base

1. The "What I checked and found correct" record (V1:12-21; S-002, V1 90%).
2. F2: the Task 1 acceptance check cannot catch a bad contract edit; the real pins are under `tests/skills/` (C-003, X-002, V1 95%).
3. F8: the Task 1 sentence does not name the accepted risk that the Amendment says it names (C-009, X-003, V1 90-95%).
4. F4-F7 with their exact remedies (C-005 to C-008, V1 80-90%), and F3 as MINOR (C-004, V1 70%).
5. The two concrete options for F1 and the path-B test (C-002, V1 85%; A-001 EQUAL), now framed by INV-001.
6. The residual-risk section (S-003, V1 90%; C-011, V1 75%), with the plan:81 correction.
7. One severity scale and the CRITICAL grade for F1 (S-004 V1 90%; X-001 V1 80%, refs/reviewer-spec.md:82 per round2-variant-1.md).
8. Block citations to repo-relative code with role `spec` (S-007, V1 85%).

### Strengths to Incorporate from Non-Base Variants

1. From V2 F1 rationale (V2:23-25): the `assigneeHandle` mechanism (probes.py:581 at integration) as the reason Orca-worker cut tails stay unjoined, replacing `JOIN_PATH` (C-001, U-011, V2 95%).
2. From V2 F1 rationale (V2:27): the conflict is a scope decision inside the source, source.md:3 against :11 and :19, not a false sentence in the plan (C-013 V2 90%; A-002 V2 85%; U-012).
3. From V2 F2 (V2:19, V2:44): the rollout limit at source.md:13 missing from the plan Goal (plan:15), as MINOR (C-010 V2 95%; U-013).
4. From V2 Notes (V2:38): the honest limit on what F1 proves about the live rows, now replaced by the live result from the invariant probe (C-012; INV-001).
