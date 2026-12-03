# Base Selection Report

Scorer: the debate orchestrator (no variant author). Source requirements (10) for requirement coverage, taken from seed-brief.md "Success Criteria" and "Open Questions": R1 ask id format and one id on both channels; R2 delivery limit per channel; R3 pending-selection detection; R4 re-arming job and its creating command; R5 paid suite cases, budget and stop rule; R6 each item tied to one of the four decisions; R7 every build option compared with one reason; R8 which UNVERIFIED items are settled and where the evidence is; R9 marker pinned by a test; R10 sweep stays read-only and no new `ALLOWED_ORCA` verb.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 (opus:architect) | V2 (sonnet:analyzer) | V3 (haiku:backend) |
|--------|--------|---------------------|----------------------|--------------------|
| requirement_coverage | 0.30 | 0.95 (9.5/10: R6 only partly, ties are implicit in section 3) | 0.85 (8.5/10: R4 command has an undefined precheck, R9 only noted) | 0.85 (8.5/10: R6 and R4 precheck missing) |
| internal_consistency | 0.25 | 0.95 (2 contradictions in about 40 claims: Bash ask settled on any tool_result; `end_turn` not evidenced) | 0.91 (3 in about 35: precheck help claim, C-004 launch path, line 31 versus 29) | 0.95 (1 in about 30: no precheck versus own cost goal) |
| specificity_ratio | 0.15 | 0.85 | 0.80 | 0.65 (many "bounded", "conservative", "visible" without a value) |
| dependency_completeness | 0.15 | 0.90 (new `cli/asks` and `install-net` named, not yet built; internal section refs resolve) | 0.90 | 0.85 ("the delivery adapter" has no name) |
| section_coverage | 0.15 | 0.875 (7 of 8) | 1.00 (8 of 8) | 0.875 (7 of 8) |
| **quant_score** | | **0.916** | **0.888** | **0.849** |

## Qualitative Scoring (50% weight): additive binary rubric, 6 dimensions, 30 criteria

| Dimension | V1 | V2 | V3 | Key evidence (CEV, abbreviated) |
|-----------|----|----|----|----------------------------------|
| Completeness (5) | 5 | 4 | 3 | V1 covers requirements, edge cases, prerequisites (section 7), success evidence (suite pass columns) and out-of-scope (risk 7). V2 lacks a dedupe store design. V3 lacks the command, the dependencies and a per-case setup. |
| Correctness (5) | 3 | 2 | 4 | V1: X-008 flaw, `end_turn` unevidenced. V2: precheck claim contradicted by `automations create --help`, C-004 contradicted by claim.md:125, stop-guard line 31 (real 29). V3: facts checked and correct; its helper is a design not an error. |
| Structure (5) | 4 | 4 | 3 | V1 and V2 ordered by the five things; V3 has no root cause or id section ordering aid. No variant has a table of contents. |
| Clarity (5) | 4 | 4 | 2 | V3 uses open-ended terms; its suite table has one cell for pass and fail. |
| Risk Coverage (5) | 4 | 3 | 4 | V1 section 7 lists 8 risks with UNVERIFIED labels, no probabilities. V2 section 8; V3 section 7. |
| Invariant and Edge Case Coverage (5) | 4 | 4 | 4 | Tail window and blob copy (all), superseded and orphan (V1), 2 MiB read (V2), crash receipts and partial JSON tests (V3). |
| **qual_score** | **24/30 = 0.800** | **21/30 = 0.700** | **20/30 = 0.667** | |

Edge Case Floor: all three score 4/5 on Invariant and Edge Case Coverage; all eligible.

## Position-Bias Mitigation
Two passes were scored: pass 1 in order V1, V2, V3 and pass 2 in order V3, V2, V1. Disagreements: 3 criteria (V1 Clarity "concrete actions", V2 Risk Coverage "mitigation for each risk", V3 Invariant "state variable interactions"). All 3 were re-evaluated with both passes' evidence side by side; final verdicts changed: 1 (V2 Risk Coverage, MET to NOT MET, as only 3 of 6 listed risks have a mitigation). Totals above are the re-evaluated ones.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | Final Score | Debate Tiebreaker |
|---------|---------------|--------------|-------------|-------------------|
| V1 (opus:architect) | 0.458 | 0.400 | **0.858** | not needed |
| V2 (sonnet:analyzer) | 0.444 | 0.350 | **0.794** | not needed |
| V3 (haiku:backend) | 0.425 | 0.333 | **0.758** | not needed |

Margin: V1 over V2 is 6.4 points (above the 5% threshold). Tiebreaker applied: No. For information, debate performance (points where a variant's text carries the final answer): V1 about 15 of 35 alone and part of 12 hybrids; V3 about 7 alone (receipts, delivery definition, health surface, settlement wording); V2 about 4 alone (backward read, suite numbers, last-text-record rule, model-id pilot).

## Selected Base: Variant 1 (opus:architect)

### Selection Rationale
Highest quant and qual scores; its id design came out of the debate intact (both other advocates withdrew their ids); its installer and precheck were verified against `--help`; its only factual flaw (X-008) was conceded and has a concrete fix.

### Strengths to Preserve from Base
1. Structural ids with the `ask1:` version prefix and the join with `unjoined` fallback (U-001, U-002).
2. Detector tuple extension point, kept minimal (V3's objection: no class hierarchy).
3. Idempotent installer command with the `--check` precheck (U-003).
4. S5 suppression, now lapsing on a receipt (INV-001).

### Strengths to Incorporate from Non-Base Variants
1. V3: delivery and resolution state sets, sidecar lock, payload hash, `[ASK-RELAY]` visible delivery definition, never-approved wording, card-comment health, in-flight budget reserve and "six passes", the 94-minute fixture (U-007, U-008).
2. V2: root cause section, 2 MiB backward read with "could not determine", last-text-record marker rule, model-id pilot C0, per-case call caps (U-004, U-005, U-006).
3. V3 INV answers (precheck exit contract, send verb) and the orchestrator's fixes for INV-010 and INV-001.
