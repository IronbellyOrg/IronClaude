# Base Selection

## Quantitative Scoring (50% weight)

Computed by the orchestrator from the variant text (heuristic counts; the source requirements are the ten items of issue-summary.md: R1 issue refuses, R2 audit, R3 evidence, R4 entry, R5 task, R6 closed reason and fixed sentence documented, R7 merged behavior and `--match differs` precedence kept, R8 tests for refusal and unchanged merged behavior, R9 branch-landed.sh unchanged, R10 callers, contracts and plugin copy updated).

| Metric | Weight | Variant 1 | Variant 2 | Variant 3 |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 0.90 (R9 not stated) | 0.90 (R9 not stated) | 0.90 (R9 not stated) |
| Internal consistency (IC) | 0.25 | 0.79 (3 of 14 claims contradict its own risk list: evidence order, task gate, entry parse) | 0.79 (same three) | 0.95 (none; one unverified count) |
| Specificity ratio (SR) | 0.15 | 0.90 | 0.92 | 0.93 |
| Dependency completeness (DC) | 0.15 | 0.95 | 0.90 ("Same matrix as the other proposals") | 0.90 ("same files as the other proposals") |
| Section coverage (SC) | 0.15 | 1.00 | 1.00 | 1.00 |
| **quant_score** | | **0.895** | **0.891** | **0.932** |

## Qualitative Scoring (50% weight): Additive Binary Rubric

Two independent passes (forward V1,V2,V3 and reverse V3,V2,V1) by separate read-only evaluators; each MET needs evidence, otherwise NOT MET. Final verdicts below after reconciliation. Evidence words are the evaluators' (shortened).

| Criterion | V1 | V2 | V3 | Evidence (short) |
|---|---|---|---|---|
| C1 all requirements | NM | M | M | V1 never states the fixed sentence |
| C2 edge cases/failures | M | M | M | failed read keeps lookup token |
| C3 prerequisites | M | M | M | placements after `resolve_repo`, `ISSUE_N` first (pass 1 vs 2 disagreed for V1 and V3) |
| C4 completion criteria | M | NM | M | V2 test plan is "same matrix as the other proposals" |
| C5 out of scope | NM | NM | NM | none states scope limits |
| K1 no factual errors | M | M | M | line refs match source |
| K2 feasible | NM | M | M | V1 helper cannot print through four printers and stay visible to the :4097 scan |
| K3 consistent terms | M | M | M | |
| K4 no internal contradiction | NM | NM | M | V1, V2 own risk lists break :2607, :3013-3019, :2905, :3134 |
| K5 claims supported | M | M | M | |
| T1-T5 structure | M | M | M | all five met for all variants (15 verdicts) |
| L1 unambiguous | M | M | NM | V3 "same files as the other proposals" |
| L2 concrete | M | M | M | |
| L3 clear purpose | M | M | M | |
| L4 terms defined | NM | NM | NM | `PRJ`, `tpr`, `ev_fail`, `not_reached` undefined |
| L5 actionable | M | M | M | |
| R1 at least 3 risks | M | M | NM | V3 lists two |
| R2 mitigations | NM | NM | NM | none gives one |
| R3 failure modes | M | M | M | |
| R4 external dependencies | M | M | M | failed gh read handled |
| R5 validation mechanism | M | NM | M | V2 defers to other proposals |
| E1 collection boundaries | NM | NM | NM | none |
| E2 state across components | M | M | M | `ISSUE_N`; `--dispatch` reaches the gate |
| E3 guard gaps | M | M | M | |
| E4 count divergence | M | M | M | pinned gh call count and order (pass 1 vs 2 disagreed; same standard applied to all three) |
| E5 interaction effects | M | M | M | gate vs `--match differs` and `--issue-open` |

| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 3 | 3 | 4 |
| Correctness | 3 | 4 | 5 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 4 | 3 |
| Risk coverage | 4 | 3 | 3 |
| Invariant and edge case | 4 | 4 | 4 |
| **Total (of 30)** | **23** | **23** | **24** |
| **qual_score** | **0.767** | **0.767** | **0.800** |

Edge-case floor check (needs at least 1/5): V1 4/5, V2 4/5, V3 4/5. All eligible.

## Position-Bias Mitigation

Pass totals: forward V1 21, V2 20, V3 23; reverse V1 23, V2 23, V3 23. Disagreements found: 7 criterion pairs (V1: C3, E4; V2: C1, L1, E4; V3: C3, E4). All re-evaluated with the same explicit standard and one final verdict each (no further appeal). Verdicts changed from the forward pass: V1 2, V2 3, V3 1; from the reverse pass: V3 1 (C3). Net effect: the reverse pass's lenient reading of E4 and the forward pass's strict reading of C1 and L1 for V2 cancel; the ranking V3 first is the same under both passes.

## Combined Scoring

| | V1 | V2 | V3 |
|---|---|---|---|
| 0.5 x quant | 0.4475 | 0.4455 | 0.466 |
| 0.5 x qual | 0.3835 | 0.3835 | 0.400 |
| **Combined** | **0.831** | **0.829** | **0.866** |

Margin V3 over V1: 3.5 points (3.5%), which is within 5%, so the tiebreaker applies.

Tiebreaker level 1 (debate performance, points won in the Round 1 scoring matrix): V3 wins 8 (S-002, C-001, C-002, C-003, C-004, X-001, X-002, X-003), V2 wins 1 (C-006), V1 wins 0. V3 decides at level 1.

## Selected Base: Variant 3 (gates placed to keep pinned test order)

- Selection rationale: it is the only variant with no internal contradiction (K4): every placement keeps an existing pinned test (`calls[:5] == EXPECTED_EVIDENCE_CALLS` at `tests/skills/test_closeout_protocol.py:2607`, the task `not_reached` test at `:3013-3019`, the entry `--match differs` tests at `:2905` and `:3134`, the audit scan at `:4097-4136`). All three advocates verified this and Variants 1 and 2 conceded it.
- Strengths to preserve: gate on the already-read `tpr` in evidence; task gate after `not_reached` and before `make_work`; `entry --pr` required only after the `--match differs` check; gate inside `load_pr` with the literal `issue_out escalated why=not_merged`; the `--dispatch` and `--issue-open` cases in the matrix.
- Strengths to incorporate: V1 `ISSUE_N=$OPT_ISSUE` before refusing and the explicit failed-read rule; V2 named failure tokens for entry and task, the extra doc anchors (`docs/designs/sc-closeout.md:180`, `:359`, `SKILL.md:89`) and the whole-directory plugin copy; plus the fixes the advocates found for V3 itself (the unlisted `:2894` entry call, an out-of-scope statement, risk mitigations, self-contained text, terms defined).
