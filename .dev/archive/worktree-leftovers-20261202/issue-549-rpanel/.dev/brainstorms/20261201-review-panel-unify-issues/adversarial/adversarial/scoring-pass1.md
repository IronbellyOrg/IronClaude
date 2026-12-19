# Scoring pass 1 (order A, B, C)

Variants scored as written. A = variant-1-opus-scribe.md, B = variant-2-sonnet-analyzer.md, C = variant-3-haiku-architect.md.
Rules: `~/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md`. Facts: `diff-analysis.md` (X-001 to X-026).
Note: the seed has no heading called "Output must decide", so its 7 "Open Questions (debate seeds)" are used as that list.

## PART 1: Quantitative layer

### RC: requirement coverage (17 source requirements)

Source list: 6 Constraints (K1 to K6), 4 Success Criteria (SC1 to SC4), 7 open questions (Q1 to Q7).
K1 `--repo` on every gh call. K2 no code/commits/PRs, GitHub writes only to 549/520/487/new. K3 decisions stay OPEN. K4 one at a time, fixed order, each with preconditions/base/verify/do-not-touch. K5 #487 must not stall deterministic gates. K6 link merged evidence.
SC1 parent in 921 Full, sub-issues linked, ordered with dependencies. SC2 each checkpoint names gate and pass rule. SC3 every item mapped. SC4 comment on 549/520/487, close only if superseded.
Q1 new parent or promote. Q2 #487 relation. Q3 close 549/520, #550 fate. Q4 granularity and where decision-only steps sit. Q5 deterministic vs quality gates and host. Q6 worktree closeout. Q7 keep both process and code views.

Matching rule: the variant has a section or sentence that addresses the item (grep or section cite). Violations of an item are scored under IC and the qual tables, not here.

