# Base Selection (blind: variants A, B, C)

Method: protocol of `sc-adversarial-protocol` Step 3. Two independent evaluators scored the three specs as generated (pass 1 in order A, B, C; pass 2 in order C, B, A). Their full Claim-Evidence-Verdict lines are in `debate/scoring-pass-1.md` and `debate/scoring-pass-2.md` (259 lines each). Facts the verdicts hang on were re-checked against the working tree by the evaluators (for example `tests/skills/test_worker_contract.py:4639`, `remediate.py:1067-1078`).

## Quantitative Scoring (50% weight)

| Metric (weight) | A pass 1 | A pass 2 | B pass 1 | B pass 2 | C pass 1 | C pass 2 |
|---|---|---|---|---|---|---|
| RC requirement coverage (0.30) | 0.933 | 0.867 | 0.867 | 0.800 | 0.933 | 0.867 |
| IC internal consistency (0.25) | 0.981 | 0.992 | 0.977 | 0.990 | 0.980 | 1.000 |
| SR specificity (0.15) | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.993 |
| DC dependency completeness (0.15) | 1.000 | 1.000 | 0.968 | 0.889 | 1.000 | 1.000 |
| SC section coverage (0.15) | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| quant_score | 0.9751 | 0.9580 | 0.9494 | 0.9180 | 0.9797 | 0.9590 |
| **mean of the two passes** | **0.9666** | | **0.9337** | | **0.9694** | |

Reproducibility note: the protocol asks for identical results on a re-run. The two evaluators counted the mechanical metrics (SR, IC, DC) with different grep patterns, so the quantitative numbers differ by up to 0.03 between passes. The ranking of B last and the near-tie of A and C hold in both passes; the mean is used. A fixed counting script is recommended for the next run of this protocol.

## Qualitative Scoring (50% weight): additive binary rubric, 30 criteria

Per-criterion CEV lines: `debate/scoring-pass-1.md` lines 74-231 and `debate/scoring-pass-2.md` lines 76-233.

| Dimension (5 criteria each) | A | B | C |
|---|---|---|---|
| Completeness | 4 | 4 | 4 |
| Correctness | 3 | 3 | 4 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 3 | 3 |
| Risk coverage | 4 | 4 | 5 |
| Invariant and edge-case coverage | 5 | 5 | 5 |
| **Total (of 30)** | **25** | **24** | **26** |
| **qual_score** | **0.8333** | **0.8000** | **0.8667** |

### Edge Case Floor Check

A 5/5, B 5/5, C 5/5. Every variant meets the floor (at least 1 of 5) and is eligible as base. Caveat recorded by both evaluators: the two HIGH findings of the invariant probe (INV-001 Medium ids lost after a blocker cycle; INV-002 a wrong `--package` reads as a first review) were unaddressed in all three specs as generated, so the 5/5 measures stated coverage, not closure; the debate closed both in Round 3.

## Position-Bias Mitigation

Two passes in opposite order; 90 criterion-variant cells compared; 8 disagreements (all other 82 cells agree). Each was re-evaluated with both passes' evidence side by side; the re-evaluation verdict is final.

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| 1.1 covers all seed requirements | A, B, C | NOT MET | MET | NOT MET (all three) | No variant covers all 15 seed topics: all miss OQ-A, A misses the REQ-to-test map (Success Criteria 1), B misses OQ-7 and that map, C misses OQ-7 (pass 2 RC table) |
| 2.1 no factual errors | A | NOT MET | MET | NOT MET | The debate verified a false claim in A: "the clamp sentence keeps its pinned wording" (inserting "on the first review" breaks `tests/skills/test_workflow_remediation.py:1102-1106`; A conceded in `round-2-A.md`) |
| 4.1 unambiguous language | B | NOT MET | MET | NOT MET | Dangling cross-reference "section 4 brief below" where B's section 4 is the reviser design (pass 1 evidence, confirmed by pass 2's unresolved DC reference) |
| 4.1 unambiguous language | C | NOT MET | MET | NOT MET | The automatic table puts "B>=4" in the H column; "all eleven copies" heads a 12-row table (both passes cite one of these) |
| 4.4 terms defined on first use | B, C | MET | NOT MET | NOT MET | S2, S3, O8 and `fixmap-v1` are used without definition (pass 2); the abbreviations B/H/M that pass 1 credited are defined, but the other terms are not |

Disagreements found: 8. Final verdicts that differ from pass 1: 2 (4.4 B, C). Final verdicts that differ from pass 2: 6.

## Combined Scoring

`variant_score = 0.50 * quant_score + 0.50 * qual_score`

| Variant | quant (mean) | qual (final) | variant_score | Rank before tiebreaker |
|---|---|---|---|---|
| C | 0.9694 | 0.8667 | **0.9181** | 1 |
| A | 0.9666 | 0.8333 | **0.8999** | 2 |
| B | 0.9337 | 0.8000 | **0.8669** | 3 |

Margin of C over A: 0.0182 (1.8 points). That is inside the 5 percent band, so the tiebreaker protocol applies. B is 3.3 points behind A and is not in the tie.

### Tiebreaker protocol

- Level 1, debate performance (diff points won in the final Step 2 scoring matrix, `debate-transcript.md`): A 14, C 5, B 4, none 3 (of 26 decided points; 6 further points are shared-assumption responses). **A wins by 9 points**, so levels 2 and 3 are not needed.
- Margin: 1.8 percent. Tiebreaker applied: yes (level 1). Evidence: points won in the scoring matrix.

## Selected Base: Variant A

Selection rationale: A ranks second by the hybrid score within the tie band and wins the first tiebreaker by a wide margin. The reasons that matter for the merge: its truth table and route rows already match the design the debate converged on; it reads lineage from the package, so a resumed run cannot reopen a regeneration; it keeps the pinned O8 prefix and the Medium-bullet tail; and it was the only variant with a mechanical agreement test between the script rows and the prose (`test_remediation_ref_rows_match_route`).

Note on the near-tie: C had the higher hybrid score, but its original mechanisms (three contract keys, four `mark` flags, a changed `gate`, a rewritten S3) were withdrawn by its own advocate in Round 2 and Round 3. Choosing it as base would mean deleting most of its text in the merge.

### Strengths to preserve from A

1. `first_review` read from the package contract (`remediation_route` absent), required keyword-only argument, loud failure for stale callers.
2. The cap as a `route` row ahead of every forced row; regeneration counts as one fix cycle.
3. One additive key `medium_pass: used`, `LINEAGE_KEYS` carry loop, `refs/return-contract.md` documentation.
4. S2 exception clause that keeps the three substrings pinned for `/sc:implement`; O8 with the pinned prefix; dated notes in the design record.
5. The 22-row truth table and the route/prose row-id agreement test.

### Strengths to incorporate from B and C (details in `refactor-plan.md`)

- B: `place --route surgical|medium`; no `mark` change; skip-and-record when Medium ids are unreadable; at-most-once scenario invariants; the helper-style-file correction.
- C: forced `surgical` with zero blockers maps to `medium` or `none` (forced printed false); a forced `regenerate` at a later review is dropped; `pass_kind` and exact fix-map id checks; failure-injection and incomplete-final-review tests; the explicit scope clearance request; `FORCED_ROUTES` separate from printed routes.
- Both: the Round 3 resolutions (accumulated Medium selection, `--package` validation, no `gate` change, reviser agent edit).
