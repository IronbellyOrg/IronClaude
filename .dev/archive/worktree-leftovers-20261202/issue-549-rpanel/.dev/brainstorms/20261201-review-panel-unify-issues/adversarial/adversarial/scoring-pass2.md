# Scoring pass 2: qualitative layer (position-bias pass, reverse order C, B, A)

Variants: C = variant-3-haiku-architect.md, B = variant-2-sonnet-analyzer.md, A = variant-1-opus-scribe.md.
Evaluated in the order C, then B, then A. Method: Claim-Evidence-Verdict, binary, no partial credit. Evidence uses quotes or section names. Contradiction labels (X-nnn) come from diff-analysis.md and were checked against the variant text.

How the Invariant and Edge Case dimension is read in this domain (rows 1 to 5 of that table):
1. Boundary conditions for collections = empty sets (for example no proven designs, empty commit list).
2. State interactions across component boundaries = a card answered "do nothing" and what happens to the children that depend on it.
3. Guard condition gaps = ordering guards and write-scope boundaries.
4. Count divergence = numbering and count consistency.
5. Interaction effects = features or decisions that combine.

Rules I applied the same way to all three: a hedge that sits inside a pass condition counts against "unambiguous language"; a term used with no gloss counts against "defined on first use"; "probability and impact assessment" needs an explicit rating or an explicit likelihood and consequence pair.

## Dimension 1: Completeness

| Criterion | C | B | A |
|---|---|---|---|
| 1. Covers all explicit requirements from source input | MET. "Disposition of existing issues" gives draft comments for #549, #520 and #487; "Already done" and "Dropped as stale" map items. Gap noted: GitHub sub-issue linking is never stated. | MET. Disposition table has a "Comment to post" column for #549, #520, #487; "Sub-issue mechanics: ... linked with the GitHub sub-issue API (read form: `gh api repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues`...)"; 549 AC3 plan handled by card D11. | MET. Disposition table plus "Comments to post" bullets for #549, #520, #487 and "On #550: none". Gap noted: GitHub sub-issue linking is only implied by the "sub-issue index". |
| 2. Addresses edge cases and failure scenarios | MET. Risks 1 to 12, for example "3. Silent tier failover makes served-model identity unverifiable". | MET. R1 to R13, for example "R12 GitHub behavior assumed without a source: one parent per sub-issue". | MET. Risks 1 to 13, for example "6. Gate baseline is not green today." |
| 3. Includes dependencies and prerequisites | MET. "Depends on" column; coordinator item 1 "A child whose dependencies are not closed is not claimable". | MET. "Depends on (rows + open cards)"; coordinator step 3 lists `gh issue view`, `gh pr view`, `git merge-base --is-ancestor`. | MET. "Depends on" column; "Preconditions before claiming RP-n (all must hold...)" with three items. |
| 4. Defines success/completion criteria | MET. "The parent closes only when: 1. ... 5." plus per-gate "Passes when". | MET. "Parent close rule (feature, not process): close when all hold" and "Passes when" per gate. | MET. "Close rule ... (a) ... (b) ... (c)" plus "Passes when" per gate. |
| 5. Specifies what is explicitly out of scope | MET (weak). "The entire #487 automation framework is not a parent-close requirement"; coordinator item 5 "Do not restore the retired tasklist command family." No dedicated out-of-scope list. | MET. "Not scheduled and not in the parent: PR review module (no code...), ... the Decide module..." | MET. "Not a sub-issue, on purpose: PR review as a future caller"; "Out of scope (file separately)". |
| Subtotal | 5/5 | 5/5 | 5/5 |

## Dimension 2: Correctness

