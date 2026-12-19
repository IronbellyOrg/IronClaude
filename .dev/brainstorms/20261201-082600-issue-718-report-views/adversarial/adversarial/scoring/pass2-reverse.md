# Scoring pass 2 (reverse order C, B, A): issue 718 requirements variants

Scorer: independent, blind. Order read: C, B, A. Source: seed-brief.md (at report-views/seed-brief.md; the path ../seed-brief.md given does not exist).

## Quantitative

| Metric | A | B | C |
|---|---|---|---|
| RC (items met / 10) | 8.5/10 = 0.85 | 8.5/10 = 0.85 | 9/10 = 0.90 |
| IC (1 - contradictions/claims) | 1 - 1/27 = 0.963 | 1 - 1/22 = 0.955 | 1 - 0/18 = 1.000 |
| SR (concrete/(concrete+vague)) | 485/492 = 0.986 | 269/272 = 0.989 | 190/193 = 0.984 |
| DC (resolved/total internal refs) | 1.00 | 1.00 | 1.00 |
| SC (H2 / max H2) | 10/10 = 1.00 | 10/10 = 1.00 | 10/10 = 1.00 |
| **quant_score** | **0.944** | **0.942** | **0.968** |

Counts and items used.
- RC items (4 Success Criteria SC1 to SC4, 6 Constraints K1 to K6). SC1 per-item status, build, test, deps, restart trigger; SC2 separation of specifiable-now vs gated; SC3 every owner decision with recommendation and answer lines; SC4 no contradiction of the 2026-11-22 decision; K1 no code/commit/GitHub; K2 decisions in chat, never via a file; K3 stage order; K4 one writer; K5 security (no whole-folder serving, no person ids, no recommend/suggested); K6 no hardcoded src/superclaude paths.
  - A: SC1, SC2, SC3, SC4, K1, K3, K4, K5 met; K2 half (Owner Decisions says "asked one at a time" but never says chat or no file; only R-D3-4 says "in chat"); K6 not addressed. 8.5.
  - B: SC2, SC3, SC4, K1, K2 (explicit "in chat... do not ask the owner to write a file"), K3, K4, K5 met; SC1 half (no restart trigger and no acceptance test for D3 and D4: R-D3-1, R-D4-1 "No requirement is active"); K6 not addressed. 8.5.
  - C: SC1 to SC4, K1 to K5 met (restart paragraphs per item, AT-7 for D3/D4, "Chat-only handling is required by the seed brief"); K6 not addressed. 9.
- IC claims = numbered R-Dn-m bullets: A 27, B 22, C 18. Contradictions found:
  - A (1): AT-D2 rows say the contract layer needs "G3, G4, G5" while the gate mapping requires G7 as well (reconcilable only through the decision-2 relaxation note). Minor.
  - B (1): R-D2-9 says the observer rule and fixture "can be written earlier", while Decision 1 context says fixtures "would be guesses" and AT-D2a calls the fixture test "buildable without the skill". Mild tension counted once.
  - C (0): R-D2-1 "define the consumer contract now" vs Gate 3 "producer first" is specification vs implementation, not a conflict.
- SR (grep -o -E, concrete = digit runs + file:line cites; vague = as appropriate, properly, may, various, etc., some, appropriate, suitable): A 452 + 33 vs 7; B 251 + 18 vs 3; C 171 + 19 vs 3. All near 0.98 to 0.99; digit runs include path and date digits, so the metric barely separates the variants.
- DC: every R-D, G, AT, RK and Decision reference resolves inside its variant (A: 27 R-D, G1 to G8, AT-D1-1 to AT-D4-1, RK-1 to RK-8, Decisions 1 to 6; B: R-D1-1 to R-D4-4, AT-D1 to AT-D4, Owner Decisions 1 to 4; C: R-D*, AT-1 to AT-7). References to SPEC, techref, accuracy-check, OA-25a and issue numbers are external and not counted.
- SC: all three have 10 H2 headings.

## Qualitative

Spot checks done against the repo (all held): settle.sh:1037-1062, view.py:898-902, sanitize.py:1-6, 15-20, 27-48, render.py:1-10, 1449-1461, SPEC.md:255/257/259/263/393/499-500/786, techref:799/805/809/823, accuracy-check rows (lines 11-17, 27, 29), settle.md:95-99, seed-brief.md:26 and :32; no `orca://` string under `src/` (grep, empty).

### Completeness

| Criterion | A | B | C |
|---|---|---|---|
| C1 all explicit requirements | 1: per-item status, build, test, deps, restart (R-D1-7, R-D2-12, R-D3-4, R-D4-4) | 0: D3/D4 have no restart trigger or acceptance (R-D3-1, R-D4-1) | 1: restart paragraphs per item, AT-7 |
| C2 edge cases and failures | 1: R-D1-5 unreadable folder, AT-D1-2 | 1: R-D2-6 three read states | 1: R-D1-3, R-D2-4, AT-5 |
| C3 dependencies | 1: gate table G1-G8 | 1: gate table, build order | 1: Dependencies and Gates 1-5 |
| C4 success criteria | 1: AT table with "runnable today" | 1: AT-D1, AT-D2a-c | 1: AT-1 to AT-7 with "Covers" |
| C5 out of scope | 1: Out of Scope list | 1: Out of Scope list | 1: Out of Scope paragraph |

### Correctness

