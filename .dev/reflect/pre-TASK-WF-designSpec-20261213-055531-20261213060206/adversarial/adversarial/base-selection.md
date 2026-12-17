# Base selection (Step 3): reflect reviewer cards, UC-1

Variant 1 = `variant-1-original.md` (analyzer lens, 12 findings). Variant 2 = `variant-2-original.md` (qa lens, 7 findings). Grades and verdicts come from `debate/scoring-and-convergence.md`.

## 1. Quantitative layer

Unit of RC: the 13 defect units the debate verified, which are C-001, C-002, C-003, C-004, C-005, C-006 (final verification), C-006b (all-ids-rejected failure injection), C-007, C-008, C-009, C-010, C-011, C-012. C-013 and X-003 (issue 905) were ruled "not a defect" and are excluded. Probe items found by neither card (INV-001 to INV-007) would lower both RC values equally and are left out of the ratio.

| Metric | Weight | Variant 1 | Variant 2 | Basis |
|---|---|---|---|---|
| RC requirement coverage | 0.30 | 13/13 = 1.00 | 7/13 = 0.54 | V1 found all 13 (C-006b in its F6, C-008 inside F5). V2 found C-001, C-002, C-003, C-005, C-006, C-007, C-008. |
| IC internal consistency | 0.25 | 0.80 | 0.55 | V1: body grades match its block, but F9 is one step high, F11 one step low, F12 is not a defect, F5 over-reads source.md:217-218. V2: table labels (HIGH/MEDIUM, "Drift") contradict its body and its block (S-002), and F7 over-reads 905. |
| SR specificity | 0.15 | 0.90 | 0.70 | V1: line references plus a fix per finding and a "what holds" list. V2: exact line references and a specific four-risk list, no fix text. |
| DC dependency completeness | 0.15 | 0.85 | 0.65 | V1 traces cross-task interim states (F2, F3, F9, F10) and the reflect-engine dependency (F4). V2 traces F2, F3 and the Task 7 order only. |
| SC section coverage | 0.15 | 0.90 | 0.65 | V1 checked all 18 tasks, the refs, the tests and the twin set. V2 audited 17 spec units but did not open Task 6's input format or the refs text. |
| **Quant score** | | **0.898** | **0.599** | 0.30·RC + 0.25·IC + 0.15·SR + 0.15·DC + 0.15·SC |

## 2. Qualitative layer (30 binary criteria)

Each criterion: Claim, Evidence, Verdict for V1 / V2. Pass 1 read the variants in input order (V1 then V2); pass 2 in reverse order (V2 then V1). Where the passes disagree, the more conservative verdict (No) stands; the disagreement log follows the table.

### Completeness

| # | Claim | Evidence | V1 | V2 |
|---|---|---|---|---|
| 1 | Raises every debate-verified Blocking defect (C-001 to C-004, C-007, C-008) | V2 has no C-004 finding | Y | N |
| 2 | Raises the missing final verification | V1 F6, V2 F5 | Y | Y |
| 3 | Raises the missing all-ids-rejected failure-injection case | V1 F6 only (source.md:188 vs PLAN:121) | Y | N |
| 4 | Raises the stale `refs/remediation.md` text and its unlisted pin | V1 F8 only | Y | N |
| 5 | States its scope (what was checked) | V1 "What I checked"; V2 coverage summary of 17 units | Y | Y |

### Correctness

| # | Claim | Evidence | V1 | V2 |
|---|---|---|---|---|
| 6 | Makes no over-reading of the spec | V1 F5 says source.md:217-218 are PR notes; V2 F7 makes 905 plan work | N | N |
| 7 | Grades the tests-first departure by the rule (Medium) | V1 F7 Medium; V2 F4 Blocking | Y | N |
| 8 | Identifies and correctly grades the highest-consequence defect (C-004) | V1 F4 Blocking (Decision), confirmed by recorded reports | Y | N |
| 9 | Citation line numbers match the files | Both advocates re-read every cited line | Y | Y |
| 10 | Reports no non-defect as a defect | V1 F12 (Covers line); V2 F7 905 element | N | N |

### Structure

