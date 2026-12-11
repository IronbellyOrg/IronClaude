# Base Selection

## Quantitative Scoring (50% weight)

Source "requirements" (from the troubleshoot diagnosis and doc-context restrictions): R1 exclude relay-job sessions from coverage; R2 exclude stale sessions; R3 keep the precheck exit rule (WORKER-CONTRACT.md:157); R4 keep S14 scope for open worker terminals (:145); R5 do not record an answer that never happened (:150); R6 leave TRANSCRIPT_TAIL alone (1142 hold); R7 leave Run discovery to 1263; R8 tests for each change; R9 contract sentence with owner's go; R10 fix the "no assistant record" wording.

| Metric | Weight | Variant 1 | Variant 2 | Notes |
|---|---|---|---|---|
| RC | 0.30 | 0.90 (R5 not met) | 0.90 (R1/R2 met; gate can stay stuck — R3 met by letter, but its own risk defeats the fix goal; counted met) | each misses one: V1 R5, V2 R8 (no classify tests) |
| IC | 0.25 | 1.00 | 1.00 | no internal contradictions; each admits its gap as a risk |
| SR | 0.15 | 0.95 | 0.95 | file:line specific throughout |
| DC | 0.15 | 1.00 | 1.00 | all N-numbers and file references resolve |
| SC | 0.15 | 1.00 | 1.00 | 6 sections each |
| **quant_score** | | **0.963** | **0.963** | |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

| Dimension | Variant 1 | Variant 2 | Key CEV evidence |
|---|---|---|---|
| Completeness (5) | 4 | 4 | V1 misses "edge cases" for R5 (Risks admits loss); V2 misses classify tests (test plan) |
| Correctness (5) | 4 | 4 | V1: substring false positive (N12) NOT MET for feasibility-without-harm; V2: keep re-creates stuck gate on this host (relay.py:238-241) NOT MET |
| Structure (5) | 5 | 5 | same layout, constraints appended |
| Clarity (5) | 5 | 5 | concrete file:line actions |
| Risk Coverage (5) | 4 | 5 | V2 names schema/test-contract impact and id-join risk; V1 has no monitoring item |
| Invariant & Edge Case (5) | 2 | 3 | V2 covers guard condition (exact match) and state interaction (observe); V1 covers Orca-joined/stale boundary |
| **qual_score** | **24/30 = 0.80** | **26/30 = 0.867** | |

### Edge Case Floor Check
Variant 1: 2/5 eligible. Variant 2: 3/5 eligible.

## Position-Bias Mitigation
Pass 1 (V1, V2) and Pass 2 (V2, V1) evaluated by the orchestrator inline; no criterion verdict changed between passes (2 variants, same evidence set). Disagreements: 0.

## Combined Scoring

| Variant | Quant ×0.5 | Qual ×0.5 | Final |
|---|---|---|---|
| Variant 1 | 0.481 | 0.400 | 0.881 |
| Variant 2 | 0.481 | 0.433 | 0.915 |

Margin 3.4% (< 5%) → tiebreaker Level 1 (debate points won): Variant 2 won S-001 and C-001; Variant 1 won C-004; three unresolved → Variant 2.

## Selected Base: Variant 2 (Fix 2)

- **Selection rationale**: wins the highest-confidence point (C-001 exact match, 85%, conceded by V1) and the safety framing on X-001; higher invariant/edge-case coverage.
- **Strengths to preserve**: exact trimmed-command match; publishing `excluded_rows` in the sweep JSON; explicit statement that excluded rows must not record a reply that never happened.
- **Strengths to incorporate from Variant 1**: shared `RELAY_SEND` constant used by net.PROMPT and the matcher (U-001); classify-level tests (stale/fresh/Orca-joined); same-call close test; net.PROMPT test; keeping the precheck able to reach exit 1.
- **Base weakness to fix (debate C-002, X-001)**: the `keep` guard holds undeliverable no-Run asks pending forever and re-creates the stuck gate (V2's own concession). Replace with a distinct non-reply resolution (e.g. `coverage_excluded`) so the row stops counting as pending without claiming a reply (both advocates' concessions).
- **A-001 refinement**: apply the stale exclusion only to unjoined rows with no tab-map entry (classify.py:1071), so open idle terminals stay strict (assumption to verify: tab_map lists open tabs).
