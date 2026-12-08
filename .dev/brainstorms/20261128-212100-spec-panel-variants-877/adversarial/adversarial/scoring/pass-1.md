# Step 3 Hybrid Scoring: pass 1 (input order A, B, C)

- Inputs read: `blind/variant-A.md` (186 lines), `blind/variant-B.md` (232 lines), `blind/variant-C.md` (162 lines), `diff-analysis.md`, `../../seed-brief.md`. No debate file was read.
- Spot checks against the repository at HEAD `44e877319` (read-only), used only for Correctness criterion 1: `src/superclaude/commands/spec-panel.md` has 488 lines with `## Review Loop` at 256, `## Review-loop prompts (hard gate)` at 266 and `## Unattended mode` at 453. `FINAL-REPORT.md:42` reads "Convergence not proven; no validated winner". The five archive command sha256 prefixes, line counts and byte sizes match A FR-1 and B section 7. The script line counts are 2,050, 2,668, 1,740 and 1,131 (total 7,589). The plugin mirror is 38,258 bytes against 40,197. `CAP_REVIEWS = 3` is at `review_ledger.py:35`. `product-paths.txt` exists for every build. The report line 2934 quote matches. `.dev/issues/877/issue-summary.md:46` says "#877 comes first, then #734".

## Quantitative

### RC: requirement coverage (weight 0.30)

The seed brief has 7 bullets under Constraints, not 8. To reach the 13 items the instruction names, the repository-rules bullet is split into its two separable requirements: K6a (repository rules) and K6b (frozen rubric). Success-criteria bullets are S1 to S5.

| # | Source requirement | Variant A | Variant B | Variant C |
|---|---|---|---|---|
| K1 | Owner gate: present findings; no copy or command change before approval | matched: C-1, C-2 | matched: C-1, C-2, FR-1 | matched: FR-2, FR-17 (narrower wording, see X-003) |
| K2 | Order stoprule, ledger, then three others without waiting for #549 | matched: FR-4, C-3 | matched: FR-3, C-3 | matched: FR-3, Purpose |
| K3 | #734 adds Unattended mode; retiring voids #734; #733 gate fields | matched: C-9, FR-5 | matched: C-9 | matched: FR-8, FR-9 |
| K4 | #520: no second review loop outside the shared model | matched: C-5 | matched: C-5, FR-8 | matched: FR-11 |
| K5 | #878 front-matter check, merge-second runs it | matched: C-6 | matched: C-6 | matched: FR-18 |
| K6a | Edit under src, sync-dev, verify-sync, no `.claude/` staging, no hardcoded paths | matched: C-8 | matched: C-8 | matched: FR-17 |
| K6b | Stoprule rubric frozen, byte-identical | matched: C-7 | matched: C-7, FR-10 | matched: FR-10 |
| K7 | Iterate needs a stated test that beats today's spec-panel, no #890 figures | matched: FR-11 | matched: FR-9 | matched: FR-14 |
| S1 | One decision per variant (align, retire, iterate) with what it does, comparison, keep/merge/drop | matched: FR-3, FR-8, FR-9 | matched: FR-4, FR-6, FR-7 | matched: FR-1, FR-4 |
| S2 | Stoprule first as "keep and commit" with file list and reason; ledger second | matched: FR-5, FR-4 | matched: FR-3 | matched: FR-3, FR-8, FR-12 |
| S3 | Evidence verifiable in the repo and untouched by #890 | matched: FR-10 | matched: FR-5 | matched: FR-6 |
| S4 | Port and do-not-port contracts for #549 | matched: FR-12 | matched: FR-11 | matched: FR-16 |
| S5 | Findings document ready for owner approval before promotion | matched: FR-14 | matched: FR-1, FR-2 | matched: FR-2 |
| | **Matched / 13** | **13** | **13** | **13** |
| | **RC** | **1.000** | **1.000** | **1.000** |

Coverage only: a matched item whose wording departs from the seed (A's KEEP for S1, C's gate for K1) is penalised under IC through its X entry, not here.

### IC: internal consistency (weight 0.25)

Total claims are the numbered FR, C, P and R (risk) statements. Open questions (OQ) are not claims. C's risks and constraints carry no IDs, so only its 18 FRs count. If its 8 unnumbered risk rows were counted, C's IC would be 1 - 2/26 = 0.923.

