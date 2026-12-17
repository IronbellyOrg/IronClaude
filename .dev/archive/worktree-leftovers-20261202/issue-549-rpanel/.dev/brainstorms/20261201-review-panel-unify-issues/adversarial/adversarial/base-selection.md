# Base Selection Report

Detail with every Claim-Evidence-Verdict row: `scoring-pass1.md` (quantitative layer and qualitative pass 1, order A, B, C) and `scoring-pass2.md` (qualitative pass 2, order C, B, A). Variants were scored as written, before the advocates' concessions.

## Quantitative Scoring (50% weight)

Source requirements: the seed brief's constraints, success criteria and seven open questions (17 items; pass 1 note: the seed has no literal "Output must decide" heading, so the open questions stood in for it).

| Metric | Weight | Variant A (opus:scribe) | Variant B (sonnet:analyzer) | Variant C (haiku:architect) |
|--------|--------|-------------------|-------------------|-----|
| requirement_coverage | 0.30 | 1.0000 (17/17) | 1.0000 (17/17) | 1.0000 (17/17) |
| internal_consistency | 0.25 | 0.9636 | 0.9658 | 0.9394 |
| specificity_ratio | 0.15 | 1.0000 | 0.9847 | 0.9580 |
| dependency_completeness | 0.15 | 0.9866 | 1.0000 | 0.9679 |
| section_coverage | 0.15 | 1.0000 | 1.0000 | 0.9000 |
| **quant_score** | | **0.9889** | **0.9892** | **0.9587** |

The quantitative layer barely separates A from B (pass 1 note).

## Qualitative Scoring (50% weight): Additive Binary Rubric

Final verdicts after position-bias resolution (below).

| Dimension | Variant A | Variant B | Variant C |
|-----------|-----------|-----------|-----------|
| Completeness | 5/5 | 5/5 | 5/5 |
| Correctness | 4/5 | 2/5 | 1/5 |
| Structure | 5/5 | 5/5 | 4/5 |
| Clarity | 4/5 | 4/5 | 3/5 |
| Risk Coverage | 4/5 | 4/5 | 4/5 |
| Invariant and Edge Case Coverage | 4/5 | 3/5 | 2/5 |
| **qual_score** | **26/30 = 0.867** | **23/30 = 0.767** | **19/30 = 0.633** |

Main NOT MET reasons. A: one intra-variant contradiction cluster (X-003, X-005, X-010), terms `OQ-7`, `C520-1`, `AC1b` not glossed, risks carry no probability or impact, an off-by-one in when #549 closes ("RP-1 to RP-11" while its items move to RP-12). B: `--repo` flag on `/sc:issue --claim` does not exist (X-011), comments on #877, #733, #734, #878 outside the write limit (X-009), "Decision:" on an agent pick (X-002), "ten sub-issues" against eleven rows (X-025). C: gate G5 runs a `superclaude review panel lint` command that does not exist (X-018), rewrites and comments on #550, #890, #489, #877 (X-008), parallel children against one-at-a-time (X-013), a close rule no child can satisfy (X-015).

### Edge Case Floor Check

Floor is 1/5 on Invariant and Edge Case Coverage. A 4/5, B 3/5, C 2/5: all eligible.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Structure 3, separation of concerns | C | NOT MET | MET | DISAGREE | NOT MET: the evidence register and the maintainability boundary sit inside "Parent shape", and two owner questions are kept outside the card set (S-008) |
| Invariant 2, state interactions across boundaries | C | MET | NOT MET | DISAGREE | NOT MET: close rule item 1 makes S01 to S11 mandatory while card D2 option d can drop the panel path S05 builds; no deferral rule |
| Invariant 4, count and numbering consistency | A | MET | NOT MET | DISAGREE | NOT MET: A closes #549 "after the parent and RP-1 to RP-11 exist" while its own comment moves #549's AC4 research half, AC5, AC6 and AC8 to RP-12 |

Disagreements re-evaluated: 3 (of 90 criterion-variant pairs). Final verdicts changed from pass 1: 2 (C invariant 2, A invariant 4). Re-evaluation by the debate orchestrator with both passes' evidence and the variant text.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| A (opus:scribe) | 0.4944 | 0.4333 | **0.9278** | 36 diff points won |
| B (sonnet:analyzer) | 0.4946 | 0.3833 | **0.8779** | 19 diff points won |
| C (haiku:architect) | 0.4794 | 0.3167 | **0.7960** | 4 diff points won |

**Margin**: A over B 0.0499 (4.99%, below the 5% threshold).
**Tiebreaker applied**: Yes, level 1 (debate performance): A won 36 diff points, B 19 (majority winners in `convergence-tally.md`; 10 points went to NONE, 12 shared-assumption points to an agreed response).

## Selected Base: Variant A (opus:scribe)

### Selection Rationale
A has the highest qualitative score in both passes (27 and 26 of 30), the most diff points won, and the only write plan that stayed inside the owner's write limit as written (X-008, X-009). Its plan sub-issue with Gate P is the only form that carries the per-contract decisions and the OQ-7 owner the reports require (X-022, U-006). Its close rule can be met apart from the #550 deadlock found in Round 2.5 (INV-001, INV-002), which every variant shares.

### Strengths to Preserve from Base
1. Audit conventions: authority labels, evidence keys, UNVERIFIED tags (A "How to read").
2. Separate unification-plan sub-issue with Gate P content (U-006; X-022).
3. Entry-point document and ledger glossary first (X-021, U-004).
4. Strict one-at-a-time order with the claim verification block and recording rule (U-002, U-005, X-013, X-014).
5. Quality evals never block a merge; owner override recorded as an Owner ruling, never a pass (C-023, X-024).
6. Item-by-item mapping comments for #549 and #520; nothing written on #550 (C-010, C-011).

### Strengths to Incorporate from Non-Base Variants
1. From B, S1 and G1: baseline run first, before the plan (U-012, C-020).
2. From B, G-base and G2: gate command set plus the tier-file Fable entries and the golden-hash fixture `tests/review/fixtures/panel-golden-packaged-tiers.json` (U-014, X-019, C-021).
3. From B, Q1: re-grade the 44-defect ledger under the post-#582 rule and fix the bar and minimum detectable effect before any quality run (U-015).
4. From B, S4 to S6: finding model split from the spec-panel folds and from the stoprule commit (C-015), the `grep -rn 'src/superclaude'` check on the port (U-017).
5. From B: no standing unification worktree (C-019, X-006); reflect `panel` engine opt-in with the default flip outside this programme's build (C-029); out-of-scope list (C-031); root-cause table as the parent's "Root causes" section (U-009); new-parent reason from the template (U-010); headless-Claude rule risk to reflect runs (U-016).
6. From C: telemetry format owned by the shared kernel (C-006, X-020, U-019); reviewer cap of 3 risk (U-020); rollback and docs in the close rule (U-022); the bootstrap point that no card may block the parent's own creation (X-003).
7. From the invariant probe: resolutions for INV-001 to INV-005 (see `refactor-plan.md`).
