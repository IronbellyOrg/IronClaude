# Base Selection Report

- Step 3: Hybrid Scoring and Base Selection, three variants (Variant A, Variant B, Variant C), 30 debate diff points.
- Inputs: `scoring/pass-1.md` (quantitative scores and qualitative pass 1, order A, B, C), `scoring/pass-2.md` (qualitative pass 2, order C, B, A), the Scoring Matrix and Convergence Assessment of `debate-transcript.md`, and the disposition tables of `debate/round-3-A.md`, `round-3-B.md` and `round-3-C.md`. The `blind/variant-*.md` files were read for quotes and for the one re-evaluation only.
- Result: **Variant A is the base.** Combined scores: A 0.939, B 0.938 (0.9375), C 0.821. A leads B by 0.0015, inside the 0.05 tie band, so the tiebreaker ran. Under the reading used here it ended at Level 3 (input order). The other reading ends at Level 1. Both choose Variant A.
- Position bias: 1 disagreement in 90 criterion-variant pairs; pass 1's verdict stands, so 0 verdicts changed against pass 1 (1 pass-2 verdict overruled).

## Quantitative Scoring (50% weight)

Taken from pass 1 unchanged. Pass 1's computation details are in `scoring/pass-1.md`.

| Metric | Weight | Variant A | Variant B | Variant C |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage | 0.30 | 1.000 (13 of 13 seed items matched) | 1.000 (13 of 13) | 1.000 (13 of 13) |
| internal_consistency | 0.25 | 0.912 (3 contradictions in 34 claims: X-001, X-002, X-006) | 0.900 (4 in 40: X-002, X-004, X-005, X-006) | 0.889 (2 in 18: X-003, X-007) |
| specificity_ratio | 0.15 | 1.000 (62 concrete lines, 0 vague) | 1.000 (81 concrete, 0 vague) | 1.000 (19 concrete, 0 vague) |
| dependency_completeness | 0.15 | 1.000 (38 of 38 internal references resolve) | 1.000 (46 of 46) | 1.000 (3 of 3) |
| section_coverage | 0.15 | 1.000 (10 H2 of max 10) | 1.000 (10 of 10) | 0.800 (8 of 10) |
| **quant_score** | | **0.978** | **0.975** | **0.942** |

RC, SR and DC tie at 1.000; the whole spread comes from IC and SC.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Final verdicts after position-bias reconciliation. The single disputed cell (Invariant criterion 1, Variant B) carries the re-evaluated verdict and evidence, marked "(re-evaluated)".

### Completeness (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| 1. Covers all explicit requirements | MET | RC 13/13: C-1 to C-9, FR-4, FR-5, FR-10 to FR-12, FR-14 trace every brief item. | MET | RC 13/13: C-1 to C-9, FR-2, FR-3, FR-5, FR-9, FR-11. | MET | RC 13/13: FR-2, FR-3, FR-6, FR-8, FR-10, FR-11, FR-14, FR-16 to FR-18. |
| 2. Addresses edge cases and failures | MET | FR-11 item 8: "unparseable output counts as a failed run, not zero findings". | MET | FR-9 item 9: default outcome "if the test fails or is not run by that date". | MET | FR-15: "Empty input shall be distinguished from a verified absence of findings". |
| 3. Includes dependencies and prerequisites | MET | FR-5 full stoprule file list; template field 3 "Dependencies and consumers". | MET | Section 7 starting-facts table: supporting files, script line counts, consumers. | MET | FR-5 "Inventory the complete dependency surface". |
| 4. Defines success or completion criteria | MET | Acceptance line on every FR, e.g. FR-13 "`git status` shows no change under `src/`, `tests/`, `docs/` or `plugins/`". | MET | Acceptance line on every FR, e.g. FR-15 "Reverting the change set leaves the baseline byte-identical". | MET | Acceptance criterion per FR; "Drafting is complete when every requirement maps to a document location". |
| 5. Specifies out-of-scope items | MET | Section 2 "Not in scope": copy before approval, #549 plan, `## Unattended mode`, running iterate tests. | MET | Section 2 non-goals: no ledger merge, no mirror-drift fix, no 346 re-runs. | MET | "Non-goals are implementing the decisions, rerunning the entire experiment archive, reconstructing missing measurements". |
| **Subtotal** | **5/5** | | **5/5** | | **5/5** | |

