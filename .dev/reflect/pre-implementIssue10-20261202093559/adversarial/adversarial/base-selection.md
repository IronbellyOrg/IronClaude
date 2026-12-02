# Base Selection

Reduced scoring, stated plainly: the full 30-criterion rubric with dual-pass position-bias checks and the five-metric quantitative layer were not run. The cards are findings lists, not alternative documents, so the document metrics (section coverage, specificity ratio, dependency completeness) do not apply. The orchestrator used two numbers it could compute exactly: the share of the 17 scored debate points (S-001, C-001 to C-006, X-001, X-002, U-001 to U-008) each variant won (50%) and the Wave 3C calibrated confidence of its card (50%). Position-bias mitigation: each of the three advocates ranked all variants, so each variant was judged from three positions.

## Scoring (50% / 50%)

| Variant | Points won (of 17) | Share | Calibrated C | Combined |
|---|---|---|---|---|
| V1 (analyzer, sonnet) | 6 (C-001, C-003, C-004, X-001, X-002, U-007) | 0.3529 | 0.69 | 0.5215 |
| V2 (qa, haiku) | 2 (C-006, U-006) | 0.1176 | 0.64 | 0.3788 |
| V3 (refactorer, opus) | 9 (S-001, C-002, C-005, U-001, U-002, U-003, U-004, U-005, U-008) | 0.5294 | 0.75 | 0.6397 |

Margin: 11.82 percentage points over V1, above the 5% tiebreaker threshold, so no tiebreaker applied.

## Edge-case floor

Not applicable (no document invariants to score); no variant is excluded.

## Selected Base: Variant 3 (reviewer 3, refactorer, opus)

- Rationale: highest calibrated confidence (0.75), most debate points won (9 of 17), the only variant with a fix for leg C that works on today's code, and the only one that found the diff-check contradiction (U-001) and the missing `--repo` (U-002).
- Strengths to preserve: F1 (leg C), F2 (template), F3 (diff check), F4 (`--repo`), F5 and F6 (leg A and B placeholders and environment), F8 (artifacts path), F9 and F10 notes.
- Strengths to incorporate from non-base variants: V1 F2's `template_sha256` equality assertion (C-001); V1 F3's Blocking grade for leg D (X-001) and per-parser wording (C-003); V1 F5's `Depends on: Task 3` for Task 4 (C-004, X-002); V1 F6 and F7 notes (U-007); V2 F3's coverage-matrix omission warning, worded as invalid tracking not absent rows (C-006, U-006).
