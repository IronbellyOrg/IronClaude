# Scoring pass 1 (forward order A, B, C): issue 718 requirements specs

Scorer: independent, blind. Source: seed-brief.md (4 Success Criteria + 6 Constraints = 10 items).
Spot checks run against the repo (all held for all three variants): settle.sh:1037-1062, settle.md:99, sanitize.py:1-48, render.py:1-10 and 1449-1461, view.py:898-902, parse.py:282-309, SPEC.md 255/257/259/263/500/786, techref 799/805/809/823; no `orca://` under src/.

## Quantitative

| Metric | A | B | C |
|---|---|---|---|
| RC (items addressed / 10) | 8.5/10 = 0.850 | 8.5/10 = 0.850 | 9.0/10 = 0.900 |
| IC (1 - contradictions/claims) | 1 - 1/27 = 0.963 | 1 - 0/22 = 1.000 | 1 - 0/18 = 1.000 |
| SR (concrete/(concrete+vague)) | 165/(165+7) = 0.959 | 80/(80+3) = 0.964 | 53/(53+8) = 0.869 |
| DC (resolved/total internal refs) | 1.000 (all R-, G1-G8, RK-, AT-, Decision refs resolve) | 1.000 | 1.000 |
| SC (H2 count / max) | 10/10 = 1.000 | 10/10 = 1.000 | 10/10 = 1.000 |
| **quant_score** | **0.940** | **0.950** | **0.950** |

Counts and notes:
- RC items. Success criteria: SC1 (per item: status, what built, acceptance test, deps, restart trigger): A 1, B 0.5 (no explicit restart trigger for D3 or D4, AT-D3/D4 "none"), C 1. SC2 (now vs gated): all 1. SC3 (each owner decision once with recommendation and answer effects): all 1. SC4 (no contradiction of 2026-11-22 decision): all 1. Constraints: no code/commit/GitHub: all 1. Decisions asked in chat, never via file: A 0.5 (only "in chat" for D3 trigger, no ban on file requests), B 1 ("in chat... Do not ask the owner to write a file"), C 1. Stage order before start: all 1. One writer: all 1. Security (no whole-folder serve, no person ids, model fields hidden): all 1. `src/superclaude` paths not hardcoded in installed primitives / spec is a design doc: none addresses it, all 0.
- IC. Claims = R-Dn-m bullets: A 27, B 22, C 18. A contradiction (1): scope says only contract layers "may be specified as buildable today", the Gates section says the D2 contract layer needs G7 (owner un-park), yet R-D2-12 restart trigger omits the un-park. B, C: none found inside the variant.
- SR. Concrete = file:line citations + named issue/FR/G/stage tokens (grep): A 43+122, B 25+55, C 19+34. Vague = grep of "may, etc., appropriate, applicable, relevant, reasonable, various, properly, suitable": A 7, B 3, C 8.
- DC. Targets checked: R-D1-1..R-D4-4, AT ids, G1-G8, RK-1..8, Decision 1-6 (A); AT-D1..D4, Decision 1-4, R-ids (B); AT-1..7 and R-ids "Covers ..." ranges (C). No dangling reference found in any variant.
- SC. All three have 10 H2 headings.

## Qualitative

### Completeness

| Crit | A | B | C |
|---|---|---|---|
| C1 all explicit requirements | 1: all four D items plus constraints (Scope, G1-G8, Out of Scope) | 1: D1-D4, gates, out of scope | 1: D1-D4 conditional, gates, out of scope |
| C2 edge cases / failures | 1: R-D1-5 unreadable folder, R-D2-6 three session states | 1: R-D2-6 three read states, R-D2-8 link unverified | 1: R-D1-3 incomplete result, R-D2-4 unknown vs absent |
| C3 dependencies | 1: Dependencies and Gates table G1-G8 | 1: gate table plus build order | 1: five numbered gates (S15c, S16, restore, closeout) |
| C4 success criteria | 1: AT table with runnable-today column | 1: AT-D1, AT-D2a-c | 1: AT-1..AT-7 mapped to R-ids |
| C5 out of scope | 1: Out of Scope, 7 bullets | 1: Out of Scope, 7 bullets | 1: Out of Scope paragraph |

### Correctness

| Crit | A | B | C |
|---|---|---|---|
| K1 no factual errors | 1: settle.sh:1037-1039, sanitize.py:27-48, render.py:4, SPEC 263 all verified | 1: parse.py:282-309, settle.sh:1037, techref 805/809/823 verified | 1: view.py:898-902, render.py:1449-1461, settle.sh:1037-1062 verified |
| K2 feasible | 1: contract/wiring split, view.py + render.py seam | 1: reuses sanitize() and Text pattern | 1: consumer contract, 256/1024 caps marked proposals |
| K3 terminology | 1: "contract layer"/"wiring layer" used consistently | 1: "entry record", "allowlist" consistent | 1: "producer contract"/"consumer" consistent |
| K4 no contradictions | 0: Scope/Gates say G7 needed for the contract layer, R-D2-12 trigger omits owner un-park | 1: none found | 1: none found |
| K5 evidence/rationale | 1: Placement reasons in D2, each gate sourced | 1: root-cause framing with cited lines | 1: "Evidence:" line on most items |

### Structure

