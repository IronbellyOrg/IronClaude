# Base Selection Report

Variants: V1 = reviewer-1 card (sonnet, analyzer), V2 = reviewer-2 card (haiku, qa), V3 = reviewer-3 card (opus, refactorer). Input order V1, V2, V3.

## Quantitative Scoring (50% weight)

Computed by a short deterministic script run on the three card texts (a fixed regex program; no judgement except one input noted below). "Source requirements" for RC are the five findings that survived the debate (F-A caller-override inventory, F-B Task 11 test scope, F-C format gate, F-D Depends-on lines, F-E Task 9 pointers), matched by grep anchors (`merge-executor`; `tests/audit`; `ruff format`; `Depends on`; `line 17|model-aliases.md:(3|17|50|150)|owns migration`). The cards carry no FR/NFR ids, so this is the protocol's section-level topic matching. The script was a temporary file outside the repository output and was removed after the run.

| Metric | Weight | V1 | V2 | V3 |
|--------|--------|----|----|----|
| requirement_coverage | 0.30 | 0.600 (3 of 5: F-A, F-D, F-E) | 0.200 (1 of 5: F-A) | 1.000 (5 of 5) |
| internal_consistency | 0.25 | 1.000 (0 contradictions in 46 claims) | 1.000 (0 in 12) | 1.000 (0 in 50) |
| specificity_ratio | 0.15 | 1.000 (46 concrete, 0 vague sentences) | 1.000 (12, 0) | 1.000 (50, 0) |
| dependency_completeness | 0.15 | 1.000 (F1-F4 all defined) | 1.000 (F1 defined) | 1.000 (F1-F5 all defined) |
| section_coverage | 0.15 | 1.000 (3 H2 sections) | 1.000 (3) | 1.000 (3) |
| **quant_score** | | **0.8800** | **0.7600** | **1.0000** |

Orchestrator input to IC: contradictions = 0 for every card. V3's sentence that the live proof "could pick one of them" conflicts with `source.md` ("outside the plan") only as an over-reach of consequence, and the debate dropped it (X-002); it is not an opposing claim inside the card.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Two independent judge passes (opus class, no access to the debate): pass 1 in input order V1, V2, V3; pass 2 in reverse order V3, V2, V1. Criteria were read for a plan-audit card, as stated in the judge prompts. Verdicts below are final after position-bias resolution. Evidence is shortened from the judges' CEV lines; NOT MET means no specific evidence or a verified factual defect.

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Covers all explicit audit obligations | MET | Verdict, F1-F4 graded, file:line, checked list, self-report | MET | Verdict, graded F1, retry.md:100/:187, checked list | MET | Verdict, F1-F5 graded, citations, checked list |
| Addresses edge cases and failure scenarios | MET | "acceptance criterion would pass while stating something false" | NOT MET | One failure scenario only | MET | CI format failure, unrun suites, dependency gaps |
| Includes dependencies/prerequisites | MET | F3 Task 9 should depend on Task 8 | NOT MET | Names spec item (5) only; no task dependencies (re-evaluated, final) | MET | F4 Task 6 needs Tasks 2-5, Task 8 needs 2-6 |
| Defines success/completion criteria | MET | Each finding has consequence or fix | MET | "FAIL. Task 1 requires an inventory conclusion contradicted" | MET | "FAIL. One Blocking finding (F1)", consequences |
| Specifies what is not checked | MET | "Not checked: issue 932 state and the HTTP 400 claim" | MET | "Runtime model selection ... not verified" | MET | "Not finished [INFERRED]: ... rf-*, deep-research" |
| **Subtotal** | **5/5** | | **3/5** | | **5/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| No factual errors or hallucinated claims | NOT MET | F2 "only" list of `model=` files omits `src/superclaude/cli/recommend/eval_pipeline.py:70` (orchestrator confirmed line 70 holds `model=model,`) | MET | retry.md:100, :187 verified | NOT MET | "`tools:` lines are YAML lists" false for `implement-retry-adviser.md:4` and `troubleshoot-analyst.md:5` (orchestrator confirmed; conclusion stands). Re-evaluated, final |
| Technical approaches are feasible | MET | Fix lists both callers, names three agents | NOT MET | No fix proposed | MET | Fix: add callers to line 28, amend line 32 |
| Terminology consistent and accurate | MET | Blocking/Medium/Note used consistently | NOT MET | "Drift", "MEDIUM", "Blocking (Decision)" mixed | MET | Labels consistent |
| No internal contradictions | MET | Verdict matches findings | MET | Grade reconciliation explicit | MET | "order works" agrees with F4 "no effect when run" |
| Claims supported by evidence | MET | Quotes retry.md:187, SKILL.md:406/:414 | MET | F1 evidence cites retry.md:100, :187 | MET | Each finding has file:line and spot-check result |
| **Subtotal** | **4/5** | | **3/5** | | **4/5** | |

