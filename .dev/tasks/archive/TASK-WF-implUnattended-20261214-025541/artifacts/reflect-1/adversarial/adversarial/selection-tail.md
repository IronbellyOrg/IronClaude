
## Combined Scoring and Tiebreaker

The scores are in the validated block above (quantitative 1.00 for both; qualitative 29/30 for Variant A and 27/30 for Variant B; combined 0.9833 for A and 0.9500 for B). Both variants are eligible (invariant subtotal 5/5 each; floor not suspended).

**Margin**: 3.33% (below the 5% threshold): the tiebreaker applies.
**Tiebreaker applied**: Yes, level 1 (debate performance): points won in the Step 2 scoring matrix, Variant B 10 and Variant A 6 (4 points shared or agreed are not counted); 62.5% against 37.5% of decided points, not within 5%, so level 2 is not reached. Evidence: `debate-transcript.md`, Scoring Matrix.

## Selected Base: Variant B (variant-2-original: reviewer 2, opus class, qa lens)

### Selection Rationale

By the protocol's own rule the base follows the tiebreaker when the combined scores are within 5%. Variant B won more of the debated points: its graded tiers (Blocking, Medium, Note) follow the severity rule, it carries the only audit of the spec body against the coverage matrix (14 `matrix_gaps`), and it alone found the missing input for the blocked explanation text (R2-F2), the index.lock input gap (R2-F4) and the missing grammar-example test (R2-F5). Variant A scored higher on the qualitative rubric (29 against 27) because Variant B's findings use undefined internal codes (CLR-4), leave some recommendations open-ended (CLR-1) and exceed the brief's claim-length convention in R2-F2 (STR-5). Variant A alone found the mirror-ordering failure (R1-3) and the resume-versus-guard conflict (R1-4), and Variant B conceded both in the debate; those and the wider consequences found in Rounds 1 and 2 are incorporated into the base by the refactoring plan.

### Strengths to Preserve from Base
1. Three-tier grading by consequence, with a named reason for each Blocking finding (R2-F1, R2-F2).
2. The coverage audit: `matrix_gaps` mapping every spec span the matrix lacks to the task that covers it or to a finding.
3. Explicit `scope_checked` ranges and `unverified_items` that say what was not read.

### Strengths to Incorporate from Non-Base Variants
1. From Variant A: R1-3 (plugin copies refreshed after the tests that need them), widened by Variant B in Round 2 to Tasks 7 to 10 and by the invariant probe (INV-023); and R1-4 (the resume `Command:` line versus brief guard case 1), with the five-edit repair settled in Round 2.
2. From Variant A: the grade of R1-1 as Blocking, merged with R2-F3, strengthened by the invariant probe (INV-008: `tasks_total` is wrong on every early exit, not only before the ledger exists).
3. From the debate: the SKILL.md line budget (cap 230 against 221 lines) as a Medium finding with the on-demand-ref allocation, and the asking-the-coordinator note.
4. From the invariant probe (not in either card): INV-001 (the gate's `check --spec` re-reads cited evidence files, so a resume or finished-plan re-run after the build fails the gate), INV-021 (`argument-hint` must end with `[--commit-tasks]`), INV-022 (new halt/Ruling lines need entries in the severity-static `_ALLOW` classification).