| Variant | FR | C | P | R | Total claims | X entries sourced | Added by scorer | Contradictions | IC |
|---|---|---|---|---|---|---|---|---|---|
| A | 15 | 9 | 0 | 10 | 34 | X-001, X-002, X-006 | 0 | 3 | 1 - 3/34 = **0.912** |
| B | 15 | 9 | 6 | 10 | 40 | X-002, X-004, X-005, X-006 | 0 | 4 | 1 - 4/40 = **0.900** |
| C | 18 | 0 | 0 | 0 | 18 | X-003, X-007 | 0 | 2 | 1 - 2/18 = **0.889** |

How each X entry was attributed:
- X-001: A's four-value outcome set puts KEEP outside the seed's align, retire and iterate. B maps keep-and-commit to align, and C uses the three values.
- X-002: A (C-5 and section 8 debt path) and B (C-5 and FR-8 declared exception) relax the seed's "must not". C's FR-11 does not.
- X-003: C's ban on copying "into distributable source" is looser than the seed's wording.
- X-004: B's FR-10 closes OQ-1 in advance, and its R-5 calls the result a regression.
- X-005: B's FR-14 says a retire changes nothing, but its OQ-3 default folds c3 and c4 from retired variants. A and C are each self-consistent.
- X-006: A states that #549 is "known to port" the sealed ledger while OQ-2 is still open. B's FR-11 cannot pass when a decision is iterate.
- X-007: C declares the seed brief "verified" against the seed's rule that evidence must be verifiable in the repo.
- Considered and not added: A's FR-5 needs a target path for the design documents while OQ-8 leaves it open. The author can propose a target, so this is a tension, not a contradiction.

### SR: specificity ratio (weight 0.15)

Counts are matching lines, from `grep -ciE` on each variant file. A line counts once even when it has several markers.
- Concrete pattern: `#[0-9]+|` + "`[^`]+`" + `|(^|[^-A-Za-z0-9])[0-9]{2,}`. It matches an issue number, a backtick span (path, file, named entity or command), or a number of two or more digits that does not follow a hyphen or letter. Bare IDs such as FR-1 are excluded.
- Vague pattern: `appropriate|as needed|properly|adequate|should consider|\bmight\b|various|etc\.|best practice`.

| Variant | Non-blank lines | Concrete lines | Vague lines | SR = concrete / (concrete + vague) |
|---|---|---|---|---|
| A | 144 | 62 | 0 | **1.000** |
| B | 182 | 81 | 0 | **1.000** |
| C | 100 | 19 | 0 | **1.000** |

An unscored note on discrimination: concrete density per non-blank line is A 43%, B 45% and C 19%. The softer terms `relevant|applicable|representative|meaningful` occur on 0 lines in A, 3 in B and 7 in C.

### DC: dependency completeness (weight 0.15)

Internal references are the ID tokens matched by `\b(FR|C|P|R|OQ)-[0-9]+\b`, minus each ID's own defining occurrence, plus "section N" and "field N" references. External references (#NNN issues, Q-38, c3/c4 research labels, report lines) are excluded. A reference resolves when its target ID or section exists in the same variant. Each was also checked by meaning, for example A's R-2 citing C-5 for debt and B's FR-15 citing OQ-6 for the mirror.

| Variant | ID tokens | Defining occurrences | ID references | Section/field references | Total references | Resolved | Unresolved | DC |
|---|---|---|---|---|---|---|---|---|
| A | 73 | 42 (FR 15, C 9, R 10, OQ 8) | 31 | 7 (sections 6, 4, 6, 9, 10, 8; field 7) | 38 | 38 | 0 | **1.000** |
| B | 91 | 47 (FR 15, C 9, P 6, R 10, OQ 7) | 44 | 2 (Section 7, Section 10) | 46 | 46 | 0 | **1.000** |
| C | 21 | 18 (FR 18) | 3 (FR-1, FR-18 in "FR-1 through FR-18"; FR-14 in template) | 0 | 3 | 3 | 0 | **1.000** |

### SC: section coverage (weight 0.15)

| Variant | H2 sections (`grep -c '^## '`) | Max over variants | SC |
|---|---|---|---|
| A | 10 | 10 | **1.000** |
| B | 10 | 10 | **1.000** |
| C | 8 | 10 | **0.800** |

### quant_score

| Variant | RC x 0.30 | IC x 0.25 | SR x 0.15 | DC x 0.15 | SC x 0.15 | quant_score |
|---|---|---|---|---|---|---|
| A | 0.300 | 0.228 | 0.150 | 0.150 | 0.150 | **0.978** |
| B | 0.300 | 0.225 | 0.150 | 0.150 | 0.150 | **0.975** |
| C | 0.300 | 0.222 | 0.150 | 0.150 | 0.120 | **0.942** |

RC, SR and DC tie at 1.000 under the specified rules. All of the spread comes from IC and SC.