### Structure (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Logical section ordering | MET | Verdict, Findings, What I checked, self-report | MET | Same order | MET | Same order |
| Consistent hierarchy depth | MET | H2 sections, F1 sub-bullets | MET | H2 sections | MET | H2 sections, flat F list |
| Separation of concerns | MET | Findings apart from checks | MET | Grading note apart from evidence | MET | Findings apart from checks |
| Navigation aids | MET | F1-F4 ids, verdict cites F1 | MET | F1 id, cross-refs | MET | F1-F5 ids, plan line numbers |
| Follows card conventions | MET | persona/model_class/confidence header | MET | Same | MET | Same |
| **Subtotal** | **5/5** | | **5/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Unambiguous language | MET | Exact quotes | NOT MET | Three severity labels for one finding | MET | Exact lines and consequences |
| Concrete rather than abstract | MET | Named agents and lines | MET | Named agent and retry.md lines | MET | Exact CI line, Makefile target |
| Each section has a clear purpose | MET | Sections map to verdict, findings, coverage | MET | Same | MET | Same |
| Terms defined on first use | NOT MET | "D12", "[INFERRED]", "Blocking (Decision)" undefined | NOT MET | "INF-008", "Drift" undefined | NOT MET | "CRLF", "Decision", "rf-*" undefined |
| Actionable next steps | MET | Explicit "Fix:" lines; F3, F4 say what to change | NOT MET | No step beyond "correcting the text" | MET | F1 "Fix:", F5 names the pointer correction |
| **Subtotal** | **4/5** | | **2/5** | | **4/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| At least 3 risks with consequence | MET | F1-F4 with consequences | NOT MET | One risk | MET | F1-F4 with likelihood and consequence |
| Mitigation for each risk | MET | A fix for every finding | NOT MET | No mitigation | NOT MET | F2 and F3 give no fix |
| Failure modes and recovery | MET | False acceptance pass; fix | NOT MET | Failure named, no recovery | MET | "executor either writes a false ... or fails"; fix |
| External dependencies and failure | MET | Retry ladder, troubleshoot `--models`, issue 932 | MET | Retry caller; env and gateway unverified | MET | CI, pre-commit, callers, issue 932 |
| Validation mechanism | MET | "per-agent caller check, not a pattern Grep" | NOT MET | None offered | MET | CI full suite and `ruff format --check` as detectors |
| **Subtotal** | **5/5** | | **1/5** | | **4/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Collection boundaries | MET | "50 files minus README minus 17 = 32" | MET | "existing selections excluded" | MET | README excluded, no frontmatter |
| State interactions across boundaries | MET | Per-call model beats frontmatter inherit | MET | Ladder overrides agent file | MET | Advisers launch on opus/rung alias |
| Guard-condition gaps | MET | Acceptance passes a false statement | MET | Incomplete inventory treated as satisfying INF-008 | MET | Gates omit the format check |
| Count divergence | MET | 9+7+4+4+8 = 32 | MET | Groups total 32 | MET | Task 10 grep matches exactly 12 |
| Interaction effects | MET | Task 9 wording vs lines 3/50/150 | MET | Source edit triggers plugin byte-equality test | MET | Task 6 grep needs Tasks 2-5 |
| **Subtotal** | **5/5** | | **5/5** | | **5/5** | |

### Qualitative Summary

| Dimension | V1 | V2 | V3 |
|-----------|----|----|----|
| Completeness | 5/5 | 3/5 | 5/5 |
| Correctness | 4/5 | 3/5 | 4/5 |
| Structure | 5/5 | 5/5 | 5/5 |
| Clarity | 4/5 | 2/5 | 4/5 |
| Risk Coverage | 5/5 | 1/5 | 4/5 |
| Invariant & Edge Case | 5/5 | 5/5 | 5/5 |
| **qual_score** | **28/30 = 0.9333** | **19/30 = 0.6333** | **27/30 = 0.9000** |

### Edge Case Floor Check