| Criterion | C | B | A |
|---|---|---|---|
| 1. No factual errors or hallucinated claims | NOT MET. Gate G5 runs `uv run superclaude review panel lint --help` but no lint module exists in `cli/review/` at HEAD (X-018). It credits "PRs #484 ... #582 (rule evolution)" for the AC2 escalation, which the reports do not cite (X-026). | NOT MET. "`/sc:issue --claim <N> --repo IronbellyOrg/IronClaude`": `--repo` is not a documented flag (X-011). "Type and mode label come from `/sc:issue --create`" is ruled out by the 921 notes (X-012). Also "4 to 5 comments each" is low for #549 (X-004). | MET. No checked factual error found in the diff analysis. Named gate files exist at HEAD (A-002); the open facts are labelled, for example "The command that invokes `panel_lint` is UNVERIFIED". |
| 2. Technical approaches are feasible with stated constraints | NOT MET. G5 cannot pass as written; the S11 plan "Create the unification worktree" clashes with its own D6 pick of one worktree per child (X-007); close rule item 4 cannot be met by S08 "no re-test yet" (X-015). | NOT MET. It routes creation through `/sc:issue --create`, which the 921 judge notes say cannot post the Full and Standard family (X-012). | MET. Gates are real commands, for example "uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py ... -q". No infeasible step found. |
| 3. Terminology used consistently and accurately throughout | NOT MET. S08 and the #550 comment wait on "the harness question (card D1)" but D1 is the finding model (X-017). "Mandatory children S01-S11" while the table also holds S06b (X-025). | MET. "G-base", "G-contract", "G1..G10", "Q1..Q3", "S1..S11" are used the same way throughout. | MET. "RP-n", "G-A", "G-Q1/G-Q2" are stable; RP-1 adds a glossary for the four "ledger" meanings. |
| 4. No internal contradictions | NOT MET. Item 2 "Claim and run one child at a time" against item 7 "S04 and S08 may start ... in parallel" (X-013); S11 against D6 (X-007); close rule item 4 against S08 (X-015); #549 worktree rule "cannot rule a feature parent" against close rule item 4 (X-016). | NOT MET. "**Decision: create a NEW parent issue**" against "every decision stays OPEN" (X-002); "fixed order" against "a later row may be taken" (X-014); D9-b leaves #550 under #549 while #549 is closed (X-005). | NOT MET. D11-b "#549, which then stays open until #550 closes" against closing #549 after the parent and children exist (X-005); D10-b "create a unification worktree" against "No worktree is created ... without the owner's typed go" (X-006); #890 "linked from #550" against "On #550: none" (X-010). |
| 5. Claims supported by evidence or rationale | MET. Claims carry tags such as "[E2 §3 items 8, 13-14; E6 §3 rows 3-5]"; unknowns are tagged UNVERIFIED. | MET. Claims carry tags such as "(549-XC 4 R2)"; closes with a "Not verified by this spec" list. | MET. "Every claim cites a source by key and section"; closes with a "Not verified in this spec" list. |
| Subtotal | 1/5 | 2/5 | 4/5 |

## Dimension 3: Structure

| Criterion | C | B | A |
|---|---|---|---|
| 1. Logical section ordering | MET. Parent shape, disposition, children, gates, done, dropped, cards, coordinator, risks; "Order rationale" paragraph under the children. | MET. "Root causes" first, then shape; "Ordering rule (derived from the root causes)". | MET. "How to read this spec" first; "Order rationale (one line per principle)". |
| 2. Consistent hierarchy depth | MET. Nine H2 sections with tables; no orphan subsections. | MET. H2 sections with H3 "Deterministic gates" and "Quality evals". | MET. H2 sections with H3 "Deterministic gates" and "Quality evals (never block a merge)". |
| 3. Clear separation of concerns | MET. A deterministic gate table, then "Quality evals (not deterministic; ...)". | MET. Deterministic gates and Q1 to Q3 are separate tables. | MET. "Two kinds, kept apart on purpose." |
| 4. Navigation aids present | MET. "Evidence register" E1 to E6 and T with full paths; section tags in every claim. | MET. Evidence key; "Suggested order to ask: D11, D6, D8 ..." | MET. "Short names used below"; "Suggested answer order: D1, D11, D4, ..." |
| 5. Follows conventions of the artifact type | MET. All nine sections the seed asks for are present; cards are prose, not a table. | MET. All nine plus "Root causes". | MET. All nine plus "How to read". |
| Subtotal | 5/5 | 5/5 | 5/5 |

