# Base Selection (second reflect run)

Reduced scoring, stated plainly: as in the first run, the full rubric and dual-pass checks were not run; the orchestrator used the share of non-tied scored debate points won (50%) and the Wave 3C calibrated confidence of each card (50%). Position bias is mitigated by three advocates ranking all variants.

| Variant | Points won (of 12 non-tied) | Share | Calibrated C | Combined |
|---|---|---|---|---|
| V1 (analyzer, sonnet) | 3 (C-004, U-001, U-002) | 0.2500 | 0.72 | 0.4850 |
| V2 (qa, haiku) | 2 (C-003, C-006) | 0.1667 | 0.68 | 0.4233 |
| V3 (refactorer, opus) | 7 (S-001, C-002, C-005, X-001, X-002, U-003, U-004) | 0.5833 | 0.75 | 0.6667 |

Margin over V1: 18.17 percentage points; no tiebreaker.

## Selected Base: Variant 3 (reviewer 3, refactorer, opus)

- Rationale: highest calibrated confidence (0.75), most points won (7 of 12), and the only card with the diff-stat finding, the strict-xfail concern and the untracked-files note.
- Strengths to preserve: V3 F1 (diff-stat check), F2 (cluster inputs), F3 (leg B marker), F4, F5.
- Strengths to incorporate: V2 F1 (`-q` hides skip reasons; add `-rs`) regraded Medium; V2 F2 (matrix) as Medium; V1 F3 (leg E invocation line not pinned) and F4 (leg A alone) as Notes. V1 F1 and F2 merge into V3 F2 and F3 (same defects).
