# Base Selection

Two independent scoring passes read the same three variants in opposite orders (`scoring-pass-1.md`: V1, V2, V3; `scoring-pass-2.md`: V3, V2, V1). Where the passes disagreed on a criterion, the lead re-read the cited text and gave the final verdict (below).

## Quantitative Scoring (50% weight)
Formula: 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC.

| Variant | Pass 1 | Pass 2 | Mean |
|---|---|---|---|
| V1 architect | 0.957 | 0.943 | 0.950 |
| V2 refactorer | 0.948 | 0.952 | 0.950 |
| V3 qa | 0.948 | 0.950 | 0.949 |

Per-metric detail is in each pass file (RC 11 to 12 of 12; IC 0.82 to 0.92; SR 0.925 to 0.95; DC 0.92 to 1.0; SC 1.0 for all).

## Qualitative Scoring (50% weight): 30 binary criteria, evidence required
Verdict differences between the passes (9 of 90 criterion-variant pairs) and the final ruling:

| Criterion | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|
| V1 Correctness-2 (feasible under the stated constraints) | MET | NOT MET | NOT MET | S8, schema bump and leading-v rule break "smallest set of edits"; V1 conceded them in Round 1 |
| V1 Clarity-1 (unambiguous) | NOT MET | MET | MET | One dangling "D5.2" cite; the baseline wording ("highest tag, not file time") is explicit |
| V2 Completeness-1 (covers all requirements) | NOT MET | MET | NOT MET | V2 D5 has no reversal line; the seed brief requires one per decision |
| V2 Correctness-1 (no factual errors) | MET | NOT MET | NOT MET | "Nobody asked for them in two of three runs" contradicts the record (guides were written in v5.0.0 and PR 1258); `guide_phrases` cited at L238, it is L237 |
| V2 Correctness-4 (no internal contradiction) | NOT MET | MET | NOT MET | "354 to about 344 (net -10)" is not supported by its own list |
| V2 Clarity-1 | MET | NOT MET | NOT MET | "newest prior manifest" has no stated rule for newest (V2 section 9 admits it) |
| V2 Edge-1 (collection boundaries) | NOT MET | MET | MET | "last post-released tag, or none" covers the empty case |
| V3 Correctness-2 | MET | NOT MET | NOT MET | Its T4 regex cannot pass after its own edits (hits "are") |
| V3 Clarity-1 | MET | NOT MET | NOT MET | Same "newest" gap as V2 |

Final subtotals (Completeness, Correctness, Structure, Clarity, Risk, Invariant and Edge Case):

| Variant | C | Cr | S | Cl | R | E | Total | qual |
|---|---|---|---|---|---|---|---|---|
| V1 | 5 | 3 | 5 | 5 | 5 | 5 | 28 | 0.933 |
| V2 | 4 | 3 | 5 | 4 | 5 | 5 | 26 | 0.867 |
| V3 | 5 | 2 | 5 | 4 | 5 | 5 | 26 | 0.867 |

## Position-Bias Mitigation
Disagreements found: 9 of 90. Verdicts changed by re-evaluation: 9 (each from exactly one of the two passes). Each pass also named citation errors the other had not: V1 cites P3 `design.md:201` for NOT_ANCESTOR (it is :145 and :202); V2 cites `guide_phrases` at L238 (L237); V3 cites SKILL:96 for "newest first" (:95) and REL 249 for cut 6 (:250); V3's T4 regex matches "are".

## Edge-case floor
V1 5/5, V2 5/5, V3 5/5 on Invariant and Edge Case Coverage. All eligible as base.

## Combined Scoring
| Variant | 0.5 x quant | 0.5 x qual | Combined |
|---|---|---|---|
| V1 | 0.475 | 0.467 | 0.942 |
| V2 | 0.475 | 0.433 | 0.908 |
| V3 | 0.475 | 0.433 | 0.908 |

Top two (V1 0.942, V2 0.908) are 0.033 apart, inside the 0.05 band, so the tiebreaker applies.

## Tiebreaker
- Level 1, debate performance (points won in the Round 2 final positions): V2 9, V3 9, V1 about 1.5 (V1 conceded S8, schema bump, retirement lines, the untagged route and the C-005 edit; it kept the `:95` and AD:14 fixes inside C-004). V2 beats V1.
- Level 2 (Correctness count) not reached.

## Selected Base: Variant 2 (sonnet:refactorer)
- Selection rationale: V2 is the smallest correct edit set and the debate converged on its shape (one behaviour fix set, one deletion, pinned lines untouched). The two higher-scoring-by-rubric points of V1 (structure of reversal and trigger columns) are folded in.
- Strengths to preserve: deletion of D and E outright; no edit to SKILL.md lines 74, 91 (the Anchor paragraph) or the "Never stage" guardrail; delete-the-untagged-route; field name `previous_tag` kept; the landing-order and `sync-dev` orphan notes; section 7 left-out list.
- Strengths to incorporate: from V3 the tag-visibility finding (as a read-only remote check), the six first-release acceptance checks (in the PR body, not tests), the verb-audit trap and the one-line-WARN-pin trap, the manifest parse test; from V1 the `:95` "newest first" fix, the AD:14 CHANGELOG range, the reversal-and-trigger style, the P2 file-list mismatch table; from the invariant probe the remaining MEDIUM fixes (see refactor-plan.md).
- Weaknesses to repair in the base: D5 has no reversal line; "nobody asked for them" sentence; net line count claim; "newest" undefined; wrong cite `guide_phrases` L238.
