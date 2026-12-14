# Base Selection Report

Two independent evaluators scored the three variants as written, one in the order A, B, C (`scoring-pass-1.md`) and one in reverse (`scoring-pass-2.md`, position-bias check). Full per-criterion evidence (30 criteria x 3 variants x 2 passes, each with a quote or heading) is in those two files and is not copied here. A = `variant-1-opus-architect.md`, B = `variant-2-sonnet-analyzer.md`, C = `variant-3-haiku-backend.md`.

## Quantitative Scoring (50% weight)

Mean of the two passes (the metrics rest on counts the evaluators made by hand, so they differ slightly; both are shown).

| Metric | Weight | A (opus:architect) | B (sonnet:analyzer) | C (haiku:backend) |
|--------|--------|--------------------|---------------------|-------------------|
| requirement_coverage | 0.30 | 1.000 (7/7 both passes) | 1.000 | 1.000 |
| internal_consistency | 0.25 | 1.000 (0 contradictions both passes) | 0.988 (1: "six-path git add" lists five paths) | 0.979 (2: "unchanged except next:" vs three edits; "never replay without a sha" vs sha-less next: lines) |
| specificity_ratio | 0.15 | 0.914 (P1 0.920, P2 0.907) | 0.911 (0.896, 0.925) | 0.932 (0.943, 0.921) |
| dependency_completeness | 0.15 | 0.939 (0.9375, 0.940) | 0.896 (0.941, 0.850) | 0.862 (0.824, 0.900) |
| section_coverage | 0.15 | 1.000 (12/12) | 1.000 | 1.000 |
| **quant_score** | | **0.978** | **0.968** | **0.964** |

## Qualitative Scoring (50% weight): additive binary rubric, 30 criteria

Position-bias mitigation: 90 verdicts per pass (30 criteria x 3 variants). The two passes agreed on 88 of 90.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Q4 external dependencies and their failure | A | MET (stop `NO_ROLE`, fork check left to pr-submit) | NOT MET (only listed as UNVERIFIED) | DISAGREE | MET: A names one failure behaviour (`NO_ROLE` stops, refuses before any write); B and C name none, so the same standard keeps them NOT MET |
| E3 guard-condition gaps | A | MET (`TAG_EXISTS`, `VERSION_LOW`, `DIRTY_OR_OFF_DEVELOPMENT`) | NOT MET (no version-format check, no empty-entries refusal) | DISAGREE | MET: A has input guards (tag, version-low, dirty tree, off development); the gaps pass 2 names are real and go to the refactor plan (INV-005, INV-007), but the criterion asks for guards, which A has |

Disagreements re-evaluated: 2. Final verdicts changed: 2 in A's favour (pass 2 to MET in both; pass 1 unchanged). Verdicts for B and C were identical in both passes.

### Qualitative summary (final)

| Dimension | A | B | C |
|-----------|---|---|---|
| Completeness | 5/5 | 5/5 | 5/5 |
| Correctness | 5/5 | 4/5 (K4: six-path vs five paths) | 3/5 (K1 wrong cites :978 and :982; K4 two contradictions) |
| Structure | 5/5 | 5/5 | 5/5 |
| Clarity | 5/5 | 3/5 (L1 "Steps 1 and 2" covers release items 7 to 9; L4 keys used before defined) | 4/5 (L4 keys used before defined) |
| Risk coverage | 5/5 | 4/5 (Q4) | 4/5 (Q4) |
| Invariant and edge cases | 4/5 (E1 no empty-changelog or two-prep-PR case) | 5/5 | 4/5 (E4 no version sort) |
| **qual_score** | **29/30 = 0.967** | **26/30 = 0.867** | **25/30 = 0.833** |

### Edge-case floor check
All three meet at least 1 of 5 on the Invariant and Edge Case dimension (A 4, B 5, C 4). All eligible as base.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| A (opus:architect) | 0.489 | 0.483 | **0.972** | not needed |
| B (sonnet:analyzer) | 0.484 | 0.433 | **0.917** | not needed |
| C (haiku:backend) | 0.482 | 0.417 | **0.899** | not needed |

**Margin**: 0.055 between A and B (5.5%, above the 5% tiebreaker threshold; each pass alone gave 5.3% and 2.4%). The quantitative layer is nearly tied, so the ranking comes from the qualitative layer, where A wins on correctness (no wrong cite, no contradiction), clarity (key legend defined up front, prep stop line bounded to "Step 2 items 1 to 6") and risk (named stop behaviour). **Tiebreaker applied**: No.

Caution that the merge must respect: the score judges the documents as written, which is not the same as the debate outcome. After Round 2 all three advocates (A included) moved off prep-as-a-command (A at 55 percent, B 60, C 60 for "no new command, page plus a read-only script"). The base is the better-written document; the converged position comes from the debate record, so the refactor plan rewrites A's prep position.

## Selected Base: Variant A (opus:architect)

### Selection Rationale
Highest combined score in both passes (P1 0.973, P2 0.939; mean 0.972, margin 0.055 over B). Strongest on citation accuracy (its figures matched in spot-checks: closeout 125 and 98 lines, `NEVER_AS_WORKER` at line 979, the 9 H2 headings of the page test), no internal contradiction, a key legend that defines every citation key, and a prep stop line ("Step 2 items 1 to 6") that the invariant probe later showed to be the one safe wording (INV-008).

### Strengths to Preserve from Base
1. The citation-key legend and the exact bounding of prep to Step 2 items 1 to 6 (Phase table, Prep).
2. Step 1 of the walk-through: the owner or a coordinator creates the prep worktree with an agent; the session never makes its own (repo rule; accepted by B and C).
3. The refusal that no phase reads another phase's memory; three copies of the readiness rule accepted with a reverse trigger (X-006).
4. "Deliberately left out" with reversal triggers and the reasons B (nesting hides two never-as-worker commands behind a third, `WORKER-CONTRACT.md` line 22) rests on.

### Strengths to Incorporate from Non-Base Variants
1. From B: placement (page plus repo script, no command), counted owner cost (6 slash lines and 9 other acts; U-002), the 6.1.0 counter-example that ends the heading rule (U-003), `release_pending` refusal (U-004), repo-script precedent `scripts/merged_pr_log.py` with its own test folder (U-012), the cost counts for command versus no command (Round 2).
2. From C: the pin from prep to testing (`--commit <40-hex>`), found by reading the merged PR after the merge (U-001, A-005); the failure case "development moves while the prep PR waits" with its cure (U-007); the exact refusal wording for `version_not_ready` (R2-C New evidence 3); the "no entry lost" leg; the fixed last output line of every script call (S-003, INV-023); `--repo` taken from `origin`; Python 3.10 standard library only (INV-022).
3. From the invariant probe: INV-001, 004, 005, 007, 014, 015, 016 as script rules; INV-008 and INV-020 as plan items RP-13 and RP-14.