| Criterion | A | B | C |
|---|---|---|---|
| K1 no factual errors (3+ spot checks) | 1: settle.sh:1037, SPEC:500, sanitize:15-48 hold | 1: SPEC:393, techref:805/809, sanitize:1-6 hold | 1: view.py:898-902, SPEC:263/499-500, settle.sh:1037-1062 hold |
| K2 feasible | 1: observer view builder + render function | 1: observer fixture rule | 1: read-only consumer, no new API |
| K3 terminology consistent | 1: "entry file"/"record" used consistently | 1 | 1 |
| K4 no internal contradictions | 1: only the G7 omission in AT rows | 0: R-D2-9 vs Decision 1 / AT-D2a | 1 |
| K5 claims supported | 1: file:line per claim | 1 | 1: "Evidence:" line per section |

### Structure

| Criterion | A | B | C |
|---|---|---|---|
| T1 logical ordering | 1 | 1 | 1 |
| T2 consistent hierarchy | 1 | 1 | 1 |
| T3 separation of concerns | 1: contract layer vs wiring layer | 1: root cause vs reqs | 1: producer vs consumer |
| T4 navigation aids | 1: gate, AT, RK ids, tables | 1: status and gate tables | 1: "Covers R-..." cross-refs, numbered gates (no tables) |
| T5 spec conventions | 1 | 1: SHALL defined as "when un-parked" | 1 |

### Clarity

| Criterion | A | B | C |
|---|---|---|---|
| L1 unambiguous | 0: R-D2-6 "no live session: unknown" merges absent, stale and failed read | 0: "reason from a fixed list" never defined | 1: separates verified-missing from unknown (R-D2-4) |
| L2 concrete | 1: table ids, test inputs | 1: `[bold red]x[/]`, 5,000 chars | 1: 256/1,024 proposal, 5,000-char test |
| L3 section purpose | 1 | 1 | 1 |
| L4 terms defined | 1: status table glosses D1-D4; plan items glossed | 0: FR-80, C14, S16, OA-25a used bare | 1: acronyms glossed inline |
| L5 next steps/decisions | 1: Decisions 1-6 | 1: Decisions 1-4 | 1: four conditional decisions, "smallest supported next step" |

### Risk coverage

| Criterion | A | B | C |
|---|---|---|---|
| R1 3+ risks with likelihood and impact | 1: RK-1..RK-8 table | 0: bullets, no likelihood | 0: six bullets, no likelihood or impact rating |
| R2 mitigation each | 1 | 0: fixture drift, stale lines lack one | 1: each bullet has "Mitigation" |
| R3 failure modes and recovery | 1: R-D1-5, R-D2-6 | 0: states named, no recovery | 1: R-D1-2 retry, R-D1-3, R-D4-3 |
| R4 external dependencies and failure | 1: G table, RK-4, RK-5 | 1: gate table, page-server risk | 1: Gate 4, Gate 5 (closeout probe) |
| R5 monitoring/validation | 1: AT table, re-read cited lines at restart, AT-D3-1 static check | 0: no detection mechanism | 1: AT-1..AT-7, blocked acceptance states |

### Invariant and edge-case coverage

| Criterion | A | B | C |
|---|---|---|---|
| E1 collection boundaries | 1: R-D1-5 missing vs empty, AT-D1-1 | 1: AT-D1 empty `orchestrated/`, three read states | 1: R-D1-4 empty excludes nothing, AT-1 |
| E2 cross-component state | 1: single writer, shared fixture with writer tests | 1: R-D2-1, "Two writers" risk | 1: Gate 3, AT-5 refresh during publication |
| E3 guard gaps | 1: R-D2-8 detects writer absence by entry shape | 0: no method for "report-entry absent"; D1 unreadable not guarded | 1: R-D1-3, R-D2-7 link validation |
| E4 count divergence | 1: closed/ and info/ exclude nothing (AT-D1-1) | 0: cap value left open, no inclusive/exclusive case | 1: same number, two repos (R-D1-1); clip at limit |
| E5 combined features | 1: RK-2, RK-6 | 1: retirement hides decision; restore before #719 | 1: R-D1-5, AT-2 |

## Totals

| Measure | A | B | C |
|---|---|---|---|
| Completeness (of 5) | 5 | 4 | 5 |
| Correctness (of 5) | 5 | 4 | 5 |
| Structure (of 5) | 5 | 5 | 5 |
| Clarity (of 5) | 4 | 3 | 5 |
| Risk coverage (of 5) | 5 | 1 | 4 |
| Invariant and edge-case E1-E5 (of 5) | 5 | 3 | 5 |
| criteria_met / 30 | 29 | 20 | 29 |
| qual_score | 0.967 | 0.667 | 0.967 |
| quant_score | 0.944 | 0.942 | 0.968 |
| **Combined 0.5 quant + 0.5 qual** | **0.955** | **0.804** | **0.967** |

Eligibility as base: all three score 3 or more on E1-E5 (A 5, B 3, C 5), so none is excluded.

## Ranking

1. C (0.967): fewest ambiguities and the strongest edge-case set (repository-qualified identity, verified-missing vs unknown session, producer-publication refresh test, waiting-decision continuity). Weakness: risks carry no likelihood or impact rating; no tables.
2. A (0.955): best risk table, gate table and shared-fixture idea; weakness: "no live session: unknown" merges absent, stale and failed reads, and the chat-only decision rule is not stated.
3. B (0.804): good root-cause framing and a build order, but no risk likelihood, no D3/D4 restart triggers, undefined "fixed list" and bare acronyms, and no guard for the writer-absent state.

The gap between C and A is 0.012, within scorer noise; the gap to B is large. Merge note: C as base with A's risk table, gate table and shared fixture would cover each variant's weak spots.