## Dimension 4: Clarity

| Criterion | C | B | A |
|---|---|---|---|
| 1. Unambiguous language | NOT MET. G5 "and, if the subcommand exists, the version/pin check" puts a hedge inside a pass condition; "it could run in parallel with S05 where S03 is closed"; item 7 "where the coordinator can run two workers". | MET. Every gate has a "Passes when" cell; open points are labelled UNVERIFIED with an owner step, for example "exact command UNVERIFIED, S7 records it". | MET. "Expected: issue `CLOSED`; PR `MERGED` with `baseRefName` `integration`; `IN_INTEGRATION` printed." Open points are labelled UNVERIFIED with an owner step. |
| 2. Concrete rather than abstract | MET. "`uv run pytest tests/cli/reflect/test_verdict_mapping.py -v` ... all tests pass (38 tests today, 37 before #889)". | MET. G-base command block with "at least 38" test count check. | MET. G-A command block and the runnable claim-time verification block. |
| 3. Each section has a clear purpose | MET. For example "Open owner decisions for decision cards: Cards D1 to D6 are written for the parent's decision-cards comment". | MET. "Root causes (why the three issues cannot be claimed today)". | MET. "How to read this spec (audit conventions)". |
| 4. Acronyms and domain terms defined on first use | NOT MET. "AC", "OQ-7", "C520-1", "K9", "wonsol", "Tier 0" are used with no gloss. | NOT MET. D1 reads "(K3, OQ-7, C520-1)" with no gloss; "wonsol" and "AC" are undefined. Evidence keys and MDE are defined, but that is not enough. | NOT MET. "AC1b", "OQ-7", "C520-1", "wonsol" are undefined, though keys, labels and short names are defined. |
| 5. Actionable next steps or decision points | MET. Each card ends with "Blocks:" and "Pick:"; seven numbered coordinator items. | MET. Cards have a "Blocks" column and an asking order; nine numbered coordinator items. | MET. Cards have reply codes and "Blocks"; coordinator claim rule, preconditions and recording rule. |
| Subtotal | 3/5 | 4/5 | 4/5 |

## Dimension 5: Risk Coverage