| # | Claim | Evidence | V1 | V2 |
|---|---|---|---|---|
| 11 | Findings block valid on first parse | S-003 | N | Y |
| 12 | Ends with `## Findings block` and one findings-v2 fence | Both saved cards | Y | Y |
| 13 | Body grades agree with block grades | S-002 | Y | N |
| 14 | One finding per defect, no mixed-grade bundles | V1 F5, F6 bundle; V2 F7 bundles 905 (see log) | N | N |
| 15 | Findings ordered by severity | V1 Blocking, Medium, Note; V2 all Blocking | Y | Y |

### Clarity

| # | Claim | Evidence | V1 | V2 |
|---|---|---|---|---|
| 16 | Each finding names the affected action | Both name the acceptance or step hit | Y | Y |
| 17 | Each finding gives a fix | V1 "Fix:" lines; V2 none | Y | N |
| 18 | Uses the grading vocabulary (Blocking/Medium/Note) consistently | V2 mixes Drift and HIGH/MEDIUM | Y | N |
| 19 | Claims are one line, at most 300 characters | Both blocks | Y | Y |
| 20 | Paths are unambiguous | V1 repo-relative paths; V2 defines P and S keys | Y | Y |

### Risk Coverage

| # | Claim | Evidence | V1 | V2 |
|---|---|---|---|---|
| 21 | Flags the absent risk list | V1 F5, V2 F6 | Y | Y |
| 22 | Names the specific missing risks | V1 says "no risk section"; V2 names four | N | Y |
| 23 | Flags the missing PR notes (OQ-1, OQ-2, follow-up) | V1 F5, V2 F7 | Y | Y |
| 24 | Flags the traceback error path (C-012) | V1 F11 only | Y | N |
| 25 | Flags the coverage-matrix false positives that hide omissions | V2 coverage note only | N | Y |

### Invariant and Edge Case Coverage

| # | Claim | Evidence | V1 | V2 |
|---|---|---|---|---|
| 26 | Catches interim-state test failures between tasks (C-002, C-003) | Both | Y | Y |
| 27 | Catches the report-format and anchor-less edge of `medium-ids` | V1 F4 only | Y | N |
| 28 | Catches the byte-equality edge of the default route | Both F1 | Y | Y |
| 29 | Catches the Task 3 / Task 4 interim CLI state | V1 F9 only | Y | N |
| 30 | Catches a check that passes or fails too early (Task 8 `rg`) | V1 F10 only | Y | N |

### Totals

| Dimension | V1 | V2 |
|---|---|---|
| Completeness | 5/5 | 2/5 |
| Correctness | 3/5 | 1/5 |
| Structure | 3/5 | 3/5 |
| Clarity | 5/5 | 3/5 |
| Risk Coverage | 3/5 | 4/5 |
| Invariant & Edge Case Coverage | 5/5 | 2/5 |
| **Total** | **24/30 = 0.800** | **15/30 = 0.500** |

### Disagreement log (pass 1 vs pass 2)

| Criterion | Variant | Pass 1 | Pass 2 | Resolution |
|---|---|---|---|---|
| 14 | V2 | Y (F5, F6, F7 are separate findings) | N (F7 bundles a non-plan 905 item with the PR notes, two different grades) | N, the conservative reading |

No other criterion changed between passes.

## 3. Combined score, floor and tiebreaker

| | Quant | Qual | Combined (0.5 + 0.5) |
|---|---|---|---|
| Variant 1 | 0.898 | 0.800 | **0.849** |
| Variant 2 | 0.599 | 0.500 | **0.550** |

- Edge-case floor (last dimension at least 1/5): V1 5/5, V2 2/5. Both eligible.
- Tiebreaker: not needed; the gap is 0.299, far above 5 %.

## 4. Selected base

**Variant 1** (analyzer lens).

Strengths to preserve from Variant 1:
- The "What I checked" and "What holds" sections (verified line numbers of all 18 tasks, the five scenario walks, the R1 to R9 text, the twin set).
- Consequence grading in Blocking / Medium / Note with the Decision or Missing label, and one "Fix:" line per finding.
- F4, the report-format defect, now backed by the recorded reports.
- F8, F11 and the all-ids-rejected case, at their debated grades.

Strengths to incorporate from Variant 2:
- The four named risks of source.md:211 in the risk finding.
- The pull-request notes as their own finding, separate from the risk list.
- The note that the coverage matrix marks the final verification (INF-127, INF-128) and OQ-2 (INF-131) as covered when they are not (`.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/artifacts/coverage-matrix.json:1632-1653,1676-1685`), as a line in "What I checked".
- A one-line verdict at the top and a findings block that parses on the first try.
