# Scoring pass 2 (reverse order: C, B, A), qualitative only

## Qualitative pass 2

Method: 30-criterion additive binary rubric, Claim-Evidence-Verdict, scored C then B then A per criterion. MET only with a cited quote or section; no partial credit. Inputs read: `blind/variant-C.md`, `blind/variant-B.md`, `blind/variant-A.md`, `diff-analysis.md`, `seed-brief.md`. Debate files and other scoring files were not read. For Correctness 1, the checkable facts in A and B were checked against the repository at `44e877319` (headings at lines 256, 266, 453; five command sha256 prefixes, line counts and sizes; script line counts summing to 7,589; plugin mirror 38,258 against 40,197 bytes; `FINAL-REPORT.md:42`; research report lines 2873 and 2934; rubric B1 to B3; `product-paths.txt` present). All matched.

### Completeness

| Criterion | Variant C verdict | C evidence | Variant B verdict | B evidence | Variant A verdict | A evidence |
|---|---|---|---|---|---|---|
| 1. Covers all explicit requirements of the seed brief | MET | FR-1 to FR-18 map every seed item: order FR-3, #890 FR-6, #549 FR-16, gate FR-2, #878 FR-18. | MET | FR-3 keep-and-commit with reason; FR-11 port lists; C-8 repository rules; C-9 gate fields; FR-9 iterate test. | MET | FR-5 stoprule file list and reason; FR-12 port list; C-8 repository rules; FR-11 iterate test; FR-14 approval. |
| 2. Edge cases and failure scenarios | MET | FR-15: "missing, malformed, stale, duplicated, contradictory, and out-of-order evidence"; empty input versus verified absence. | MET | FR-9 item 9: default outcome "if the test fails or is not run"; R-7 rubric altered; R-8 skill skipped. | MET | FR-11.8 "unparseable output counts as a failed run, not zero findings"; FR-11.9 default on failure or missed deadline. |
| 3. Dependencies and prerequisites | MET | FR-5 "Inventory the complete dependency surface"; findings item 7 covers #520, #733, #734, #731, #878. | MET | Section 7 starting-facts table lists supporting files and consumers per variant; FR-12 names ponytail's outside skill. | MET | Template field 3 "Dependencies and consumers"; FR-5 full stoprule file list; FR-7 ponytail outside skill. |
| 4. Success or completion criteria | MET | Every FR has an "Acceptance criterion"; "Drafting is complete when every requirement maps to a document location". | MET | Every FR-1 to FR-15 has an *Acceptance* line, e.g. FR-15 "`make verify-sync` passes". | MET | Every FR has *Acceptance*, e.g. FR-13 "`git status` shows no change under `src/`, `tests/`, `docs/` or `plugins/`". |
| 5. States what is out of scope | MET | Section 1: "Non-goals are implementing the decisions, rerunning the entire experiment archive, reconstructing missing measurements". | MET | Section 2 "Non-goals": no copy before approval, no ledger merge, no mirror-drift fix, no 346 re-runs. | MET | Section 2 "Not in scope": copy before approval, #549 plan, `## Unattended mode`, installed-file recovery, running iterate tests. |

### Correctness

| Criterion | Variant C verdict | C evidence | Variant B verdict | B evidence | Variant A verdict | A evidence |
|---|---|---|---|---|---|---|
| 1. No factual errors or hallucinated claims | MET | No checkable error; "Archived variants predate both sections" matches the seed (472-line base lacks both). | MET | Verified: headings at 256/266/453, 7,589 script lines, mirror 38,258 vs 40,197 bytes, report lines 2873/2934. | MET | Verified: five sha256 prefixes and line counts, `FINAL-REPORT.md:42` wording, rubric B1 to B3, mirror sizes. |
| 2. Approaches feasible with stated constraints | MET | Drafting only: "Proposed tests are requirements for later authorized work"; FR-14 inconclusive rule as fallback. | MET | FR-10 list source `product-paths.txt` exists in each build archive; FR-1 findings-only commit is checkable. | MET | FR-13: promotion "runs through a written implementation plan"; manifest is input, not work done now. |
| 3. Terminology consistent | NOT MET | Defines keep, merge, drop, yet FR-13 uses "retention, consolidation, or archival retirement"; "retained variant" undefined. | MET | Outcome set (keep-and-commit, fold, retire, iterate) and disposition set (keep, merge, drop) defined and reused in FRs. | MET | Outcomes KEEP, ALIGN, RETIRE, ITERATE versus contract keep, merge, drop used consistently in FR-3, FR-9, FR-12. |
| 4. No internal contradictions | MET | None found; FR-1 allows a component action against the disposition only with "an explicit explanation". | NOT MET | FR-14 "applying every retire decision changes no file" versus OQ-3 default "Retire all three. Fold c3 and c4". | NOT MET | C-5 "must not become a second review loop", yet R-3 equates unlike ledgers with one and accepts "named debt". |
| 5. Claims supported by evidence or rationale | NOT MET | No path, line or issue-section citation anywhere; claims rest on unnamed "two supplied evidence documents". | MET | Cites "report line 2934", "`FINAL-REPORT.md:42`", "line 2873"; principles P-1 to P-6 give rationale FRs cite. | MET | FR-10 cites `FINAL-REPORT.md:42` and Q-38; FR-11.4 reason "since a verifier pass can cut both". |