### Correctness (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| 1. No factual errors or hallucinated claims | MET | Checked at `44e877319`: 488 lines, headings 256/266/453, five sha256 prefixes, `FINAL-REPORT.md:42`, mirror 38,258 against 40,197 bytes. | MET | Checked: sizes, 7,589 script lines, report lines 2873/2934, `CAP_REVIEWS = 3`. | MET | Few concrete facts; the checked ones (armb naming-only, six absent control files, frozen rubric) match the seed. |
| 2. Approaches feasible within constraints | MET | FR-13: the manifest is "that plan's input, not work done now"; C-2 allows findings under `.dev/`. | MET | FR-15 promotes after approval, one variant per change set, with sync-dev, verify-sync and pytest. | MET | "Proposed tests are requirements for later authorized work"; FR-17 keeps promotion as future obligations. |
| 3. Terminology consistent | MET | Closed outcome set KEEP/ALIGN/RETIRE/ITERATE and contract keep/merge/drop used unchanged in FR-3, FR-9, FR-12. | MET | Outcome set (keep-and-commit, fold, retire, iterate) kept apart from disposition (keep, merge, drop). | NOT MET | FR-11 "every retained variant" is outside align/retire/iterate; FR-13 "retention, consolidation, or archival retirement". |
| 4. No internal contradictions | NOT MET | C-5 "must not become a second review loop" against the section 8 debt path (X-002); FR-12 "known to port" while OQ-2 is open (X-006). | NOT MET | FR-14 "changes no file" against OQ-3 "Fold c3 and c4" (X-005); FR-10 closed list against R-5 "regression" (X-004). | MET | No self-conflict; X-003 and X-007 conflict with the seed, not internally. |
| 5. Claims supported by evidence | MET | FR-10 cites `FINAL-REPORT.md:42` and Q-38; FR-5 gives the consumer reason. | MET | Cites "report line 2934", `FINAL-REPORT.md:42`, line 2873; principles P-1 to P-6 give rationale. | NOT MET | Baseline "identified in the supplied analysis"; "two supplied evidence documents" unnamed; no path, line or commit. |
| **Subtotal** | **4/5** | | **4/5** | | **3/5** | |

### Structure (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| 1. Logical section ordering | MET | Sections 1 to 10: purpose, scope, definitions, FRs, constraints, template, findings, maintainability, risks, questions. | MET | Sections 1 to 10, principles placed before the FRs that cite them. | MET | Purpose, definitions, requirements, template, findings, test surface, risks, open questions. |
| 2. Consistent hierarchy depth | MET | H1 plus ten numbered H2; FR, C, R and OQ items at one level. | MET | H1 plus ten numbered H2; FR, C and P items uniformly bold-labelled. | MET | Eight H2, no sub-headings; every FR a bold paragraph (no H1 title). |
| 3. Clear separation of concerns | MET | FRs (4), constraints (5), template (6), maintainability (8), risks (9) kept apart. | MET | Principles (4), FRs (5), constraints (6), template (7), risks (9) kept apart. | NOT MET | No constraints section; gate, frozen rubric and repository rules folded into FR-2, FR-10, FR-17. |
| 4. Navigation aids | MET | Numbered sections; 38 resolved internal references (section 6, C-5, OQ-5). | MET | Numbered sections; 46 resolved references (FR-7 cites P-1; template cites FR-6, FR-7). | NOT MET | Unnumbered sections; 3 internal references; risks and open questions have no IDs. |
| 5. Follows requirements-spec conventions | MET | Status, date and baseline header; definitions; FRs with acceptance; constraints; risks; owned questions. | MET | Status line, definitions table, FRs with acceptance, constraints, risks, owned questions. | MET | "Shall" register; FR-1 to FR-18 each with an acceptance criterion; definitions and non-goals. |
| **Subtotal** | **5/5** | | **5/5** | | **3/5** | |

### Clarity (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| 1. Unambiguous language | MET | FR-3 "exactly one outcome from the closed set"; FR-9 "no pair missing or doubled". | MET | FR-9 "never another iterate"; FR-10 "Only three kinds are allowed". | NOT MET | "relevant", "applicable command mirror obligations", "representative inputs" undefined; "copied into distributable source" leaves `tests/` unclear. |
| 2. Concrete, not abstract | MET | FR-1 paths, line counts and sha256 prefixes; baseline pinned to `44e877319`. | MET | Starting-facts table: paths, sha256 prefixes, sizes, script line counts, consumers. | NOT MET | No commit, path, line or hash; 19 of 100 lines concrete. |
| 3. Each section has one purpose | MET | Every numbered section single-topic; section 8 holds only maintainability rules. | MET | Every numbered section single-topic; section 7 starting facts serve its template. | NOT MET | Merged headings: "Definitions and evidence baseline", "Findings-document structure and acceptance review". |
| 4. Terms defined on first use | MET | Section 3 defines base text, archive, installed state, outcomes, shared finding model, #890-affected evidence, grades. | MET | Definitions table covers baseline, base text, outcomes, contract, #890-affected figure, shared model. | NOT MET | "shared finding model" (FR-11) and "#890" (FR-6) used but never defined. |
| 5. Actionable next steps | MET | OQ-1 to OQ-8 with owner and "Needed by"; findings section 2 "Decisions asked of the owner". | MET | OQ-1 to OQ-7 each with an owner and a proposed default. | MET | Open questions name role owners and resolve-by points ("Resolve before command promotion"). |
| **Subtotal** | **5/5** | | **5/5** | | **1/5** | |

