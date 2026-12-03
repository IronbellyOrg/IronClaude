# Base Selection

Scoring done by the orchestrator (one model), after reading all three variants, both debate rounds and the invariant probe. Limits: the quantitative layer is estimated by reading, not by a script; the two bias passes below were done by the same evaluator, so they reduce order bias but are not independent.

## Quantitative Scoring (50% weight)

Source requirements used (9): 4 success criteria of `seed-brief.md` (SC1 recommended option, cost, risk, unlock and a one-line owner question per decision; SC2 one data source that lets items 2 to 4 proceed, or an explicit blocked list; SC3 every Orca claim marked VERIFIED or UNVERIFIED; SC4 usable by `/sc:design`) and 5 constraints (read-only, no synthetic field shown as Orca, question text screen-only, three widths with NO_COLOR and ASCII, owner decides items 1, 5, 7).

| Metric | Weight | V1 (opus architect) | V2 (sonnet analyzer) | V3 (haiku backend) |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 9/9 = 1.00 | 9/9 = 1.00 | 9/9 = 1.00 |
| Internal consistency (IC) | 0.25 | 0.93 (namespace promised, flat keys written; session_id join vs own UNVERIFIED E12) | 0.97 (FR-4 `summary` vs section 2.3 "no new sentence") | 0.97 (recommends advice text while saying advice may look like permission) |
| Specificity (SR) | 0.15 | 0.92 | 0.88 ("limit set at design time" twice) | 0.87 (numbers marked proposed, "reliable source" undefined) |
| Dependency completeness (DC) | 0.15 | 0.95 | 0.97 | 0.95 |
| Section coverage (SC) | 0.15 | 9/11 = 0.82 | 7/11 = 0.64 | 11/11 = 1.00 |
| **quant_score** | | **0.936** | **0.916** | **0.966** |

## Qualitative Scoring (50% weight): additive binary rubric

Every criterion is MET (1) or NOT MET (0); a MET needs a citation. The table lists each NOT MET with its evidence; every criterion not listed is MET, citing the variant section that satisfies it (V1 sections 0 to 8, V2 sections 1 to 6, V3 sections "Evidence", "Decision 1/5/7", "Proposed machine contract", "Integrity", "Verification").

### Completeness (5)
V1 5/5, V2 5/5, V3 5/5. No NOT MET. V2 section 5 and V1 section 7 list what stays blocked; V3 has deferred scope C-6 to C-8 and V-14.

### Correctness (5)
| Variant | NOT MET criteria and evidence | Score |
|---|---|---|
| V1 | 1: labels `safety_net` "last sweep scan" (FR-11) and borrows `limit_seconds` for staleness; both belong to the ask relay (`sweep/report.py:18-21,919-925`). 2: names steps from `phase`, which no code sets (grep of `sweep/` for `phase=` has no hit; `classify.py:935-937` sets only lifecycle, health, result). 4: promises one namespace (section 1) but adds flat keys (FR-1 to FR-3) | 2/5 |
| V2 | 1: "a file the sweep already wrote" (section 2.1); the sweep writes only `<stem>.md`, and JSON goes to stdout (`sweep/commands.py:155-209,317-320`). 4: FR-4 adds a `summary` string while section 2.3 says no new sentence | 3/5 |
| V3 | 5: the 8 MiB, 45 s and 5 s limits have no evidence (V3 concedes this in round 2) | 4/5 |

### Structure (5)
V1 5/5, V2 5/5. V3 4/5: criterion 5 (follows the convention of an owner decision page) is NOT MET; 40 requirements sit in one list next to the decision text.

### Clarity (5)
V1 4/5 (criterion 4: "OQ-11", "AD-" style ids used without a gloss). V2 4/5 (criterion 1: "declared at design time" is vague). V3 4/5 (criterion 4: many undefined terms such as "publication conflict", "quarantine").

### Risk Coverage (5)
V1 4/5 (criterion 3: no failed-read or recovery rule). V2 5/5. V3 5/5.

### Invariant and Edge Case Coverage (5)
V1 3/5 (3 guard gaps: no rule for bad content in the file; 4 count divergence: none). V2 4/5 (4 count divergence: none). V3 4/5 (4 count divergence: none).

### Qualitative summary
| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 5 | 5 | 5 |
| Correctness | 2 | 3 | 4 |
| Structure | 5 | 5 | 4 |
| Clarity | 4 | 4 | 4 |
| Risk coverage | 4 | 5 | 5 |
| Invariant and edge cases | 3 | 4 | 4 |
| **Total / 30** | 23 | 26 | 26 |
| **qual_score** | **0.767** | **0.867** | **0.867** |

### Edge case floor check
All three score at least 1/5 on invariant and edge case coverage: all eligible as base.

## Position-Bias Mitigation
Pass 1 evaluated V1, V2, V3; pass 2 re-evaluated V3, V2, V1 against the same rubric. Disagreements found: 2 (V3 Structure criterion 5 and V2 Clarity criterion 1 flipped between passes); both were re-evaluated with the comparison prompt and settled as NOT MET (as listed above). Verdicts changed by re-evaluation: 2. Both passes were made by one evaluator, so this is a consistency check, not an independent one.

## Combined Scoring
| Variant | 0.5 x quant | 0.5 x qual | Final |
|---|---|---|---|
| V1 | 0.468 | 0.384 | 0.852 |
| V2 | 0.458 | 0.434 | 0.892 |
| V3 | 0.483 | 0.434 | 0.917 |

Margin between the top two (V3, V2): 2.5% (under 5%), so the tiebreaker applies.

Tiebreaker level 1, debate performance (points won in the scoring matrix of `debate-transcript.md`; a point counts for a variant when its final position carries the point): V2 wins X-001, X-003, C-005 (3); V3 wins C-003 (1). V2 leads. Tiebreaker applied: yes (level 1). V3's higher score comes from section count and from numbers that V3 itself withdrew in round 2.

## Selected Base: Variant 2 (sonnet:analyzer)

**Selection rationale.** V2 is the clearest owner decision page (root-cause framing, a blocked-items table with a fallback per item, a one-line package answer) and it won the contested points on advice text and read-only; all three advocates ended nearer to V2's shape than to V1's or V3's. Its two defects (FR-4 against section 2.3, "a file the sweep already wrote") are fixable edits.

**Strengths to preserve (V2).** Section 1 root cause; section 5 blocked table with fallbacks; FR-9 failed read leaves Orca facts untouched; item 7 facts only with watcher state listed unavailable.

**Strengths to incorporate from non-base variants.**
- V1: the E-table with VERIFIED or UNVERIFIED and file:line (S-002); the separate owner question "may the observer read one local file besides Orca" (U-001); a key-and-type survival test for v1 and a grep test that `adapter.py` gains no template (U-002); the join on `row_id` `orca:<dispatch>` (corrected); the rule that a URL takes its repo from the `origin` remote, never Orca's project id.
- V3: integrity subset (atomic publish, regular file validated on the opened handle, bounded read, last-good shown stale); per-field source tag; question text never in exports, snapshots or logs (U-009); the later step contract (id, order, six states) as a target only; the HTTPS and repository check for any URL.
- Debate-corrected facts: `safety_net` is the ask relay's scan; only four of nine dimensions have a producer; `phase` is never set; a duplicate dispatch id is already one merged row with a note.
- Invariant probe HIGH findings, carried as blocking prerequisites: INV-001 (no JSON file exists), INV-006 (strings from the file need the observer sanitizer), INV-016 (the observer has no source for the `origin` repo).