### Structure

| Criterion | Variant C verdict | C evidence | Variant B verdict | B evidence | Variant A verdict | A evidence |
|---|---|---|---|---|---|---|
| 1. Logical section ordering | MET | Purpose, definitions, requirements, template, findings structure, test surface, risks, open questions, in that sequence. | MET | Sections 1 to 10: purpose, scope, definitions, principles, FRs, constraints, template, findings, risks, questions. | MET | Sections 1 to 10: purpose, scope, definitions, FRs, constraints, template, findings, maintainability, risks, questions. |
| 2. Consistent hierarchy depth | MET | Eight H2 sections, no sub-headings; every requirement is a bold FR paragraph with an acceptance line. | MET | H1 plus ten numbered H2; requirements uniformly bold FR paragraphs; no deeper headings. | MET | H1 plus ten numbered H2; FR, C, R and OQ items all at one level. |
| 3. Clear separation of concerns | NOT MET | No constraints section; gate, frozen rubric and repository rules are embedded as FR-2, FR-10, FR-17. | MET | Separate sections for principles (4), requirements (5), constraints (6), template (7), risks (9). | MET | Requirements (4), constraints (5), template (6), maintainability rules (8), risks (9) kept apart. |
| 4. Navigation aids | NOT MET | Unnumbered sections; risks and open questions carry no IDs; only sparse references like "the full FR-14 comparison". | MET | Numbered sections; FR, C, P, R, OQ IDs cross-referenced (FR-7 cites P-1; template cites FR-6, FR-7). | MET | Numbered sections; FR, C, R, OQ IDs; template fields cite FR-1, FR-2, FR-8, FR-11. |
| 5. Follows requirements-spec conventions | MET | "Shall" register; FR-1 to FR-18 each with an acceptance criterion; definitions and non-goals present. | MET | Status line, definitions table, numbered FRs with acceptance, constraints, risks, owned open questions. | MET | Status, date and baseline header; definitions; numbered FRs with acceptance; constraints; risks; owned open questions. |

### Clarity

| Criterion | Variant C verdict | C evidence | Variant B verdict | B evidence | Variant A verdict | A evidence |
|---|---|---|---|---|---|---|
| 1. Unambiguous language | NOT MET | "copied into distributable source" leaves `tests/` unclear; "retained variant" and "the supplied analysis" unidentified. | MET | Baseline "pinned to commit `44e877319`"; FR-10 "Only three kinds are allowed" closes post-copy edits. | MET | Closed outcome set with defined meanings; FR-1 exact prefixes; FR-11 fields "fixed before any run". |
| 2. Concrete, not abstract | NOT MET | No archive path, hash, line number or baseline commit; "byte comparison with the archived reference" is unnamed. | MET | Starting-facts table gives paths, sha256 prefixes, sizes, script line counts and consumers per variant. | MET | FR-1 lists paths, line counts and sha256 prefixes; FR-6 names `review-ledger/1` fields. |
| 3. Each section has one clear purpose | NOT MET | Dual-purpose sections: "Definitions and evidence baseline"; "Findings-document structure and acceptance review". | MET | Each numbered section is single-topic; section 7 starting facts serve the template it defines. | MET | Each numbered section is single-topic; section 8 confined to maintainability and extension rules. |
| 4. Terms defined on first use | NOT MET | "#890" (FR-6) and "shared finding model" (FR-11) used but never defined in Definitions. | MET | Definitions table covers baseline, base text, outcomes, contract, #890-affected figure, shared finding model, UNVERIFIED. | MET | Section 3 defines base text, archive, installed state, outcomes, shared finding model, #890-affected evidence, grades. |
| 5. Actionable next steps or decision points | MET | Each open question names role owners and a resolve-by point, e.g. "Resolve before command promotion." | MET | OQ table gives an owner and a proposed default for each of OQ-1 to OQ-7. | MET | OQ table with owner and "Needed by"; findings section 2 lists owner calls with recommendations. |

### Risk coverage

