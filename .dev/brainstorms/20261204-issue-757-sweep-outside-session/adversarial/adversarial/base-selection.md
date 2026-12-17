# Base Selection (Step 3): hybrid scoring

Blind labels: Variant A = `variant-1-*`, B = `variant-2-*`, C = `variant-3-*`. Evidence files: `scoring-quant.md`, `scoring-qual-pass1.md` (order A, B, C), `scoring-qual-pass2.md` (order C, B, A), `debate-transcript.md`. The judges did not read the debate rounds.

## Quantitative Scoring (50% weight)

Source: `scoring-quant.md` (counting method, patterns and quoted evidence are recorded there).

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC requirement coverage (27 source requirements) | 0.30 | 1.000 (27/27) | 0.963 (26/27; misses the WC-10 rule) | 1.000 (27/27; two matched indirectly) |
| IC internal consistency (one contradiction each) | 0.25 | 0.982 | 0.974 | 0.978 |
| SR specificity ratio | 0.15 | 1.000 | 1.000 | 1.000 |
| DC dependency completeness | 0.15 | 1.000 | 0.962 (two refs to undefined "U1") | 1.000 (only one internal reference) |
| SC section coverage (10, 10, 11 H2 sections) | 0.15 | 0.909 | 0.909 | 1.000 |
| **quant_score** | | **0.982** | **0.963** | **0.994** |

Notes on weak signals: SR is not informative (the fixed vague-word list has no hits, so all three are 1.000). DC for C rests on a single internal reference. The quantitative layer separates the variants by 0.03 at most.

## Qualitative Scoring (50% weight): additive binary rubric, 30 criteria

Pass 1 (A, B, C): A 27, B 28, C 26. Pass 2 (C, B, A): C 28, B 27, A 26. The two passes disagreed on six criterion-variant pairs. Each was re-evaluated by the orchestrator against both pieces of evidence (the verdict is final):

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| C1 covers all explicit requirements | A | MET | NOT MET | NOT MET | D4 moves coordinator-side terminal-read timeouts to a separate issue and the "no new report file" goal holds for the watcher only: a unilateral narrowing of the owner's request (A conceded this in Round 3) |
| C1 | B | MET | NOT MET | NOT MET | Reads "no new report file" as "no new coordinator-facing output" and leaves "new worker result" open (its open item 7) |
| K4 no internal contradictions | B | NOT MET | MET | MET | The "one sweep per tick" headline is overstated, but D6 and section 1 disclose that `relay --send` keeps its own sweep; disclosed, so not a contradiction (the quantitative IC layer still counts it) |
| E1 collection boundaries incl. maximum size | B | MET | NOT MET | NOT MET | No cap on changes per wake, body length or state size anywhere in B |
| S1 logical section order | C | NOT MET | MET | MET | The wake schema (section 5) names fingerprint fields that section 6 defines; fingerprint is explained inline and section 6 elaborates: a forward reference, not a missing prerequisite |
| R1 at least 3 risks with probability or impact | C | NOT MET | MET | MET | Same standard as A and B (failure behavior and gates stated per risk, section 7 and 11) |

Agreed by both passes: L4 (terms defined on first use) NOT MET for all three ("S9" and others undefined); K1 NOT MET for A (stale premise about the sized read budget); R2 NOT MET for A; L1 NOT MET for C ("material change" undefined).

| Variant | Completeness | Correctness | Structure | Clarity | Risk | Invariant & edge | Total/30 | qual_score |
|---|---|---|---|---|---|---|---|---|
| A | 4 | 4 | 5 | 4 | 4 | 5 | 26 | 0.867 |
| B | 4 | 5 | 5 | 4 | 5 | 4 | 27 | 0.900 |
| C | 5 | 5 | 5 | 3 | 5 | 5 | 28 | 0.933 |

### Edge Case Floor Check

Floor: at least 1 of 5 on Invariant and edge-case coverage. A 5/5, B 4/5, C 5/5. All three are eligible as base.

## Position-Bias Mitigation

Dual pass in opposite orders by two independent judges. Disagreements found: 6 criterion-variant pairs of 90. Verdicts changed from pass 1: 3 (A C1, B C1, B E1 moved to NOT MET); from pass 2: 3 (B K4, C S1, C R1 moved to MET). Net effect: the ordering flips from "B first" (pass 1) and "C first" (pass 2) to a stable C > B > A.

## Combined Scoring

variant_score = 0.50 x quant + 0.50 x qual.

| Variant | quant | qual | Combined |
|---|---|---|---|
| C | 0.994 | 0.933 | **0.964** |
| B | 0.963 | 0.900 | 0.932 |
| A | 0.982 | 0.867 | 0.924 |

Margin between the top two (C and B): 0.032, within the 0.05 tiebreaker band.

### Tiebreaker (level 1: debate performance)

Points won in Step 2 from the scoring matrix of `debate-transcript.md` (27 scored diff points, hybrid wins split equally among the named sources; the 4 shared-assumption points are not variant wins): **B 16.0, A 6.5, C 4.5.** B leads C by 11.5 points, a clear margin, so level 1 decides: the base is B. Levels 2 and 3 are not needed (for the record, level 2 would have been a tie: correctness criteria met are 5 for C and 5 for B).

## Selected Base: Variant B (analyzer lens)

**Selection rationale.** B and C are separated by 0.032 on the combined score, inside the protocol's 5% tiebreaker band, and B won 16.0 of the 27 variant-attributable points in the debate against 4.5 for C. The points B won are the ones that decide the shape of the spec: the corrected facts (sized read budget), the honest cost accounting, the gate-based scheduler choice, no watcher-owned sweep, the timeout rule, the phased scope and the cadence values.

**Strengths to preserve from B.** Evidence table with a status per claim (E1 to E21); the "What this design does NOT save" paragraph with numbers; gate-based scheduler choice (LC1 plus timing run); the coordinator re-reads state on a wake (level-triggered); the contradictions list in the open items; exact failure table with measured basis; the verification plan with owner-gated live checks LC1 to LC6.

**Strengths to incorporate from non-base variants (feeds `refactor-plan.md`).**
- From C: the delivery-state rules (pending record persisted before the first send, atomic with the baseline, explicit `bind`/`recover`, epoch, quarantine copy, fsync of file and directory, size bounds); the command interface with exit-code outcomes; the independent stale-alarm requirement and the honest limit "no local process can prove itself alive while stopped"; urgent ask priority; the ask-store versus checker-state non-transaction; received versus handled in the receiver; the scoped event id inputs.
- From A: exact replacement text for the contract, the `[SWEEP-CHANGE]` clause and the "Change watcher" block; the freshness and scope test for `latest.json`; the owner-gated rollout list (8 steps); body cap of 20 lines; hysteresis table; sentence-level parity test; extension seam as a note (no framework).
- From the debate: the 8 HIGH invariant resolutions, the N1 gate, the throttle rules, the terminal-ask frozen-identity rule, the 4-minute observation floor, the owner decision on X-004.