## Qualitative pass 1

### Completeness

| Criterion | Variant A verdict | A evidence | Variant B verdict | B evidence | Variant C verdict | C evidence |
|---|---|---|---|---|---|---|
| 1. Covers all explicit requirements of the source input | MET | RC 13/13: C-1 to C-9, FR-4, FR-5, FR-10 to FR-12, FR-14 trace every brief item. | MET | RC 13/13: C-1 to C-9, FR-2, FR-3, FR-5, FR-9, FR-11 trace every brief item. | MET | RC 13/13: FR-2, FR-3, FR-6, FR-8, FR-10, FR-11, FR-14, FR-16 to FR-18 trace every item. |
| 2. Addresses edge cases and failure scenarios | MET | FR-11 item 8: "unparseable output counts as a failed run, not zero findings"; R-9 formatter alters rubric. | MET | FR-9 item 9: default outcome "if the test fails or is not run by that date"; R-8 installer skips skill. | MET | FR-15: "Empty input shall be distinguished from a verified absence of findings"; case table required. |
| 3. Includes dependencies and prerequisites | MET | FR-5 full stoprule file list; template field 3 "Dependencies and consumers"; FR-7 ponytail outside skill. | MET | Section 7 starting-facts table: supporting files, script line counts, consumers for each variant. | MET | FR-5 "Inventory the complete dependency surface"; ponytail's external skill "shall not be presented as repository-contained". |
| 4. Defines success or completion criteria | MET | Every FR-1 to FR-15 has an Acceptance line, e.g. FR-14 "status is pending when first presented". | MET | Every FR has Acceptance, e.g. FR-15 "Reverting the change set leaves the baseline byte-identical". | MET | Acceptance criterion per FR; "Drafting is complete when every requirement maps to a document location". |
| 5. States what is out of scope | MET | Section 2 "Not in scope": copying before approval, #549 plan, #734 unattended section, running iterate tests. | MET | Section 2 Non-goals: deciding here, merging ledger shapes, mirror drift, re-running 346, deleting archives. | MET | Purpose: "Non-goals are implementing the decisions, rerunning the entire experiment archive, reconstructing missing measurements". |

### Correctness

| Criterion | Variant A verdict | A evidence | Variant B verdict | B evidence | Variant C verdict | C evidence |
|---|---|---|---|---|---|---|
| 1. No factual errors or hallucinated claims | MET | Spot-checked true: 488 lines; lines 256/266/453; five sha256 prefixes; FINAL-REPORT.md:42; mirror 38,258/40,197 bytes. | MET | Spot-checked true: byte sizes, 7,589 script lines, report line 2934, CAP_REVIEWS = 3, "#877 before #734". | MET | Few concrete facts; checked ones (armb naming-only, six absent control files, frozen rubric) match the seed brief. |
| 2. Approaches feasible with stated constraints | MET | FR-13: manifest is "that plan's input, not work done now"; C-2 allows findings under `.dev/`. | MET | FR-15 promotes after approval, one variant per change set, with sync-dev, verify-sync and pytest. | MET | FR-17 keeps promotion as future obligations; unassigned roles "marked pending and escalated to the owner". |
| 3. Terminology consistent | MET | Section 3 closed set KEEP/ALIGN/RETIRE/ITERATE used unchanged in FR-5, FR-12, FR-13 and section 8. | MET | Section 3 separates outcome (keep-and-commit, fold, retire, iterate) from disposition (keep, merge, drop); used consistently. | NOT MET | FR-11 "every retained variant": "retained" is not align/retire/iterate; baseline also called "current baseline", "today's baseline". |
| 4. No internal contradictions | NOT MET | X-002, X-006: C-5 "must not" against section 8 debt path; FR-12 "known to port" while OQ-2 open. | NOT MET | X-004: FR-10 forbids the hard-gate edit, R-5 calls its absence a regression; X-005: FR-14 against OQ-3. | MET | No self-conflict found; its X-003 and X-007 conflict with the seed, not internally. |
| 5. Claims supported by evidence or rationale | MET | FR-10 cites FINAL-REPORT.md:42 and Q-38; FR-5 reason "#733 and #734 have no other computed verdict source". | MET | P-1 cites research "report line 2934"; C-4 cites FINAL-REPORT.md:42; starting facts give hashes and sizes. | NOT MET | Baseline "identified in the supplied analysis"; "two supplied evidence documents" unnamed; no path, line or commit cited. |

### Structure