### Risk Coverage (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| 1. At least 3 risks with probability and impact | NOT MET | Section 9 has an Effect (impact) column, no probability for R-1 to R-10. | NOT MET | Section 9 columns are ID, Risk, Mitigation only. | NOT MET | Risk and "Required control" columns only. |
| 2. Mitigation for each risk | MET | All ten filled, e.g. R-9 "sha256 pinning test (section 8)". | MET | All ten filled, e.g. R-7 "Check the FR-10 hash after copying". | MET | Each of eight risks has a "Required control". |
| 3. Failure modes and recovery | MET | Section 8: a failed or expired ITERATE "appends an entry moving the outcome to its stated default". | MET | FR-15 "Reverting the change set leaves the baseline byte-identical". | MET | FR-10: a mismatch "blocks claims of frozen-rubric compliance and is reported for owner resolution". |
| 4. External dependencies and their failure | MET | R-8 ponytail's outside skill: "Not runnable from the repository alone". | MET | FR-12 outside dependency `ponytail:ponytail-review`; R-6 wrong #877/#878 merge order. | MET | FR-5 "missing dependencies block a claim of runnable completeness". |
| 5. Monitoring or validation for detection | MET | Section 8 guards travel as tests: rubric sha256 pin, #878 check, installer name check. | MET | FR-10 post-copy sha256 equality; FR-15 `make verify-sync` and pytest. | MET | Test matrix "separating proposed, executed, failed, and unavailable checks"; acceptance reviewer. |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Invariant and Edge Case Coverage (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| 1. Boundary conditions for collections (empty, single, maximum) | MET | FR-11 item 8 "not zero findings"; a template field that does not apply says "n/a" and why. | MET (re-evaluated) | FR-12 acceptance: "each keep-and-commit or fold decision adds at least one row ... Retire decisions add no rows" (`variant-B.md:122`); template field 6 consumers or "none found". | MET | FR-15 empty input against verified absence; "Cases at the cap and beyond it". |
| 2. State interactions across component boundaries | MET | FR-6 field map from the variant ledger to `review-ledger/1`. | MET | C-9: #733's gate reads stoprule report fields (PASS, `review=N/3`, plan hash, check exit 0). | MET | FR-8 consumer checks for #733, #734, #731 with rejection cases. |
| 3. Guard condition gaps | MET | FR-2: installed-state claims are never VERIFIED. | MET | FR-13 lists four unverified assumptions; FR-10 post-copy hash equality. | MET | FR-18 "An unavailable checker is a reported verification gap, not a recorded pass". |
| 4. Count divergence (off-by-one, inclusive/exclusive) | NOT MET | Only uniqueness (FR-9 "no pair missing or doubled"); no cap or `review=N/3` boundary rule. | NOT MET | Only FR-11 "exactly one of the two lists"; no cap boundary. | MET | "Cases at the cap and beyond it shall have distinct expected outcomes"; FR-8 "inconsistent count" rejection. |
| 5. Interaction effects when pieces combine | MET | R-4: merging the hard gate and `## Unattended mode` "collides with #734"; R-5 #877/#878 order. | MET | C-9 "#877 merges before #734"; R-5 promoted stoprule without the hard gate "is a regression". | MET | FR-18 both merge-order scenarios; FR-9 neither section "silently lost". |
| **Subtotal** | **4/5** | | **4/5** | | **5/5** | |

### Qualitative Summary

| Dimension | Variant A | Variant B | Variant C |
|-----------|-----------|-----------|-----------|
| Completeness | 5/5 | 5/5 | 5/5 |
| Correctness | 4/5 | 4/5 | 3/5 |
| Structure | 5/5 | 5/5 | 3/5 |
| Clarity | 5/5 | 5/5 | 1/5 |
| Risk Coverage | 4/5 | 4/5 | 4/5 |
| Invariant and Edge Case Coverage | 4/5 | 4/5 | 5/5 |
| **Total** | **27/30** | **27/30** | **21/30** |
| **qual_score** | **27/30 = 0.900** | **27/30 = 0.900** | **21/30 = 0.700** |

### Edge-Case Floor Check

| Variant | Invariant and Edge Case Coverage | Floor (at least 1/5) | Eligible as base |
|---------|----------------------------------|----------------------|------------------|
| A | 4/5 | pass | yes |
| B | 4/5 | pass | yes |
| C | 5/5 | pass | yes |

All three pass, so no variant is ineligible and the all-fail suspension warning does not apply.

## Position-Bias Mitigation

Agreement across all 90 criterion-variant pairs (30 criteria times 3 variants):

