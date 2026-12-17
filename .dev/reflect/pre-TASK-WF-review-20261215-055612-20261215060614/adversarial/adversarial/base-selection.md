# Base Selection Report

## Quantitative Scoring (50% weight)

Computed from the decoded card text (`panel/cards/reviewer-1.md`, `panel/cards/reviewer-2.md`, identical in content to the variant copies) by fixed rules, so a re-run gives the same numbers.

Rules used (Mode A has no `--source`, so two metrics needed a stated requirement set):
- RC: the review's subject is the plan, so the requirement set is its 18 tasks. A task counts when the card names it ("Task N", "Tasks N and M", "Tasks N-M") or cites a plan line inside that task's line range.
- IC: scorable claims = findings-v2 records + numbered gap items + 1 verdict statement + 1 reviewer-identity statement. A contradiction is two statements of the same card that disagree about the same subject.
- SR: concrete = `file:line`, `plan:N`, `specification:N`, "line(s) N" citations (grep count); vague = the rubric's vague words (grep count).
- DC: internal references = calibration keys F1..Fn, which must resolve to a findings-v2 record of the same card.
- SC: `## ` headings per card; maximum is 3.

| Metric | Weight | Variant 1 (sonnet:analyzer) | Variant 2 (haiku:qa) |
|--------|--------|-------------------|-------------------|
| requirement_coverage | 0.30 | 0.611 (11 of 18 tasks: 4, 5, 9, 10, 11, 12, 13, 14, 15, 16, 18) | 0.500 (9 of 18 tasks: 4, 6, 7, 8, 9, 10, 11, 12, 13) |
| internal_consistency | 0.25 | 1.000 (0 contradictions in 14 claims) | 0.833 (2 in 12: gap 5 says "Medium, non-blocking" while its F5 record says `MAJOR`; the card's `model: claude-haiku-5-5` against its self-report "OpenAI ChatGPT") |
| specificity_ratio | 0.15 | 1.000 (44 concrete, 0 vague) | 1.000 (8 concrete, 0 vague) |
| dependency_completeness | 0.15 | 1.000 (6 of 6 calibration keys resolve) | 1.000 (5 of 5) |
| section_coverage | 0.15 | 0.333 (1 `## ` heading; its other five section heads are bold lines, which the rule does not count) | 1.000 (3 `## ` headings) |
| **quant_score** | | **0.783** | **0.808** |

Arithmetic: V1 = 0.30 x 0.6111 + 0.25 x 1.0 + 0.15 x 1.0 + 0.15 x 1.0 + 0.15 x 0.3333 = 0.7833. V2 = 0.30 x 0.5 + 0.25 x 0.8333 + 0.15 x 1.0 + 0.15 x 1.0 + 0.15 x 1.0 = 0.8083.

## Qualitative Scoring (50% weight): Additive Binary Rubric

Scored by the orchestrator (opus class), Claim-Evidence-Verdict for every criterion. The artifact type is a pre-execution reviewer card, so "requirements" means the plan and spec the card reviews. Evidence quotes are from the decoded cards; "verified" means the orchestrator re-read the cited file lines.

### Completeness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Covers all explicit requirements | MET | "The brief, the full plan (lines 1-320) and the full spec (sections 1-9, lines 1-274)"; "The plan covers all 17 findings" | MET | "Read the full specification, all eighteen tasks and the full coverage matrix"; "Traced every review finding, including the Notes and the owner-run staging work" |
| Addresses edge cases/failures | MET | F4 (per-head runs in the fake world), "No 2xx-with-empty-body endpoint is read" | MET | F2: cases that keep today's behaviour (healthy and ordinary error responses) |
| Includes dependencies/prerequisites | MET | "Task 13 depends on Tasks 10 and 12, so they run in order" | MET | F1: "The following command-text task ... depends on the skill-text task" |
| Defines success/completion criteria | MET | F2: "The fix is to drop the row from Task 9's edit list. Alternatively the plan must say to update the E12 fragment." | MET | F4: "A static check of those instructions would address this gap without requiring a live model run" |
| Specifies out-of-scope items | MET | "I did not re-open the spec's own findings"; a "Not checked" list | MET | "This is a review of the plan, not a claim that an implementation has failed"; "Live staging state, remote design branches and runtime results were not checked" |
| **Subtotal** | **5/5** | | **5/5** | |

### Correctness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| No factual errors or hallucinated claims | NOT MET | Two inaccurate statements: F1 cites `run_log.py:214-217` for "no other key" wording, which sits in the test docstring (`test_run_log.py:438-439`), not the method docstring (verified); F6 says the plan:226 criterion "has no test or check that could fail", which both advocates found overstated (a read of the outputs can fail it) | NOT MET | F3 says the plan "proceeds without the required owner decision", but brief:11 delegates that decision and the plan records it (plan:25); both advocates rejected F3 in Round 1. Its self-report names "OpenAI ChatGPT" against a haiku pin |
| Technical approaches feasible | MET | The repairs it names (drop the row, update E12, a `RunConfig` field) fit the code read (`fsm.py:976`, `test_conflict_sync_protocol.py:444-445`) | MET | Its one named repair (a static check of the instruction text) is the same kind of pin the plan already uses (plan:234) |
| Terminology consistent | MET | Gap labels match the block: "(MAJOR, non-blocking)" for F3, MINOR for F4-F6 | NOT MET | Gap 5 says "Medium, non-blocking"; its F5 record says `"severity":"MAJOR"` |
| No internal contradictions | MET | IC 1.000 (quantitative layer) | NOT MET | IC 0.833: severity label of F5; reviewer identity |
| Claims supported by evidence | MET | Every finding cites plan lines and the code or test lines that decide it (S-003) | MET | Every finding cites plan or spec lines; F2 cites the reader (`staging_parity.py:65-89`) |
| **Subtotal** | **4/5** | | **2/5** | |

### Structure (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Logical section ordering | MET | Verdict, what was checked, not checked, gaps, contradictions, findings block | MET | Verdict, what was checked, gaps, scope sentence, findings block |
| Consistent hierarchy depth | MET | No orphaned subsection; section heads are bold lines at one level, plus one `##` for the block (see Position-Bias log) | MET | Three `##` sections, no orphan |
| Clear separation of concerns | MET | Checked, not checked, gaps and contradictions are separate | MET | Checked, gaps and the findings block are separate |
| Navigation aids | MET | Gaps 1-6 map one to one to F1-F6; cross-references by task number | MET | Gaps 1-5 map to F1-F5; each gap ends with its plan and spec lines |
| Follows artifact conventions | MET | findings-v2 block, calibration block, self-report | MET | findings-v2 block, calibration block, self-report, verdict token |
| **Subtotal** | **5/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Unambiguous language | MET | 0 vague words (SR count) | MET | 0 vague words (SR count) |
| Concrete rather than abstract | MET | Quoted assertions, e.g. "assert set(state) == set(_LEGACY_EXPECTED) \| set(_NEW_KEY_DEFAULTS)" | MET | Plan line ranges for every gap; the findings block names Tasks 4, 8, 9 and 10 |
| Each section has a clear purpose | MET | Each gap is one titled defect | MET | Each gap is one titled defect |
| Terms defined on first use | NOT MET | Uses "E12", "NFR", `L2_RE_BR`, "CR-11" with no plain meaning | MET | Plain descriptions ("the skill-text task", "the saved-freeze decision (CR-02)") |
| Actionable next steps or decision points | MET | F2 and F3 name repairs; F4 names two ways out | MET | Names decision points (F2 "changes the evidence required to accept those tasks", F3) and one repair (F4); see Position-Bias log |
| **Subtotal** | **4/5** | | **5/5** | |

### Risk Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| At least 3 risks with probability and impact | MET | 6 findings with severity and calibrated confidence (0.70-0.88) | MET | 5 findings with severity and calibrated confidence (0.45-0.90) |
| Mitigation for each risk | MET | F1 (add the key to the pin), F2 (drop the row or update E12), F3 (two seams), F4 (sha-dependent ids or overrides), F5 (the branch is dead), F6 (the count) | NOT MET | No mitigation for F1, F2, F3 or F5; only F4 names one |
| Failure modes and recovery | MET | "Following the plan literally leaves a named acceptance check failing, or forces an unlisted edit to a pinned test" | MET | "The executor cannot finish the earlier task while following that order"; "leaving the original resume failure intact" |
| External dependencies and their failure | MET | Task 14 files on `origin`, so it does not default to the upstream repository (`sc-issue-protocol/SKILL.md:90`); remote design texts and live state listed as not checked | NOT MET | Lists remote state as not checked; no failure scenario of any external dependency |
| Monitoring or validation mechanism | MET | Calibration block; F6 flags a criterion with no check | MET | Calibration block; F4 proposes a static check |
| **Subtotal** | **5/5** | | **3/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Collection boundaries | MET | "No 2xx-with-empty-body endpoint is read" (empty body) | NOT MET | No empty, single-element or maximum case named; searched the gaps and the findings block |
| State interactions across components | MET | F3: `fsm.py` reads no run log; `RunConfig.resume` unused | MET | F4: the recorded event and the read before the initial checks |
| Guard condition gaps | MET | F1, F2 (pins that guard behaviour), F5 (a guard that cannot fire) | MET | F4 (no check guards the recording instruction) |
| Count divergence | MET | F6: "five edited files" against six listed | NOT MET | No count mismatch found; searched the gaps and the findings block |
| Interaction effects | MET | "Task 9 and Task 13 both edit the Wave 0 frozen bullet, but Task 13 depends on Tasks 10 and 12" | MET | F1: Task 8's pins, Task 9's check and Task 10's order |
| **Subtotal** | **5/5** | | **3/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness | 5/5 | 5/5 |
| Correctness | 4/5 | 2/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 4/5 | 5/5 |
| Risk Coverage | 5/5 | 3/5 |
| Invariant & Edge Case | 5/5 | 3/5 |
| **qual_score** | **28/30 = 0.933** | **23/30 = 0.767** |

### Edge Case Floor Check

| Variant | Invariant & Edge Case score | Eligible as base (needs at least 1/5) |
|---|---|---|
| Variant 1 | 5/5 | yes |
| Variant 2 | 3/5 | yes |

## Position-Bias Mitigation

Pass 1 read the cards in input order (Variant 1, then Variant 2); pass 2 read them in reverse order (Variant 2, then Variant 1). Both passes were run by the orchestrator in one session, so this check is weaker than two independent evaluators. 60 criterion-variant pairs were scored; the passes disagreed on 3, each re-evaluated with both pieces of evidence side by side.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Correctness 1: no factual errors | V1 | MET (every citation verified) | NOT MET (two inaccurate statements) | DISAGREE | NOT MET: the `run_log.py:214-217` attribution and F6's "no check could fail" are inaccurate, and the second was withdrawn by V1's own advocate (Round 2, item 3) |
| Structure 2: consistent hierarchy | V1 | NOT MET (bold section heads beside one `##`) | MET (no orphaned subsection) | DISAGREE | MET: the criterion's test is orphaned subsections, and there are none |
| Clarity 5: next steps or decision points | V2 | NOT MET (repairs for F1-F3 absent) | MET (decision points named) | DISAGREE | MET: the criterion accepts decision points, which F2 and F3 name, and F4 names a repair |
| all other 57 pairs | both | same | same | AGREE | as in the tables above |

Disagreements re-evaluated: 3
Final verdicts that differ from pass 1: 3; from pass 2: 0

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (sonnet:analyzer) | 0.392 (0.783) | 0.467 (0.933) | **0.858** | not needed (points won 7) |
| V2 (haiku:qa) | 0.404 (0.808) | 0.383 (0.767) | **0.788** | not needed (points won 3) |

**Margin**: 0.071, that is 7.1% (above the 5% threshold)
**Tiebreaker applied**: No

## Selected Base: Variant 1 (sonnet:analyzer)

### Selection Rationale
Variant 1 wins on the qualitative layer (28/30 against 23/30) by more than Variant 2 wins on the quantitative layer (0.808 against 0.783, a lead that comes from section headings counted as `##` and not from substance). Its two Blocking findings held unchanged through the debate, its other four held at Medium or Note, and its citations reach the test and code lines that decide each finding. Variant 2's two rejected findings (F3, F5) and its severity label mismatch cost it on correctness. The debate also favours Variant 1 on points won (7 against 3). The base is the structure the merged verdict starts from; it does not mean Variant 2's findings count for less.

### Strengths to Preserve from Base
1. F1 and F2 with their test-line evidence (`tests/pr_submit/test_run_log.py:350-356`, `:442-443`; `tests/pr_submit/test_conflict_sync_protocol.py:444-445`, `:509-513`).
2. F3's evidence that the reference model reads no run log (`src/superclaude/pr_submit/fsm.py:28-30`, `:976`, `:983`) and that the cited helper drives `conflict_resume_plan` (`tests/pr_submit/test_crash_recovery.py:575-585`).
3. The concrete repairs F2 and F3 already name.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2, F1: Task 9's check needs Task 10's edit (plan:157, :183, :189, :193). Blocking.
2. From Variant 2, F2: the fail-first rule against preservation cases, widened in debate to Tasks 4, 11 and 12 and narrowed to exclude Tasks 6 and 7. Blocking.
3. From Variant 2, F4: Task 13's pins miss the recording instruction (plan:234, :237). Medium, not Blocking.
4. From Variant 2, the explicit verdict token (FAIL).