| Criterion | Variant C verdict | C evidence | Variant B verdict | B evidence | Variant A verdict | A evidence |
|---|---|---|---|---|---|---|
| 1. At least 3 risks with probability and impact | NOT MET | Risk table has only risk and "Required control" columns; no probability or impact. | NOT MET | Risk table columns are ID, Risk, Mitigation; no probability or impact rating. | NOT MET | "Effect" column gives impact, but no probability for any of R-1 to R-10. |
| 2. Mitigation for each risk | MET | Every one of eight risks has a "Required control" entry. | MET | Each of R-1 to R-10 has a mitigation, e.g. R-7 "Check the FR-10 hash after copying". | MET | Each of R-1 to R-10 has a mitigation, e.g. R-9 "sha256 pinning test (section 8)". |
| 3. Failure modes and recovery | MET | FR-10 mismatch "blocks claims ... reported for owner resolution"; unassigned roles "escalated to the owner". | MET | FR-9 item 9 default outcome on failed or unrun test; FR-15 revert leaves baseline byte-identical. | MET | Section 8: failed or expired ITERATE "appends an entry moving the outcome to its stated default". |
| 4. External dependencies and their failure | MET | FR-5: ponytail's external skill not repository-contained; "missing dependencies block a claim of runnable completeness". | MET | FR-12 ponytail needs `ponytail:ponytail-review`; R-6 wrong #877/#878 merge order fails front-matter checks. | MET | R-8: ponytail's outside skill, "Not runnable from the repository alone"; R-5 #878 merge order. |
| 5. Monitoring or validation for risk detection | MET | Controls: "Consumer compatibility matrix, stale-plan rejection, and failed-check rejection"; separate acceptance reviewer. | MET | R-3 "review every citation of `eval-workspaces/`"; R-8 name check on every file-list row. | MET | Section 8 guards travel as tests: rubric sha256 pin, #878 check, installer skill-name check. |

### Invariant and edge case coverage

| Criterion | Variant C verdict | C evidence | Variant B verdict | B evidence | Variant A verdict | A evidence |
|---|---|---|---|---|---|---|
| 1. Boundary conditions for collections (empty, single, maximum) | MET | FR-15 "Empty input shall be distinguished from a verified absence of findings"; cases "at the cap and beyond it". | NOT MET | No empty, single or cap-boundary case; `review=N/3` cap appears in C-9 without boundary treatment. | MET | FR-11.8: "unparseable output counts as a failed run, not zero findings". |
| 2. State interactions across component boundaries | MET | FR-8 consumer checks for #733, #734, #731: PASS, `review=N/3`, confirmed 0, plan hash, check exit. | MET | C-9: #733's gate reads stoprule report fields; FR-8 records each decision's relation to the shared model. | MET | FR-6 field map from the variant ledger to `review-ledger/1`; FR-5 lists #733's gate fields. |
| 3. Guard condition gaps | MET | FR-18 "An unavailable checker is a reported verification gap, not a recorded pass"; failed validation never clean. | MET | FR-10 sha256 equality after copy; R-8 installer name check; FR-13 lists unverified assumptions. | MET | FR-2 installed-state claims never VERIFIED; FR-7 ponytail KEEP must say how it runs repository-only. |
| 4. Count divergence (off-by-one, inclusive/exclusive) | MET | "Cases at the cap and beyond it shall have distinct expected outcomes"; FR-8 "inconsistent count" rejection case. | NOT MET | No off-by-one or count-mismatch case; only FR-11 "exactly one of the two lists" coverage rule. | NOT MET | No cap-boundary or count-mismatch case; only FR-9 "no pair missing or doubled". |
| 5. Interaction effects when pieces combine | MET | FR-9 regression check that "neither section is silently lost during alignment"; FR-18 both merge-order scenarios. | MET | R-5: promoted stoprule without hard gate "is a regression"; OQ-1 merges the hard gate in #734's edit. | MET | R-4: merging hard gate and `## Unattended mode` "collides with #734"; OQ-1 assigns that merge. |

## Subtotals

| Dimension | Variant C | Variant B | Variant A |
|---|---|---|---|
| Completeness | 5/5 | 5/5 | 5/5 |
| Correctness | 3/5 | 4/5 | 4/5 |
| Structure | 3/5 | 5/5 | 5/5 |
| Clarity | 1/5 | 5/5 | 5/5 |
| Risk coverage | 4/5 | 4/5 | 4/5 |
| Invariant and edge case coverage | 5/5 | 3/5 | 4/5 |
| **Total** | **21/30** | **26/30** | **27/30** |
| **qual_score** (total/30) | **0.700** | **0.867** | **0.900** |

Floor check (invariant and edge case coverage must be at least 1 of 5): Variant C 5/5, Variant B 3/5, Variant A 4/5. All three pass the floor and are eligible as base; no suspension warning applies.

Pass-2 ranking by qual_score: A (0.900), B (0.867), C (0.700). No dimension was scored 5/5 on risk by any variant: none gives a probability for any risk.