| Criterion | Variant A verdict | A evidence | Variant B verdict | B evidence | Variant C verdict | C evidence |
|---|---|---|---|---|---|---|
| 1. Logical section ordering | MET | Purpose, Scope, Definitions, FRs, Constraints, Template, Findings, Maintainability, Risks, Open questions (sections 1 to 10). | MET | Purpose, Scope, Definitions, Principles before the FRs that cite them, Constraints, Template, Findings, Risks, OQ. | MET | Purpose and scope, Definitions, FRs, Template, Findings, Test surface, Risks, Open questions. |
| 2. Consistent hierarchy depth | MET | H1 plus ten H2; every requirement a bold-labelled paragraph at one level. | MET | H1 plus ten H2; FR, C and P items uniformly bold-labelled paragraphs or bullets. | MET | Eight H2, every FR a bold paragraph; flat and uniform, though no H1 title. |
| 3. Clear separation of concerns | MET | FRs (section 4), constraints (5), template (6), maintainability (8), risks (9) kept apart. | MET | Principles (section 4), FRs (5), constraints (6) separate; FR-7 cites P-1 rather than restating it. | NOT MET | No constraints section; gate, repository rules and #878 folded into FR-2, FR-17, FR-18 (S-002). |
| 4. Navigation aids | MET | Numbered sections; 38 resolved internal references, e.g. "section 6", C-5, OQ-5; findings end with evidence index. | MET | Numbered sections; 46 resolved internal references, e.g. template field 7 requires a principle P-1 to P-6. | NOT MET | Unnumbered sections; only 3 internal references; risks and open questions carry no IDs to cite. |
| 5. Follows requirements-spec conventions | MET | ID-labelled FR, C, R, OQ items; definitions; scope; Acceptance per FR; status, date, owner header. | MET | ID-labelled FR, C, P, R, OQ items; definitions table; Acceptance per FR; status and baseline header. | MET | "shall" register; FR-1 to FR-18 each with "Acceptance criterion"; definitions and non-goals. |

### Clarity

| Criterion | Variant A verdict | A evidence | Variant B verdict | B evidence | Variant C verdict | C evidence |
|---|---|---|---|---|---|---|
| 1. Unambiguous language | MET | FR-3 "exactly one outcome from the closed set"; FR-9 "no pair missing or doubled". | MET | FR-9 "default outcome is retire or fold, never another iterate"; FR-10 "Only three kinds are allowed". | NOT MET | FR-15 "relevant missing, malformed..."; FR-17 "applicable command mirror obligations"; FR-14 "representative inputs" left undefined. |
| 2. Concrete, not abstract | MET | FR-1 gives five sha256 prefixes and line counts; section 3 pins `44e877319` and lines 256/266/453. | MET | Section 7 starting-facts table: paths, sha256 prefixes, byte sizes, script line counts per variant. | NOT MET | No commit, path, line or hash; 19 of 100 lines concrete against 62/144 (A), 81/182 (B). |
| 3. Each section has one clear purpose | MET | Each of the ten sections single-topic, e.g. section 8 holds only maintainability and extension rules. | MET | Each section single-topic; section 7 starting facts are labelled inputs "the template must use". | NOT MET | Merged headings: "Purpose and scope", "Definitions and evidence baseline", "Findings-document structure and acceptance review". |
| 4. Terms defined on first use | MET | Section 3 defines variant, base text, archive, contract, outcome, shared finding model, #890-affected evidence, evidence grade. | MET | Section 3 table defines package root, baseline, base text, outcomes, disposition, #890-affected figure, shared model. | NOT MET | "shared finding model" (FR-11) and figures "#890 does not touch" (FR-6) used but never defined. |
| 5. Actionable next steps or decision points | MET | Section 10: OQ-1 to OQ-8 each with owner and "Needed by"; findings section 2 "Decisions asked of the owner". | MET | Section 10 gives every OQ an owner and a proposed default, e.g. OQ-3 "Retire all three". | MET | Open questions name role owners and resolve-by points, e.g. "Resolve before command promotion". |

### Risk coverage