| Crit | A | B | C |
|---|---|---|---|
| T1 ordering | 1: scope, D1-D4, gates, tests, decisions, risks, out of scope | 1: same order | 1: same order |
| T2 hierarchy | 1: uniform H2 plus id bullets | 1 | 1 |
| T3 separation of concerns | 1: gates, tests, decisions, risks in own sections | 1 | 1 |
| T4 navigation aids | 1: status, gate, AT and risk tables, per-item gate mapping | 1: status and gate tables, ids (ATs not mapped to R-ids) | 1: no tables but each AT says "Covers R-D1-1 to R-D1-4" |
| T5 spec conventions | 1: ids, restart triggers, front matter | 1: SHALL wording defined in Scope | 1: "shall" wording, conditional |

### Clarity

| Crit | A | B | C |
|---|---|---|---|
| L1 unambiguous | 1: R-D2-6 enumerates each display state | 0: R-D2-6 "reason from a fixed list" (list never given); unknown-reason case not covered | 1: R-D2-4 separates absent, stale, unknown |
| L2 concrete | 1: 3-candidate fixture, 5,000-char test, file:line | 1: fixtures and line cites | 1: same-number-other-repo fixture, 256/1024 caps |
| L3 section purpose | 1 | 1 | 1 |
| L4 terms defined | 1: status table gives plain meaning, S16 glossed | 0: FR-48, OA-25a, S5/S12/S16 used with no gloss | 1: S15c, S5, S12 glossed in Gate 2 |
| L5 next steps / decisions | 1: Decisions 1-6 each with recommendation and answer lines | 1: Decisions 1-4 | 1: four conditional decisions, ask-next order |

### Risk coverage

| Crit | A | B | C |
|---|---|---|---|
| R1 >=3 risks with likelihood and impact | 1: RK-1..RK-8 table with Likelihood and Effect | 0: 7 bullets, no likelihood or impact | 0: 6 bullets, impact implied, no likelihood |
| R2 mitigation each | 1: Mitigation column | 0: Stale line numbers and Fixture drift have none | 1: each bullet has "Mitigation:" |
| R3 failure modes and recovery | 1: R-D1-5, R-D2-8 degraded mode | 0: states distinguished, no recovery path | 1: R-D1-2 repeatable retry, AT-5 incomplete publication |
| R4 external deps and failure | 1: G2/RK-4 page server, G6/RK-5 link scheme | 1: page-server exposure, Orca link UNVERIFIED | 1: closeout probe failure, unsafe restore |
| R5 monitoring / validation | 1: RK-7 re-read cited lines at restart, shared fixture with C14 writer | 0: no detection mechanism beyond a live link check | 1: AT-6 live opening, blocked-not-passed states |

### Invariant and edge-case coverage

| Crit | A | B | C |
|---|---|---|---|
| E1 empty/single/many | 1: AT-D1-1 three candidates, R-D1-5 unreadable | 1: AT-D1 empty vs one entry, AT-D2b empty/zero/unreadable | 1: AT-1 one entry, empty collection, same-number issue |
| E2 cross-component state | 1: RK-1 closeout/observer/report on one record, R-D2-8 | 1: R-D2-1 two-writer rule, settle.sh:1037 | 1: AT-5 refresh mid-publication, closeout compat |
| E3 guard gaps | 1: R-D2-8 names the writer-absent guard; C14 names flagged UNVERIFIED | 0: no guard for writer-absent vs no entries; D1 unreadable not guarded | 1: sanitising does not validate links (R-D2-7); stale vs verified |
| E4 count divergence | 0: no inclusive/exclusive boundary test (cap value not given) | 0: cap value left to owner | 0: caps proposed, no exactly-at-cap test |
| E5 feature interaction | 1: RK-6 D1 retirement vs OA-25a | 1: R-D1-4 retirement hides waiting decision | 1: AT-2 suppression vs waiting owner decision |

## Totals

| | A | B | C |
|---|---|---|---|
| Completeness (of 5) | 5 | 5 | 5 |
| Correctness (of 5) | 4 | 5 | 5 |
| Structure (of 5) | 5 | 5 | 5 |
| Clarity (of 5) | 5 | 3 | 5 |
| Risk coverage (of 5) | 5 | 1 | 4 |
| Invariant/edge (E1-E5, of 5) | 4 | 3 | 4 |
| criteria met (of 30) | 28 | 22 | 28 |
| qual_score | 0.933 | 0.733 | 0.933 |
| quant_score | 0.940 | 0.950 | 0.950 |
| combined 0.5*quant + 0.5*qual | 0.937 | 0.842 | 0.942 |


Eligibility as base: all three have E-subtotal of at least 1 (A 4, B 3, C 4); none is ineligible.

## Ranking

1. C: combined 0.942 (quant 0.950, qual 0.933). Strongest RC (decisions via chat, repo-qualified identity, stale vs absent evidence); weakest SR and no risk table.
2. A: combined 0.937 (quant 0.940, qual 0.933). Richest structure (gate and risk tables, contract/wiring split); one internal inconsistency (R-D2-12 vs G7).
3. B: combined 0.842 (quant 0.950, qual 0.733). Concise and well-evidenced, but risks have no likelihood or impact, terms go undefined, and the D2 reason list is unspecified.

A and C are within 0.005 of each other; the order between them is not a meaningful gap.
