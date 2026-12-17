# Scoring pass 2 (reverse order: Variant 2, then Variant 1)

Spot checks against real files: HEAD equals origin/integration (5d639ea68); SKILL.md pinned lines 103/105 are Wave 1; WRITE_VERB_RE at test_worker_contract.py:2833; plan Task 14 and Task 18 acceptance lists have no check for the E20 text or the final `rg`; Task 5 lists 9 of the design's 10 tier-one patterns.

## Quantitative

| Metric | V2 (counts) | V1 (counts) |
|---|---|---|
| RC | 5/5 = 1.00 | 5/5 = 1.00 |
| IC | 1 - 0/17 = 1.00 | 1 - 0/15 = 1.00 |
| SR | 57/(57+3) = 0.95 | 72/(72+3) = 0.96 |
| DC | 0/0 internal refs, none dangling = 1.00 | 2/6 = 0.33 (T1-F1, T1-F2, T1-F4, T1-F5 point to the Tier 1 card, not in this card) |
| SC | 3/3 H2 = 1.00 | 3/3 H2 = 1.00 |
| **quant** | **0.9925** | **0.8935** |

## Qualitative, Variant 2 (reviewed first)

| dimension | # | verdict | evidence |
|---|---|---|---|
| Completeness | 1 | 1 | Summary, Checks, F13 matrix audit, findings-v2 |
| Completeness | 2 | 1 | F5 stray comma, F12 red-first method |
| Completeness | 3 | 1 | F8 missing Task 7 dependency |
| Completeness | 4 | 0 | Most findings give no fix condition |
| Completeness | 5 | 1 | "read-only, Read and Grep only, no commands run" |
| Correctness | 1 | 1 | F10, F11, F3 verified true |
| Correctness | 2 | 1 | merge-base form feasible |
| Correctness | 3 | 1 | Task, E-row terms used consistently |
| Correctness | 4 | 1 | Summary matches all 13 findings |
| Correctness | 5 | 1 | Every finding has line citations |
| Structure | 1 | 1 | Summary, Checks, Findings order |
| Structure | 2 | 1 | Uniform H2 sections |
| Structure | 3 | 1 | Narrative apart from JSON block |
| Structure | 4 | 1 | F1-F13 ids |
| Structure | 5 | 1 | All eight findings-v2 fields present |
| Clarity | 1 | 1 | Plain, single-meaning claims |
| Clarity | 2 | 1 | Quotes exact strings, line numbers |
| Clarity | 3 | 1 | One purpose per section |
| Clarity | 4 | 0 | INF-001, E-rows never defined |
| Clarity | 5 | 1 | F9 "Name the deleted line instead" |
| Risk | 1 | 1 | Severity on all 13 findings |
| Risk | 2 | 0 | Mitigation only for F1, F9, F10 |
| Risk | 3 | 1 | F3 skipped edit undetected |
| Risk | 4 | 1 | F10 origin/integration ref, branch |
| Risk | 5 | 0 | No detection route for most risks |
| Edge | 1 | 0 | No empty/single/maximum case |
| Edge | 2 | 1 | F8 Task 12/13 cross-task needs |
| Edge | 3 | 1 | F2, F3, F9 acceptance cannot fail |
| Edge | 4 | 1 | F11 nine of ten patterns |
| Edge | 5 | 1 | F1 constraint versus Task 18 |

Subtotals: Completeness 4, Correctness 5, Structure 5, Clarity 4, Risk 3, Edge 4. qual = 25/30 = 0.833. Edge-case floor: 4/5, eligible.
**combined V2 = 0.5(0.9925) + 0.5(0.833) = 0.913**

## Qualitative, Variant 1

| dimension | # | verdict | evidence |
|---|---|---|---|
| Completeness | 1 | 1 | Confirms Tier 1 F1-F5, Summary, Checks, block |
| Completeness | 2 | 1 | F6 bad escape never matches |
| Completeness | 3 | 1 | F1, F2 missing dependencies |
| Completeness | 4 | 0 | F1, F2, F4, F5 give no fix condition |
| Completeness | 5 | 0 | No stated unchecked or out-of-scope items |
| Correctness | 1 | 1 | HEAD ref, lines 103/105, 2833 verified |
| Correctness | 2 | 1 | Planted-hit test feasible |
| Correctness | 3 | 1 | Terms consistent |
| Correctness | 4 | 1 | Downgrades match findings |
| Correctness | 5 | 1 | 15 numbered checks with lines |
| Structure | 1 | 1 | Summary, Checks, Findings order |
| Structure | 2 | 1 | Uniform H2 sections |
| Structure | 3 | 1 | Checks separate from findings |
| Structure | 4 | 1 | Numbered checks, F ids |
| Structure | 5 | 1 | findings-v2 fields present |
| Clarity | 1 | 1 | Prose is plain (own F1 vs T1-F1 confusing) |
| Clarity | 2 | 1 | Exact lines and strings |
| Clarity | 3 | 1 | One purpose per section |
| Clarity | 4 | 0 | T1-F1, E-rows undefined |
| Clarity | 5 | 1 | F3 "name Task 18 as the one exception" |
| Risk | 1 | 1 | Seven findings with severity |
| Risk | 2 | 0 | F1, F2, F4 no mitigation |
| Risk | 3 | 1 | F3 verify-sync cannot pass |
| Risk | 4 | 1 | Check 14 origin/integration ref |
| Risk | 5 | 0 | Detection named only for F6 |
| Edge | 1 | 1 | F7 empty .claude mirror |
| Edge | 2 | 1 | Check 8 Task 14/15 interplay |
| Edge | 3 | 1 | F6 T3 check cannot fail |
| Edge | 4 | 1 | Check 13 sixteen files, two deleted |
| Edge | 5 | 1 | F1/F2 order hides dependencies |

Subtotals: Completeness 3, Correctness 5, Structure 5, Clarity 4, Risk 3, Edge 5. qual = 25/30 = 0.833. Edge-case floor: 5/5, eligible.
**combined V1 = 0.5(0.8935) + 0.5(0.833) = 0.864**

## Notes

- The gap is all in DC: V1 cites Tier 1 ids that resolve outside the card. Qualitative scores tie at 25/30.
- V2 found the unpassable Task 14 and Task 18 acceptance checks, which V1 missed. V1 verified the origin/integration ref and the empty mirror, which V2 did not.
- V1 says `.claude/` holds only settings.json; the folder also holds a `cache` entry. Not scored as an error.