| Criterion | Variant A verdict | A evidence | Variant B verdict | B evidence | Variant C verdict | C evidence |
|---|---|---|---|---|---|---|
| 1. At least 3 risks with probability and impact | NOT MET | Section 9 table has an Effect (impact) column but no probability for R-1 to R-10. | NOT MET | Section 9 table has Risk and Mitigation columns only; no probability or impact. | NOT MET | "Risks and controls" table has Risk and Required control only; no probability or impact. |
| 2. Mitigation for each risk | MET | Mitigation column filled for all ten, e.g. R-9 "C-7; sha256 pinning test (section 8)". | MET | Mitigation for all ten, e.g. R-10 "Keep to P-5; handle that drift under OQ-6". | MET | Each of eight risks has a "Required control", e.g. "Consumer compatibility matrix, stale-plan rejection". |
| 3. Failure modes and recovery | MET | Section 8: "A failed or expired ITERATE test appends an entry moving the outcome to its stated default." | MET | FR-15 "Reverting the change set leaves the baseline byte-identical"; findings section 11 "how to revert each one". | MET | FR-10: "Any mismatch blocks claims of frozen-rubric compliance and is reported for owner resolution." |
| 4. External dependencies and their failure | MET | R-8 ponytail's outside plugin skill: "Not runnable from the repository alone"; R-1 installed files differ. | MET | FR-12 outside dependency `ponytail:ponytail-review`; R-4 archives differ from installed files, mitigated by FR-13 disclosure. | MET | FR-5 "missing dependencies block a claim of runnable completeness"; test surface covers "missing external dependency". |
| 5. Monitoring or validation for risk detection | MET | Section 8 guards travel as tests: rubric sha256 pinning, #878 check, installer name check. | MET | FR-10 "each byte-identical target's sha256 equals its source's"; FR-15 `make verify-sync` and pytest. | MET | Findings section 6 test matrix "separating proposed, executed, failed, and unavailable checks"; acceptance reviewer. |

### Invariant and edge case coverage

| Criterion | Variant A verdict | A evidence | Variant B verdict | B evidence | Variant C verdict | C evidence |
|---|---|---|---|---|---|---|
| 1. Boundary conditions for collections (empty, single, maximum) | MET | FR-11 item 8: "unparseable output counts as a failed run, not zero findings"; empty field says "n/a" and why. | MET | FR-12: "Retire decisions add no rows"; keep or fold "adds at least one row"; consumers "none found". | MET | FR-15 empty input against verified absence; test surface "empty diffs" and cases "at the cap and beyond it". |
| 2. State interactions across component boundaries | MET | FR-6 field map from the variant ledger schema to `review-ledger/1`, each field or "no counterpart". | MET | C-9: #733's gate reads the stoprule report (PASS, `review=N/3`, plan hash, check exit 0). | MET | FR-8 consumer matrix: valid report plus rejections for changed plan, inconsistent count, missing sentinel. |
| 3. Guard condition gaps | MET | FR-2 installed-state line in all five records; no installed-state claim may be graded VERIFIED. | MET | FR-13 lists unverified assumptions: archive/installed byte match, 17-of-17 hashes, changes after 2026-11-08. | MET | FR-15 "failed validation shall never count as a clean pass"; FR-18 unavailable checker is "not a recorded pass". |
| 4. Count divergence (off-by-one, inclusive/exclusive) | NOT MET | Only uniqueness (FR-9 "no pair missing or doubled"); `review=N/3` and cap have no inclusive or off-by-one rule. | NOT MET | Only uniqueness (FR-11 "exactly one of the two lists"); `review=N/3` and `CAP_REVIEWS = 3` get no boundary rule. | MET | "Cases at the cap and beyond it shall have distinct expected outcomes"; matching counts alone are insufficient. |
| 5. Interaction effects when pieces combine | MET | R-4: merging hard gate and Unattended mode "collides with #734"; R-5 #877/#878 merge order. | MET | C-9 "#877 merges before #734"; R-10 promotion plus drift fix "makes it hard to revert". | MET | FR-18 "Both merge-order scenarios have a named responsibility"; FR-9 regression check that neither section is lost. |

## Subtotals

| Dimension | Variant A | Variant B | Variant C |
|---|---|---|---|
| Completeness | 5/5 | 5/5 | 5/5 |
| Correctness | 4/5 | 4/5 | 3/5 |
| Structure | 5/5 | 5/5 | 3/5 |
| Clarity | 5/5 | 5/5 | 1/5 |
| Risk coverage | 4/5 | 4/5 | 4/5 |
| Invariant and edge case coverage | 4/5 | 4/5 | 5/5 |
| **Total** | **27/30** | **27/30** | **21/30** |
| **qual_score (total/30)** | **0.900** | **0.900** | **0.700** |

**Floor check (Invariant and edge case coverage at least 1 of 5):** A 4/5 passes, B 4/5 passes, C 5/5 passes. All three are eligible as base, so no suspension or warning applies.

Pass-1 notes for the pass-2 reconciliation:
- A and B tie on qual_score. A leads on quant_score by 0.003, which is IC: 3 of 34 claims against 4 of 40.
- C has the highest invariant coverage (the only MET on count divergence) and the lowest clarity.
- No variant gives risk probabilities, so Risk criterion 1 is NOT MET for all three.