| Dimension | Pairs | Agree | Disagree |
|-----------|-------|-------|----------|
| Completeness | 15 | 15 | 0 |
| Correctness | 15 | 15 | 0 |
| Structure | 15 | 15 | 0 |
| Clarity | 15 | 15 | 0 |
| Risk Coverage | 15 | 15 | 0 |
| Invariant and Edge Case Coverage | 15 | 14 | 1 |
| **Total** | **90** | **89** | **1** |

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Reason |
|-----------|---------|--------|--------|-----------|-------|--------|
| Invariant 1. Boundary conditions for collections (empty, single, maximum) | B | MET: FR-12 "Retire decisions add no rows"; keep or fold "adds at least one row"; consumers "none found". | NOT MET: "No empty, single or cap-boundary case; `review=N/3` cap appears in C-9 without boundary treatment." | DISAGREE | MET | The text supports pass 1. FR-12's acceptance (`variant-B.md:122`) states both the empty case (retire adds no rows) and the at-least-one case (keep-and-commit or fold adds at least one row), and template field 6 gives an explicit empty value ("none found"). Pass 2 is right that B has no cap-boundary rule, but that gap is what Invariant 4 (count divergence) scores, and B is already NOT MET there. Variant A got MET on this criterion for an empty-case rule of the same kind ("not zero findings", "n/a" and why) with no cap rule either, so a cap requirement here would count one gap twice and hold B to a stricter bar than A. |