| Req | A | B | C |
|---|---|---|---|
| K1 | yes (Coordinator: "pass `--repo IronbellyOrg/IronClaude` on every `gh` call") | yes (Coordinator item 4, G-base) | yes (Coordinator item 1) |
| K2 | yes (D11 asks before any #550 write) | yes (#550 row cites the constraint; but see X-009) | yes ("No GitHub changes authorized"; but see X-008) |
| K3 | yes (authority labels, "Agent pick") | yes ("Pick is the agents' suggestion only") | yes ("None is decided") |
| K4 | yes (Claim rule, 3 preconditions, verify block, Do not touch) | yes (items 1 to 8) | yes (items 1 to 7) |
| K5 | yes (Gates intro, D8) | yes (RC4, "never wait on 487") | yes (Parent shape, risk 2) |
| K6 | yes (Already done, 18 rows) | yes (14 rows) | yes (17 rows) |
| SC1 | yes (Full template, ordered table, 5 sub-issue link mentions) | yes (sub-issue API, 3 mentions) | yes (Full, ordered table, 2 link mentions) |
| SC2 | yes (G-A plus per-sub-issue table) | yes (G1 to G10 table) | yes (G1 to G8 plus checkpoints) |
| SC3 | yes (Disposition, Dropped) | yes | yes |
| SC4 | yes (3 draft comments) | yes (comment column) | yes (comment column) |
| Q1 | yes (D1) | yes (Parent shape) | yes (Parent shape) |
| Q2 | yes (D8) | yes (D6) | yes (#487 row) |
| Q3 | yes (D1, D11) | yes (D8, D9) | yes (#549, #520, #550 rows) |
| Q4 | yes ("Decision-only steps are NOT sub-issues", 12 rows) | yes (D11, 11 rows) | yes (12 rows, 6 cards; placement rule only implied) |
| Q5 | yes (Gates, two kinds) | yes | yes |
| Q6 | yes (RP-12, RP-3 list) | yes (S1, D10) | yes (S01, S11) |
| Q7 | yes (process close rule in RP-12, code gates in RP-4 to RP-10) | yes ("feature, not process") | yes (header "Domain: process", S05 code work) |

Counts: A 17/17, B 17/17, C 17/17. RC: A 1.000, B 1.000, C 1.000.

### IC: internal consistency

Intra-variant contradictions (diff-analysis X rows marked intra, plus my own scan). Scorable claims are counted as rows of the substantive tables plus numbered or bulleted rules.

| Variant | Contradictions | Count | Scorable claims | IC |
|---|---|---|---|---|
| A | X-003 (card D1 decides which issue is the parent but lives in the parent's first comment); X-005 (closes #549 while D11-b keeps #550 under it and close rule needs RP-2 closed); X-010 (#890 "linked from #550" vs "On #550: none"); own scan: RP-3 "Depends on cards D2, D3, D4" vs its scope and card table needing D6, D9, D10 | 4 | 110 (9 disposition, 12 sub-issues, 12 gates, 18 done, 13 dropped, 11 cards, 15 coordinator, 13 risks, 7 parent shape) | 1 - 4/110 = 0.9636 |
| B | X-002 ("Decision: create a NEW parent" vs "every decision stays OPEN"); X-003 (cards D6, D11 "Blocks: Parent creation" but cards live in the parent); X-025 (title "ten sub-issues", table has 11); own scan: ordering rule says S1 to S3 are "decision-free" but S2 depends on D7 and S3 on D3, D9 | 4 | 117 (9, 5 root causes, 6, 11, 14, 14, 16, 12, 17, 13) | 1 - 4/117 = 0.9658 |
| C | X-007 (S11 creates a unification worktree vs card D6 "one worktree per sub-issue"); X-013 ("one child at a time" vs item 7 parallel S04, S08 with S03); X-015 (close rule item 4 needs #550 designs "re-tested", S08 says "no re-test yet", no other child does it); X-016 (#549 close rule "cannot rule a feature parent" vs close rule item 4 requires it); X-024 (owner acceptance vs override not separated); own scan: close rule says "S01-S11" but the table has S06b (count) | 6 | 99 (8, 8, 12, 13, 17, 14, 8, 7, 12) | 1 - 6/99 = 0.9394 |

Not counted as intra: X-014 (B skipping rows, a conflict with the seed, not with B), X-017 (C's wrong card id, counted in DC), X-006 (A, conflict with the claim tool, not with A).

### SR: specificity ratio (line sample)

Sample = every non-blank, non-heading, non-table-separator line of each variant. Concrete = line has an issue/PR number, a backticked token, or a digit and no vague word. Vague = line has one of: appropriate, as needed, properly, adequate, should consider, might, various, etc., best practice, where possible, if needed, roughly, several, typically, generally, likely, perhaps, could, "if the subcommand exists", "where the coordinator can".

| Variant | Lines | Concrete | Vague | SR |
|---|---|---|---|---|
| A | 175 | 142 | 0 | 142/142 = 1.0000 |
| B | 152 | 129 | 2 (both "could" inside a quoted source sentence, kept as vague by the rule) | 129/131 = 0.9847 |
| C | 131 | 114 | 5 ("where the coordinator can run two workers", "if the subcommand exists", 3 x "could") | 114/119 = 0.9580 |

### DC: dependency completeness (internal ids)

References counted by grep: card ids (Dn), sub-issue ids, gate ids. Mentions include definition cells, so all ratios are a little flattering. Evidence keys that point into the six reports are external and excluded.

| Variant | Mentions | Unresolved | Detail | DC |
|---|---|---|---|---|
| A | 295 (125 D, 128 RP, 42 gate) + 4 | 4 | "L1 to L6" (no definition), "Relevant files and links E" (a section A never defines), "parent's settled table" x2 (A's parent body list has no settled table). All 11 cards, RP-1 to RP-12, G-A, G-Q1, G-Q2, Gate P, Gate C resolve | 295/299 = 0.9866 |
| B | 259 (68 D, 141 S, ~50 G/Q; Q4, Q6, Q7, Q8 hits are source-report question ids and excluded) | 0 | All D1 to D12, S1 to S11, G1 to G8 and G10, G-base, G-contract, Q1 to Q3 resolve (no G9 exists and none is referenced) | 259/259 = 1.0000 |
| C | 156 (25 D, 117 S, 13 G, +1 prose ref) | 5 | "card D1" for the harness question x2 (S08 row, #550 comment; D1 is the finding model), "D1 (headless answer)" in S10, "S1 (44 defects)" (no S1 child), "rule 3 of the shared constraints" (no such list). X-017 and X-018 are the same family | 151/156 = 0.9679 |

### SC: section coverage (H2 count, grep)

A 10 (How to read, Parent shape, Disposition, Sub-issues, Gates, Already done, Dropped, Open owner decisions, Coordinator instructions, Risks). B 10 (Root causes instead of How to read). C 9 (no framing section). Max = 10.
SC: A 1.000, B 1.000, C 0.900.

### Quant table

| Metric (weight) | A | B | C |
|---|---|---|---|
| RC (0.30) | 1.0000 | 1.0000 | 1.0000 |
| IC (0.25) | 0.9636 | 0.9658 | 0.9394 |
| SR (0.15) | 1.0000 | 0.9847 | 0.9580 |
| DC (0.15) | 0.9866 | 1.0000 | 0.9679 |
| SC (0.15) | 1.0000 | 1.0000 | 0.9000 |
| **quant_score** | **0.9889** | **0.9892** | **0.9587** |

Note: the quant layer is nearly flat for A and B. RC is saturated (all three address every item), so the real differences sit in the qual layer.

## PART 2: Qualitative layer, pass 1 (A, then B, then C)

Verdicts are MET (1) or NOT MET (0). Evidence is a quote or section cite from the variant, or the diff-analysis row that was verified against HEAD.

### Completeness

| Criterion | A | B | C |
|---|---|---|---|
| 1 All explicit requirements | MET: RC 17/17, every seed item has a section (table above) | MET: RC 17/17 | MET: RC 17/17 (Q4 placement only implied) |
| 2 Edge cases and failure scenarios | MET: Risks 1 to 13; "A G-A failure on clean integration ... blocks the claim" | MET: R1 "G-base is red at HEAD ... S1 runs it first"; G1 "if red: stop" | MET: Risk 7 "S11's checklist ... stops on any unknown"; coordinator item 3 "A failing gate ... stops the claim" |
| 3 Dependencies and prerequisites | MET: "Depends on" column plus 3 numbered preconditions | MET: "Depends on (rows + open cards)" column, coordinator item 3 | MET: "Depends on" column, coordinator item 1 |
| 4 Success and completion criteria | MET: close rule (a) to (c) in Parent shape | MET: three-part parent close rule | MET: close rule items 1 to 5 (item 4 cannot be met, see Correctness 4, but it is defined) |
| 5 Out of scope stated | MET: "Not a sub-issue, on purpose: PR review as a future caller"; parent "Out of scope (file separately)"; Do not touch list | MET: "Not scheduled and not in the parent: PR review module, `lint_cmd` and `estimate_cmd`, the Decide module" | MET (weak): "The entire #487 automation framework is not a parent-close requirement ... stays a separate track"; "No other issue is touched" |
| Subtotal | 5 | 5 | 5 |

### Correctness

| Criterion | A | B | C |
|---|---|---|---|
| 1 No factual errors | MET: no verified error in diff-analysis; unknowns tagged (`/sc:issue --claim <N>` "UNVERIFIED") | NOT MET: X-011 (`--repo` is not a flag of `/sc:issue`), X-012 (`/sc:issue --create` is the wrong route per issue 921 lines 945, 996), X-004 (#549 comment count wrong) | NOT MET: X-018 (`uv run superclaude review panel lint --help` does not exist at HEAD; `panel_lint.py` is in `cli/reflect/`), X-026 (AC2 escalation attributed to PRs #484, #582, reports cite none) |
| 2 Feasible within stated constraints | MET: #550 write gated by D11; gates are real test files | NOT MET: step 6 posts comments on #877, #733, #734, #878 with no card (X-009), breaking "writes only to 549, 520, 487, new issues"; `--create` route not usable | NOT MET: rewrites #550 and drafts comments on #550, #890, #489, #877 (X-008); G5 command fails; close rule item 4 unreachable (X-015) |
| 3 Terminology consistent | MET: RP-n, G-A, G-Q, card Dn, labels Agent pick / Owner answer used the same way throughout; four "ledger" meanings split in RP-1 | MET: S-ids, G-ids, Q-ids, Dn used consistently | NOT MET: "quality checkpoint" is used for plan, doc and inventory reviews that are not evals; "S1" (ground truth) clashes with child "S01"; "gate" and "checkpoint" mixed |
| 4 No internal contradictions | NOT MET: 4 (X-003, X-005, X-010, RP-3 dependency list) | NOT MET: 4 (X-002, X-003, X-025, "decision-free" S2/S3) | NOT MET: 6 (X-007, X-013, X-015, X-016, X-024, S06b count) |
| 5 Claims supported | MET: each row cites IR/CC keys, file:line, PR numbers | MET: evidence column and RC1 to RC5 table | MET: bracket cites such as [E2 §3 item 8], [E1 §2 AC4 row] |
| Subtotal | 4 | 2 | 1 |

### Structure

| Criterion | A | B | C |
|---|---|---|---|
| 1 Logical ordering | MET: facts, #550 inventory, plan, baseline gate, model, callers (spec-panel, reflect, workflow), cross-caller check, re-test, closeout; order rationale stated | MET: baseline, policy, inventory, model, folds, stoprule, reflect, workflow, flip, docs (docs last is debatable, X-021, but no prerequisite is violated) | MET: snapshot, plan, model, docs, reflect, workflow, spec-panel (S06b), policy, inventory, data, spec refresh, closeout; each "Depends on" points backward |
| 2 Consistent hierarchy | MET: H2 sections, H3 only under Gates | MET: H2 sections, H3 only under Gates | MET: flat H2 with bold run-in labels, no orphans |
| 3 Separation of concerns | MET: deterministic gates and quality evals in separate sub-sections; cards apart from sub-issues; coordinator apart from risks | MET: G-base, G-contract, gate table and Q table separated | NOT MET: "Evidence register" and "Maintainability boundary" sit inside Parent shape; deterministic and quality gates share one gate section with quality in one paragraph; two owner questions kept outside the card set (S-008) |
| 4 Navigation aids | MET: evidence-key list, "section Gates" and card ids as cross-references | MET: evidence key paragraph, ids cross-referenced across tables | MET: Evidence register E1 to E6 and T, bracket cross-references |
| 5 Artifact-type conventions | MET: front matter, the nine shared sections, 921 labels | MET: front matter, nine shared sections plus Root causes | MET: nine shared sections, cards with question, options, pick, blocks |
| Subtotal | 5 | 5 | 4 |

### Clarity

| Criterion | A | B | C |
|---|---|---|---|
| 1 Unambiguous language | MET: 0 vague lines of 175 | MET: 2 hits, both "could" inside a quoted source sentence ("n=6 runs could not separate"); no hedges in instructions | NOT MET: "where the coordinator can run two workers" (item 7), "if the subcommand exists" (G5), "could run in parallel" in the order rationale |
| 2 Concrete rather than abstract | MET: exact `uv run pytest` and `make` commands, `gh`/`git` verify block with expected output | MET: G-base commands, `grep -c "def test_"` at least 38, gate table with commands | MET: G1 to G8 give commands; scope cells name items absorbed |
| 3 Section purpose clear | MET: "How to read this spec" and one-line order rationale | MET: "Ordering rule", "Deterministic gates (these never wait on 487)" | MET: "Every comment is a draft", "Cards D1 to D6 are written for ..." |
| 4 Terms defined on first use | NOT MET: `OQ-7`, `C520-1`, `AC1b` used with no expansion (RP-3, RP-5); "L1 to L6" undefined, although coined terms (RP-n, G-A, UNVERIFIED, INFERRED) are defined | NOT MET: `K3, OQ-7, C520-1` in card D1 with no expansion; `AC`, `wonsol`, `Fable/Tier 0` unexplained (MDE is expanded) | NOT MET: `OQ-7`, `C520-1`, `AC`, `wonsol` unexplained; "S1 (44 defects, 20 blocking)" has no definition |
| 5 Actionable next steps | MET: cards with an answer order ("only D1 and D11 are needed to start"), claim rule | MET: "Suggested order to ask", coordinator items 1 to 9 | MET: coordinator items 1 to 7, cards with picks (no asking order) |
| Subtotal | 4 | 4 | 3 |

### Risk Coverage

| Criterion | A | B | C |
|---|---|---|---|
| 1 At least 3 risks with probability and impact | NOT MET: 13 risks, format "risk, trigger, mitigation, evidence"; no probability or impact | NOT MET: 13 risks with evidence and mitigation columns; no probability or impact | NOT MET: 12 risks with exposure, trigger, mitigation; no probability or impact |
| 2 Mitigation for each risk | MET: every one of the 13 has a mitigation line (risk 12: "coordinator asks once") | MET: mitigation column filled for R1 to R13 | MET: every one of 12 has a mitigation |
| 3 Failure modes and recovery | MET: "A sub-issue that closes without that comment is reopened"; G-A failure blocks claim and goes to the owner | MET: "Gate failure means the sub-issue stays open"; R12 fallback to D9-b | MET: "A failing gate ... stops the claim: report it and ask the owner"; S10 escalates if the spec branch is unreachable |
| 4 External dependencies failing | MET: open PRs #953, #969, #951 (risk 7); model failover (risk 5); #487 gate (risk 10) | MET: R7 failover, R11 open PRs, R12 GitHub API unverified, R10 headless rule | MET: risk 3 failover, risk 2 #487, risk 6 spec on a branch, risk 8 moving data |
| 5 Monitoring or validation | MET: G-A re-run on fresh integration at each claim; INVALID rule for served model | MET: G-base at claim and at close; Q1 INVALID on substitution | MET: "Run the prior child's final gate command yourself"; per-child preflight |
| Subtotal | 4 | 4 | 4 |

### Invariant and Edge Case Coverage

Domain reading: empty sets (no proven designs), card answered "do nothing", ordering guards, numbering and count consistency, write-scope boundaries.

| Criterion | A | B | C |
|---|---|---|---|
| 1 Collection boundaries (empty, single, max) | MET: Gate C "`git log origin/integration..origin/ironbelly/shadow-runs` is empty, or each listed commit has a written reason"; RP-7 "closed as moved" when D5-b | MET: S11 "NOT created now ... only if at least one design is proven"; G3 "S11 created or 'none proven' stated" | MET: close rule 4 "or its inventory proves none qualify" |
| 2 State interactions across component boundaries | MET: precondition 1 "Every card ... answered" plus precondition 2 "RP-(n-1) is closed, and its last comment carries its gate output" | MET: item 2 "If the next row is blocked only by an open card, stop and ask"; conditional S9 and S11 states | MET: item 1 "If a decision card the child needs is unanswered, ... stop" |
| 3 Guard gaps (ordering guards, write-scope boundaries, unverified assumptions) | MET: D11 guards the only #550 write; "Never claim RP-(n+1) while RP-n is open"; `panel_lint` command and G-A green flagged UNVERIFIED | NOT MET: guards #550 only (D9) but plans comments on 4 other issues (X-009); "a later row may be taken" breaks the fixed order (X-014) | NOT MET: no guard for writes to #550, #890, #489, #877 (X-008); parallel exception breaks one-at-a-time (X-013) |
| 4 Count divergence and numbering | MET: "38 test functions ... the old '36' is dropped"; 12 rows and "RP-1 to RP-12" agree; 11 cards and "D1 to D11" agree | NOT MET: title "ten sub-issues" vs 11 rows (X-025); gate ids skip G9; though "at least 38" and "37 before #889" are handled | NOT MET: close rule "S01-S11" vs 12 rows with S06b; "S1" vs "S01" clash; though "38 today, 37 before #889" is handled |
| 5 Interaction effects of combined features | MET: risk 10 (#487 formats vs RP-5), D5-c would reject five `reflect-*` templates, risk 7 open PRs move the gate surface | MET: R9 tier edit breaks golden hashes, R10 headless rule also stops reflect runs, D7-b | MET: risk 9 reviewer cap 3 vs 7-wide designs, risk 8 moving baselines |
| Subtotal | 5 | 3 | 3 |

Edge case floor check (needs at least 1/5): A 5, B 3, C 3. All eligible.

### Qual summary

| Dimension | A | B | C |
|---|---|---|---|
| Completeness | 5 | 5 | 5 |
| Correctness | 4 | 2 | 1 |
| Structure | 5 | 5 | 4 |
| Clarity | 4 | 4 | 3 |
| Risk Coverage | 4 | 4 | 4 |
| Invariant and Edge Case | 5 | 3 | 3 |
| **Total met / 30** | **27** | **23** | **20** |
| **qual_score** | **0.9000** | **0.7667** | **0.6667** |

### Pass 1 result

| | quant_score | qual_score |
|---|---|---|
| A | 0.9889 | 0.9000 |
| B | 0.9892 | 0.7667 |
| C | 0.9587 | 0.6667 |

Combined (0.5 each, pass 1 only, before the reverse-order pass): A 0.9445, B 0.8779, C 0.8127.
Not done here: pass 2 (order C, B, A) and the reconciliation of disagreeing criteria.