Invariant & Edge Case subtotal is 5/5 for all three variants, so all are eligible as base (floor is 1/5).

## Position-Bias Mitigation

Pass 1 totals: V1 28, V2 19, V3 28. Pass 2 totals: V1 28, V2 20, V3 27. Disagreements: 2 of 90 criterion-variant pairs; both re-evaluated by a third opus-class evaluator with both passes' evidence (verdict final).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Completeness 3 (dependencies/prerequisites) | V2 | NOT MET | MET ("Spec item (5) requires the pre-edit caller-override inventory") | DISAGREE | NOT MET (the quote names the requirement Task 1 covers, not what the finding depends on) |
| Correctness 1 (no factual errors) | V3 | MET | NOT MET (`tools:` lines claimed to be YAML lists; two Task 5 agents use scalar lines) | DISAGREE | NOT MET (a false checked-fact is an error even though the conclusion holds) |

Disagreements re-evaluated: 2
Final verdicts changed: 1 (V3 Correctness 1 from pass 1 MET to NOT MET; V2 Completeness 3 kept at pass 1 NOT MET)
Note: the same strict standard was applied to V1's Correctness 1 (both passes NOT MET). A lenient reading would add one point to V1 and V3, leaving the order unchanged.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (reviewer-1, sonnet:analyzer) | 0.4400 | 0.4667 | **0.9067** | 4 of 12 decided points = 33% |
| V2 (reviewer-2, haiku:qa) | 0.3800 | 0.3167 | **0.6967** | 2 of 12 = 17% |
| V3 (reviewer-3, opus:refactorer) | 0.5000 | 0.4500 | **0.9500** | 6 of 12 = 50% |

**Margin**: top two are V3 0.9500 and V1 0.9067: 4.33 points (0.0433), below the 5% threshold.
**Tiebreaker applied**: Yes, level 1 (debate performance, points won in Step 2). V3 won 6 decided points, V1 won 4; the gap (50% vs 33%) is not within 5%, so level 1 decides and levels 2 and 3 are not needed. (Correctness criteria count would have given V1 4 and V3 4: a tie.) The score ranking and the tiebreaker agree.

## Selected Base: Variant 3 (reviewer-3 card, opus:refactorer)

### Selection Rationale
V3 has the highest combined score (0.9500), wins the level-1 tiebreaker (6 of 12 decided points), and is the only card that raised all five surviving findings: it is the one base that needs the fewest insertions. Calibrated confidence was used as a weight: V3's F2 to F5 carry 0.70, 0.85, 0.90 and 0.90, and its F1 carries 0.85 against V1 and V2 at 0.90 each, which is why V1's F1 evidence and fix wording are pulled into the merge rather than ignored. V2's self-reported 0.97 was not used; its calibrated overall confidence is 0.72.

### Strengths to Preserve from Base
1. F2 and F3 (Task 11 test scope; `ruff format --check` gap) with their file:line evidence, unique to V3.
2. F1 fix naming plan lines 28 and 32 and both counterexamples, with the `docs/reference/model-aliases.md:180` corroboration.
3. F4 (Depends-on gaps for Tasks 6 and 8) and F5 (Task 9 pointers).
4. The "What I checked" and "Not finished" disclosure.

### Strengths to Incorporate from Non-Base Variants
1. From V1 F1: direct citations `retry.md:187`, `:189`; `troubleshoot` `SKILL.md:39`; the fix clause "per-agent-name sweep, list may be incomplete" and the acceptance naming of three agents.
2. From V1 F2: the method clause (Grep covered only literal `model: "<alias>"`; require a per-agent caller check), folded into F1's fix, no separate finding.
3. From V1 F3: Task 9 names Task 8's test but depends on Task 6 (plan line 108), folded into the Depends-on Note.
4. From V1 F4: acceptance wording at plan line 113 vs `model-aliases.md:3`, `:50`, `:150`, pin to `:33`, folded into the Task 9 pointers Note.
5. From V2 F1: `retry.md:100` (agent-type selection) as supporting cite and the link to coverage-matrix row INF-008 and spec item (5); V2's grade reconciliation is recorded.

### Facts not carried into the merge
- V3's sentence that the live proof "could pick one of them" (outside the plan per `source.md`; X-002).
- V3's check statement that `tools:` lines are YAML lists (false for two Task 5 agents; correctness judge).
- V1's "only" list of `src/superclaude/cli/` files with `model=` (incomplete by at least one line; correctness judge).