- disagreements_found: **1**
- verdicts_changed: **0** against pass 1 (the final verdict equals pass 1's); 1 pass-2 verdict overruled. Effect: Variant B's qualitative total is 27/30, not pass 2's 26/30. Variants A and C are unaffected.

## Combined Scoring

variant_score = 0.50 × quant_score + 0.50 × qual_score.

| Rank | Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate Tiebreaker (diff points won of 30) |
|------|---------|---------------|--------------|-----------------|-------------------------------------------|
| 1 | A | 0.978 × 0.50 = 0.489 | 0.900 × 0.50 = 0.450 | **0.939** | 9 (30.0%): C-002, C-003, C-004, C-005, C-007, C-012, C-013, X-005, X-007 |
| 2 | B | 0.975 × 0.50 = 0.4875 | 0.900 × 0.50 = 0.450 | **0.938** (0.9375) | 8 (26.7%): S-002, C-001, C-006, C-008, X-001, X-003, A-001, A-002 |
| 3 | C | 0.942 × 0.50 = 0.471 | 0.700 × 0.50 = 0.350 | **0.821** | 8 (26.7%): C-010, C-011, X-002, X-004, X-006, A-005, A-006, A-007 |

Not won by any variant: 3 TIE (S-001, S-003, C-009) and 2 NONE (A-003, A-004).

**Margin**: 0.939 − 0.9375 = 0.0015, which is 0.15 percentage points (0.16% of B's score). That is below the 0.05 threshold.
**Tiebreaker applied**: Yes.

- **Level 1, debate performance**: A won 9 points and B won 8. As shares of the 30 points that is 0.300 against 0.267, a gap of 0.033. That is within 5%, measured on the same 0-to-1 scale as the score trigger (`|score_A - score_B| < 0.05`), so the protocol goes on to Level 2.
- **Level 2, correctness criteria MET**: A 4 of 5, B 4 of 5 (both NOT MET only on criterion 4, internal contradictions). Tied, so it goes to Level 3.
- **Level 3, input order**: Variant A is first in input order. **Variant A is selected.**
- **Decided at**: Level 3 under the reading above. Reading Level 1's 5% as a relative gap (9 is 12.5% more than 8) would end the tiebreaker at Level 1, also for Variant A. The selection does not depend on the reading.

## Selected Base: Variant A

### Selection Rationale

- Variant A has the highest combined score (0.939). It ties Variant B on qualitative score (27/30) and leads on quantitative score by 0.003. All of that lead comes from internal consistency: 3 contradictions in 34 claims against B's 4 in 40.
- The two are effectively tied (margin 0.0015). The tiebreaker picks A, and A also won the most debate points (9 against 8 and 8). Its wins are the points that carry the findings document's shape: the revision log and "n/a with a reason" (C-002), the per-contract line in today's command (C-003), the ledger record citing stoprule's (C-004), the approval record with a rejected state, the approved commit and record-scoped approval (C-005), the ten-field iterate test (C-007), a fixed location with an owner-decisions section and evidence index (C-012), owned questions with no defaults leaking into requirements (C-013), "retire ports nothing" (X-005), and "VERIFIED needs a path and line" (X-007).
- Variant A's Round 3 table is the starting text for all 12 invariant amendments. The other two advocates agreed to it or refined it, and the final wording is A's own for 8 of the 12 (7 unchanged, INV-006 minus one phrase). The amendments therefore fit A's numbering with the least rewriting.
- Variant C is eligible (highest invariant coverage, 5/5) but scores lowest on clarity (1/5), structure (3/5) and correctness (3/5). Its strengths enter through the eight points it won.
- Weaknesses to fix in the merge: A's four-value outcome set (X-001), the debt path that relaxes "must not" (X-002, fixed by INV-013), "known to port" while OQ-2 is open (X-006), and the missing cap-boundary cases (Invariant 4, taken from Variant C under A-005). No variant gives risk probabilities (Risk criterion 1 is NOT MET for all three), so the merge has nothing to borrow for that gap.

### Strengths to Preserve from Base

1. Header and section 3: baseline pinned to `44e877319`, today's 488-line command with `## Review Loop` (256), `## Review-loop prompts (hard gate)` (266) and `## Unattended mode` (453) (S-001, a TIE that A already meets).
2. FR-1 archive anchoring with five sha256 prefixes and line counts, and FR-2's installed-state line (no installed-state claim graded VERIFIED).
3. FR-4: the ledger record cites the stoprule record (C-004).
4. FR-5 stoprule record: full file list, the reason "#733 and #734 have no other computed verdict source", the five #733 gate fields, and the statement that keeping `stoprule.py` is a justified exception.
5. FR-6 ledger field map to `review-ledger/1`, the field the debate found unique (C-009, a TIE).
6. FR-8 per-contract yes, partial or no, with a line in today's command for every yes or partial (C-003).
7. FR-9's twelve named contracts (to be merged into Variant C's three lists, C-011).
8. FR-10 evidence grades: VERIFIED cites a path and line (X-007); superiority claims also cite `FINAL-REPORT.md:42` and Q-38.
9. FR-11 iterate test with its fields fixed before any run, including the fail-closed rule "unparseable output counts as a failed run, not zero findings" (C-007).
10. FR-12's rule that retire ports nothing unless a kept or aligned record carries the contract (X-005).
11. FR-13 manifest columns (mirror target, primitive lookups, installer skill-name check, #878 check) and "the manifest is that plan's input, not work done now".
12. FR-14 approval record with pending, approved, approved with amendments and rejected states, the approved commit, and promotion limited to covered records (C-005).
13. Section 6 template: twelve fields, "n/a" with a reason, and an append-only revision log (C-002).
14. Section 7 findings structure: one file under `.dev/issues/877/`, "Decisions asked of the owner", and an evidence index (C-012).
15. Section 8 maintainability rules: stable names, one place per fact, append-only after approval, the manifest as the hand-off, and guards that travel as tests. The "Debt is named" bullet is deleted by INV-013.
16. Section 10 questions with owners and "Needed by", and no defaults leaking into requirements (C-013).

### Strengths to Incorporate from Non-Base Variants

#### Debate points the base lost, and what to take

From Variant B (8 points):

1. **S-002** (Variant B, 90%). Take B section 4, principles P-1 to P-6, and B's rule that "Each decision names the principle it relied on"; A's FRs should cite them where they apply. P-4's last sentence ("Only the edits listed in FR-10 are allowed after the copy") must point to the INV-012 allowed-edit rule, not to B's closed list (X-004 went to Variant C).
2. **C-001** (Variant B, 70%). Take B's acceptance checks that can be run in the repository: FR-1's findings commit changes nothing under the package root, `tests/`, `docs/`, `plugins/`, the sync-dev output or the installed command folder; FR-15's `make verify-sync` passes, the variant's tests pass under `uv run pytest`, nothing in the sync-dev output is staged, and reverting the change set leaves the baseline byte-identical. Rewrite Variant C's behaviour cases (C FR-15 and its test-surface section) as checks of that same kind.
3. **C-006** (Variant B, 90%). Take B's "#890-affected figure" definition, which also catches figures derived from that data and can be checked by searching the text. Merge it with A's definition as INV-009 words it. In B's FR-5 search check, change the acceptance as INV-009 requires.
4. **C-008** (Variant B, 90%). Take B FR-10's file list built from the build's `product-paths.txt` "not written from memory", with source sha256 per row, a byte-identical flag and a post-copy check that "each byte-identical target's sha256 equals its source's". Keep A FR-13's mirror, lookup, installer and #878 columns. Replace B's closed allowed-edit list with INV-012, and add INV-002's NEW/EXISTING flag.
5. **X-001** (Variant B, 90%). Replace A's four-value set (KEEP, ALIGN, RETIRE, ITERATE) with the seed's three, using B's definition: "Keep-and-commit and fold are the two forms of the issue's 'align'" (B section 3). Rename the values in A's FR-3, FR-5, FR-7, FR-12, FR-13, FR-14, the template, section 8 and every amendment below (KEEP becomes keep-and-commit, ALIGN becomes fold, RETIRE becomes retire, ITERATE becomes iterate). This also settles S-003.
6. **X-003** (Variant B, 90%). Widen A's C-2 to B's C-2 coverage: "the baseline, its plugin mirror, the installed copies and any new `spec-panel-*` command", plus B FR-1's sync-dev output folder and installed command folder.
7. **A-001** (Variant B, 90%). Same source as C-008: `product-paths.txt` plus a hash per row, so that a missing archive file shows up as a row that cannot be filled in.
8. **A-002** (Variant B, 90%). Take B FR-13's four named unverified claims: the installed files and the issue's archive matching the repository archives byte for byte; the 17-of-17 install-hash match; any change to the installed files after 2026-11-08; the six missing control measurement files. Add them to A's FR-2 disclosure.

From Variant C (8 points):

9. **C-010** (Variant C, 90%). Take C FR-18's acceptance, "An unavailable checker is a reported verification gap, not a recorded pass", and C FR-15's "Unsupported output or failed validation shall never count as a clean pass". Apply both to A's C-6 #878 check and to the section 8 guards.
10. **C-011** (Variant C, 90%). Replace A FR-12's two-way port table with C FR-16's three lists: contracts proposed for porting, contracts excluded because their variants are retired, and undecided contracts. Merge A FR-9's twelve-contract list into them. Apply INV-014 to retire records.
11. **X-002** (Variant C, 90%). Take C FR-11's rule that the findings "shall not endorse a second independent review loop". The author cannot waive "must not"; the case goes to the owner. INV-013 implements this.
12. **X-004** (Variant C, 90%). Keep OQ-1 (merging the hard gate into a promoted command) open, with promotion gated on the owner's answer. Do not import B's closed three-kind edit list. INV-012 implements this.
13. **X-006** (Variant C, 90%). Delete A FR-12's sentence "The table names the contracts #549 is known to port: the stoprule cap and the sealed ledger." Place both contracts explicitly in one of C's three lists; the "undecided" list survives an iterate outcome.
14. **A-005** (Variant C, 90%). Take C FR-8's consumer matrix for #733, #734 and #731: a valid report, plus rejection cases for "a changed plan, inconsistent count, missing sentinel, failed check, and non-PASS verdict". Also take C's test-surface rule "Cases at the cap and beyond it shall have distinct expected outcomes under the existing contract", which closes A's count-divergence gap (Invariant 4). Apply INV-010.
15. **A-006** (Variant C, 90%). Add C's template rule to A FR-8's yes or partial column: "'Already in the baseline' requires an evidence reference and identification of whether the match is prose, executable enforcement, or both."
16. **A-007** (Variant C, 90%). Take C FR-16's acceptance: "Every contract in the handoff links to a decision record and approval status. Pending or retired items cannot appear as unconditional implementation instructions." (Same three lists as C-011.)

#### Points settled as TIE or NONE

- **S-001** (TIE): A already has metadata, a baseline commit and constraints; nothing to take.
- **S-003** (TIE): wording only; settled by X-001.
- **C-009** (TIE): keep A FR-6's field map; take C's non-endorsement rule and ledger cases through X-002 and INV-013.
- **A-003** (NONE): no variant required a full diff; closed by INV-015.
- **A-004** (NONE): no variant fixed the variant arm's base text; closed by INV-005.

#### Round 3 amendments for the 12 invariant findings

Apply after the X-001 rename. Where an amendment quotes KEEP, ALIGN, RETIRE or ITERATE, use the renamed values. Section and FR references are to Variant A unless stated.

1. **INV-001** (Variant B's wording; advocates B and C prefer it). Diff points C-005 (A) and C-008 (B). Add to FR-14:
   > "The findings document is committed before it is presented. The approval record names that commit. Any later change to a record's text (other than filling in its approval entry), to a manifest row, or to an archived source the record names returns that record to pending until the owner approves the new commit. A revision-log entry never carries approval forward. If today's `spec-panel.md` changes before promotion, the record's FR-8 diff is rebuilt, and the record returns to pending only if a hunk is new or changed."

   Add to the manifest copy check: "Before the copy, each source's sha256 is compared with the value in the approved commit's manifest." Dropped from A's draft: "the full sha256 of every manifest row as recorded there" (the approved commit already pins the manifest's sha256 column) and the reset on any edit to `spec-panel.md`. Variant C's two extra sentences on approval entries are not in the merge rule.
2. **INV-002** (text agreed in Round 2: A's row; B "AGREE with A as written"). Diff point C-008 (B). Add to the manifest inventory rule:
   > "Each manifest row is flagged NEW (no file at the target path at the baseline commit) or EXISTING. A NEW row is copied byte-identical and its hash checked. An EXISTING row is never copied: the archive's change to that file is applied again as a reviewed edit and recorded on the row. `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py` are EXISTING. Design-document rows go where the owner's OQ-8 answer puts them, and the promotion plan's edit scope names `docs/` for those rows only."

   Consequential edit from B's row: where B's FR-15 change-set list is imported (C-001), its bullet "edits only the package root and `tests/`" becomes "edits only the targets on the approved manifest". Variant C's current-target guard was new in Round 3 and is not part of the agreed text.
3. **INV-003** (Variant A's wording). Diff point C-005 (A). Add to FR-14:
   > "Status becomes approved, approved with amendments or rejected only with a link to Clay's own act, such as his comment, review or commit on `IronbellyOrg/IronClaude` or a quoted, dated message with its source, that names the findings commit. The findings author never sets that status alone. Publication, silence, a passed deadline or an earlier experiment is never approval."

   Disclose (B and C agree): a link proves which account acted, not who was typing; that limit is accepted because this workflow has no stronger proof.
4. **INV-005** (Variant B's wording; advocates B and C prefer it). Diff point C-007 (A); closes A-004. Add FR-11 field 11:
   > "Variant-arm base: the variant arm is today's `spec-panel.md` at the comparator commit plus only the variant's own contract hunks. A comparison whose arms differ in any other hunk is reported as confounded and cannot change the outcome."

   Owner note (B): armb is the base text plus `name:`, so armb rebased onto today's text equals today's command and has no contract left to test.
5. **INV-006** (keep the second-approval sentence; drop "temporary checkout"). Diff points C-007 (A) and C-005 (A). Change FR-11 field 9 to:
   > "Default outcome on failure, an inconclusive result or a missed deadline: RETIRE, never another ITERATE."

   Add to FR-14:
   > "Approving an ITERATE record authorizes only its stated test. The test runs from the `.dev/` archive and places nothing under `src/`, `tests/`, `docs/` or `plugins/` (C-2). A passing test changes the outcome through a revision-log entry, and the revised record needs a new approval before any promotion."

   Dropped: "or a temporary checkout", because it clashes with the four-case worktree exception. Owner note (B and C): whether a variant can run as a command without being installed in a C-2 location is UNVERIFIED, so field 8 must say how the test runs it. If that cannot be shown, the experiment is unavailable, not passed.
6. **INV-008** (Variant A's wording). Diff points C-008 (B) and C-005 (A). Add to the stoprule record (FR-5) and manifest:
   > "The record reconciles the seed's six decided items with the 16 rows of `product-paths.txt`, tagging each row as one of the six, a test or fixture of one, a design document, or an edit to an existing file. Approval covers manifest rows by path, and an unlisted row is not promoted. The manifest lists every module the copied tests import from outside the 16 rows, with its state at the baseline commit, and does not promote it. An installed-file hash match vouches for installed files only. A variant with no `product-paths.txt` (armb) lists its one command file as its whole inventory."

   Evidence (A and B both checked): the archived test's line 15 imports `AT_CAP_CLAUSES` and `CANONICAL_CAP_TEXT`, both defined at baseline at `tests/skills/test_review_severity_rule.py:237-238`, and line 167 asserts the command contains them. Whether the values still match is UNVERIFIED; no test was run. Not taken under the merge rule: B's proposal to drop the tag "an edit to an existing file" as a repeat of INV-002's flag.
7. **INV-009** (Variant A's wording). Diff points C-006 (B) and C-007 (A). Replace A's glossary entry (`variant-A.md:40`) with:
   > "#890-affected evidence: any figure in `.dev/eval-workspaces/tasklist-review-panel/`, or any figure derived from one. The same definition governs the evidence rule and FR-11 field 3. Because #890 has no record in the repository, a claim that a figure falls outside #890 is graded UNVERIFIED and supports no outcome."

   Owner note: the named yardstick contributes nothing until #890 is recorded. That is acceptable because C-4 rests decisions on structure, not on measured wins. Consequential edit from B's row: in B's FR-5 acceptance imported under C-006, replace "each citation of `.dev/eval-workspaces/tasklist-review-panel/` says which #890 claim it falls outside, or it is removed" with "each citation of that folder is labelled #890-affected and supports no outcome."
8. **INV-010** (text agreed in Round 2: A's row; B "AGREE with A as written"). Diff point A-005 (C). Add to the #733 consumer matrix taken from Variant C:
   > "Empty or missing input is rejected and never reported as PASS with confirmed 0 (C's FR-15: 'Empty input shall be distinguished from a verified absence of findings'). A 'PASS with known debt' report is tested against its archived expected outcome (`test_stoprule_script.py:1272-1308`). Whether #733's gate accepts such a report is a decision asked of the owner, and the frozen rubric is not changed."

   In the merged text, point "C's FR-15" at the merged location of that rule. The known-debt decision is owner item 1 below.
9. **INV-012** (text agreed in Round 2: A's row; B "AGREE with A as written"; C agrees). Diff points C-008 (B) and X-004 (C). Replace the closed edit list imported from B FR-10 with:
   > "Allowed edits after the copy are the three mechanical ones (#878 front matter, package-root path rewrites, `name:`) plus each base-text hunk that the owner's OQ-1 answer adopts, named by hunk, excluding any hunk that changes a rule the frozen rubric controls (C-7). Each allowed command edit ships in the same change set as the matching edit to the copied test expectations (`test_spec_panel_stoprule.py:193-201`, the no-unattended and no-drift assertions), named on the manifest. Tests that pin the rubric hash are never edited. #734 owns `## Unattended mode` and its test edits."

   Evidence (A's row): `drift()` (lines 105-122) rejects "any added, removed or changed line", line 201 requires `drift(...) == []`, and lines 193-197 forbid an unattended section. B's hard-gate overlap fact goes under INV-015 and owner item 2.
10. **INV-013** (text agreed in Round 2: A's row; agreed by A, B and C). Diff points X-002 (C) and C-009 (TIE). Delete "or records the gap as named debt with an owner" from C-5, and delete the "Debt is named" bullet in section 8. Add:
    > "A kept or aligned variant whose ledger or report does not map to `review-ledger/1` and `review-panel-resolution/1` is listed under 'Decisions asked of the owner' as a '#520 conflict, decision asked of the owner'. It is never called compliant and never endorsed, and its promotion is blocked until the owner gives an explicit instruction, proved as in INV-003. The findings are complete with the blocker recorded. If he accepts the conflict, the record names an owner and an end condition."

    Consequential edit from B's row: if B's FR-8 three-value shared-model field is imported, its value "declared exception, naming the tracking issue and the convergence path" becomes "#520 conflict, decision asked of the owner", and B's R-2 mitigation becomes "Record the #520 conflict under Decisions asked of the owner." Otherwise C-009's TIE could bring back B's exception. B and C both added a Round 3 refinement that fits this text but is not part of the agreed wording: an approval that is silent on the conflict does not unblock promotion.
11. **INV-014** (Variant B's wording; C "AGREE with B as written"). Diff points C-011 (C) and X-005 (A). Apply to retire records in the contract dispositions (A FR-9, FR-12) and to Variant C's disposition check imported under C-011, replacing its "without an explicit explanation":
    > "A RETIRE record marks no component keep or merge. A contract that must survive moves the variant to align (fold). A contract that also lives in a kept variant is marked drop here, because the kept record carries it. An explanation is evidence, not approval."

    Dropped from A's draft: "or the record cites a separately approved contract decision", which reopens the loophole.
12. **INV-015** (Variant B's wording; advocates B and C prefer it). Diff point C-003 (A); closes A-003. Add to FR-8:
    > "Each record carries a full diff of the variant's command against today's `spec-panel.md` at the baseline commit, built separately for each variant. Every hunk is classified rubric-bound (stays as is) or owner choice with the author's recommendation, with lines cited on both sides. The owner's answer is recorded for each hunk. For stoprule this includes line 320's 'minimum 6 input condition rows per guard' (an owner choice), its own GAP rule at line 335 (rubric-bound), and the hard-gate overlap: today's hard-gate hunk (base lines 256-262) overlaps lines that stoprule already replaced (archived test lines 54-61: `BULLETS_2_TO_6` over base lines 257-261 and `PRECEDENCE = 262`), so adopting it is a manual merge into rubric-bound bullets, not the application of a hunk. A record with an unclassified hunk cannot be approved."

    Reason (B): the author does not label hunks adopt or decline, because that would answer OQ-1 for the owner. G5, G6 and G7 close through INV-005, INV-013 and INV-003; INV-009 discloses G3's #890 weakness.

#### Owner-level unresolved items (carry into "Decisions asked of the owner")

1. **Known-debt authorization under the #520 conflict.** Whether #733's gate accepts a stoprule "PASS with known debt" report (INV-010), and whether the owner accepts any #520 conflict, with an owner and end condition (INV-013). Until he rules, no consumer compatibility is claimed for that report and incompatible promotion stays blocked.
2. **How the hard-gate text is merged into a promoted stoprule command (OQ-1).** Today's hard-gate hunk overlaps bullets stoprule already replaced, so this is a manual merge into rubric-bound text. Advocate B reports that changing the fixture instead fails: it is pinned by its sha256 and a 472-line count, and the allowed-edit line numbers are hard-coded. If the merge would change behaviour the rubric controls, it is recorded as a blocked owner choice (INV-012, INV-015).
3. **The #877 before #734 merge order.** The debate transcript files this under C-9 of Variant A. The explicit sentence "#877 merges before #734" is in Variant B's C-9. Variant A's C-9 names the same consumers but states no order. `.dev/issues/877/issue-summary.md:46` says "#877 comes first, then #734" (pass 1 spot check). The owner confirms the order; if confirmed, take B's sentence into A's C-9.
4. **Whether the copied stoprule tests pass today: UNVERIFIED.** Nobody ran them. The archived test imports `AT_CAP_CLAUSES` and `CANONICAL_CAP_TEXT` from today's `tests/skills/test_review_severity_rule.py:237-238` (INV-008). A change to either value at HEAD would fail the copied test.
