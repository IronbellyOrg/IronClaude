
## Position-Bias Mitigation

Both passes returned all 30 stable ids for both candidates. They agreed on 56 of 60 candidate-criterion verdicts (30 criteria for each of 2 candidates). The four disagreements were re-evaluated by the orchestrator with both passes' evidence side by side (rows in `scoring-record.json`, `reconciliation`):

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| RISK-4 | A | MET | NOT MET | DISAGREE | MET (R1-4 covers the failed and pending backup states; pass 2 overlooked it) |
| COMP-5 | B | MET | NOT MET | DISAGREE | MET (notes_from_reviewer states what was not verified; the same kind of statement was MET for A in both passes) |
| STR-5 | B | NOT MET | MET | DISAGREE | MET (all required keys present; the extra key is additive) |
| CLR-1 | B | NOT MET | MET | DISAGREE | MET (every fix is one concrete edit; the hedges qualify a risk the card marks unmeasured) |

Disagreements re-evaluated: 4
Final verdicts changed: 4 (each final verdict differs from exactly one pass)

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| A (variant-1-original) | 0.490625 | 0.45 (27/30) | **0.940625** | 6 points won |
| B (variant-2-original) | 0.5 | 0.466667 (28/30) | **0.966667** | 2 points won |

**Margin**: 0.026 (2.6%, below the 5% threshold)
**Tiebreaker applied**: Yes, level 1 (debate performance).

Level 1: points won in the Step 2 scoring matrix (`rounds/scoring-matrix.md`). Variant A won C-002, C-007, C-009, C-010, X-003 and X-004 (6). Variant B won S-004 and C-005 (2). The other points were agreed by both advocates or went to neither. 6 of 22 against 2 of 22 is a gap of 18 percentage points, well above 5%, so level 2 is not needed. Both candidates are eligible (invariant subtotal 4/5 and 5/5).

## Selected Base: Variant A (variant-1-original, reviewer 1, analyzer, haiku class)

### Selection Rationale

The combined scores are within 5% (0.940625 against 0.966667), and the protocol's first tiebreaker is debate performance. Variant A won three times as many contested points as Variant B (6 against 2): the repair that obeys the plan gate for the task order (C-002, X-004), the per-slice reading of the slice gate (C-007), the retry-diff acceptance case (C-009) and the `--limits` interface (C-010, X-003). Variant A also found the one finding both advocates called the most valuable in either card: `superclaude evidence check` has no way to run on files that are written but not staged (R1-1). Variant B's higher raw score comes from a fuller coverage_audit and one more top-level section, not from better-held positions.

### Strengths to Preserve from Base
1. R1-1: the check command has only `--staged` and `--range`, while Tasks 12 and 13 need it on unstaged files (Blocking(Decision)).
2. R1-3: producers before the guard, and a repair that renumbers instead of adding a forward dependency.
3. R1-8 and C-007: slice checks mapped to task groups, with no one-commit-per-task rule.
4. R1-10 and R1-11: the retry-diff fixture and the `--limits` interface.
5. Its candour about evidence: R1-7 says the existing listing code probably works and only the test is missing; F3 does not claim which helper copy this executor loads.

### Strengths to Incorporate from Non-Base Variants
1. From Variant B, R2-11: Task 9 omits the design rule that an absent or directory path is skipped and that the refusal detail is capped at `LIST_CAP`; add both with two tests (Blocking(Missing), agreed by both advocates).
2. From Variant B, R2-5: the reader rule "returns `unavailable`, never `pass`" for lost raw bytes, next to Variant A's four backup-state checks.
3. From Variant B, R2-12: tests of the policy lookup order (sentinel copies, an empty home folder) and of the `E-EVIDENCE-POLICY-MISSING` stop (Medium).
4. From Variant B, R2-9: a stop rule when the branch-history range check refuses an earlier commit of this branch (Medium, conditional).
5. From Variant B, the grade discipline: Medium for the three conditional or test-only points (history, policy tests, CR wording) instead of Blocking.
6. From Variant B, the coverage_audit leads (E-EVIDENCE-CONFLICT code, HOOK_CLASSES, one line per problem, test file names, the vacuous disposable-name clause) as Notes.
7. From Variant B, R2-1: the Task 1 fix that the script derives and prints every limit and Task 2 copies them into the module table.