| Criterion | C | B | A |
|---|---|---|---|
| 1. At least 3 risks with probability and impact assessment | NOT MET. "Each risk names the exposure, the trigger and the mitigation": no probability or impact rating on any risk. | NOT MET. Columns are Risk, Evidence, Mitigation: no rating. | NOT MET. "Format: risk, trigger, mitigation in this spec, evidence": no rating. |
| 2. Mitigation strategy for each risk | MET. Every one of the 12 has a Mitigation, for example risk 4 "S03 is the first code child and the mapping is its acceptance core". | MET. Every one of R1 to R13 has a Mitigation, for example R1 "S1 runs it first and stops everything if red." | MET. Every one of the 13 has a mitigation, for example risk 6 "RP-4 records the first run; failures there are reported before any code sub-issue starts." |
| 3. Failure modes and recovery procedures | MET. S11 "stops on any unknown"; S05 "keep legacy path intact"; S10 "escalates rather than rewriting the spec from memory". | MET. R4 "defined fallback (D1-d)"; R12 "fall back to D9-b". | MET. "A G-A failure on clean integration is reported to the owner and blocks the claim"; "A sub-issue that closes without that comment is reopened." |
| 4. External dependencies and their failure scenarios | MET. Risk 2 (#487 blocked), risk 3 (silent failover), risk 6 (spec file only on a branch). | MET. R7 (failover), R10 (headless rule), R11 (open PRs move fixtures). | MET. Risk 5 (failover), risk 7 (open PRs #953, #969, #951), risk 10 (#487). |
| 5. Monitoring or validation mechanism | MET. Quality runs with unknown served identity are "marked INVALID, not compared"; G8 full-suite merge checkpoint. | MET. "Coordinator re-runs G-base at claim time"; "Q1 stops as INVALID on substitution". | MET. "re-run G-A on a fresh checkout of origin/integration"; the recording rule on every close. |
| Subtotal | 4/5 | 4/5 | 4/5 |

## Dimension 6: Invariant and Edge Case Coverage

| Criterion | C | B | A |
|---|---|---|---|
| 1. Boundary conditions for collections (empty sets) | MET. Close rule item 4: "or its inventory proves none qualify". | MET. G3 "S11 created or 'none proven' stated"; "S11 ... NOT created now". | MET. Gate C: "`git log origin/integration..origin/ironbelly/shadow-runs` is empty, or each listed commit has a written reason". The no-proven-designs case is only implied by "closed as moved". |
| 2. State interactions across boundaries (card answered "do nothing") | NOT MET. Close rule item 1 says "all mandatory children S01-S11 are closed" with no deferral. D2 option (d) drops the panel path while S05 stays mandatory. Only risk 4 covers D1-(d): "the parent records the interim state". | MET. "S9 ... If D4 keeps `legacy`, the owner defers it and the parent can still close"; close rule allows "owner deferred it in chat". | MET. "RP-7 may be closed as moved when card D5 is answered D5-b"; close rule (c) "answered by the owner or marked moot". |
| 3. Guard gaps (ordering guards, write-scope boundaries) | NOT MET. Rewrites #550 and drafts comments for #550, #890, #489 and #877 with no card for the extra writes (X-008). Item 7 weakens the one-at-a-time order (X-013). | NOT MET. Coordinator step 6 "After S6 closes, comment on #877, #733, #734 and #878" has no card (X-009). "a later row may be taken" skips order (X-014). The #550 write is guarded by D9. | MET. Risk 2 "The restructure itself breaks the write limit ... Mitigation: card D11"; "Never claim RP-(n+1) while RP-n is open". One small leak (#890 link, X-010) is counted under Correctness 4. |
| 4. Count and numbering consistency | NOT MET. Close rule "S01-S11" against 12 children including S06b (X-025). | NOT MET. Title says "ten sub-issues" but the table has 11 rows (S11 conditional); gate numbering skips G9 (X-025). | NOT MET. Disposition closes #549 "after the parent and RP-1 to RP-11 exist" while the comment moves AC5, AC6, AC8 to RP-12. It does handle the test count correctly: "38 test functions ... the old '36' is dropped". |
| 5. Interaction effects when components combine | MET. Risk 9 "reflect profile caps reviewers at 3 ... 487's best-measured shapes are 7 wide"; risk 8 moving baselines. | MET. R9 "Editing the tier file for S2 breaks golden hashes"; R10 headless rule also stops reflect runs. | MET. Risk 3 "Second ledger shape lands before the model decision"; risk 7 open PRs shift gate fixtures. |
| Subtotal | 2/5 | 3/5 | 4/5 |

Edge case floor check (needs at least 1 of 5): C 2/5, B 3/5, A 4/5. All three are eligible.

## Summary

| Dimension | C | B | A |
|---|---|---|---|
| Completeness | 5 | 5 | 5 |
| Correctness | 1 | 2 | 4 |
| Structure | 5 | 5 | 5 |
| Clarity | 3 | 4 | 4 |
| Risk Coverage | 4 | 4 | 4 |
| Invariant and Edge Case | 2 | 3 | 4 |
| Total met | 20 | 23 | 26 |
| qual_score (met / 30) | 0.667 | 0.767 | 0.867 |

Drivers of the spread: C loses most points on Correctness (nonexistent lint command, S01-S11 against S06b, close rule that cannot be met) and on write-scope and card-deferral guards. B loses points on the `--repo` and `--create` command errors, its own "Decision" label, and unguarded comments on four off-list issues. A loses points only on three small internal contradictions (D11-b, D10-b, #890 link) and the RP-11 versus RP-12 off-by-one.
