
## Margin and tiebreaker analysis

- Ranking (from the authoritative block): variant-3-opus-qa first, variant-1-opus-architect second, variant-2-sonnet-analyzer third, variant-4-sonnet-architect fourth. All four pass the invariant floor (each has at least 1/5 on Invariant and Edge Case Coverage); the floor is not suspended.
- Margin between first and second: 6.56 points of combined score (0.0656), which is above the 5% threshold. Tiebreaker applied: No. As a cross-check only, the debate winner tally (`rounds/scoring-matrix.md`, "Winner tally") also puts variant 3 first (29 points won, against 26 for variant 2, 22 for variant 1 and 18 for variant 4).
- Quantitative scores are within 2.3 points of one another across all four candidates; the margin comes almost entirely from the qualitative layer (variant 3 meets 29 of 30 criteria, the others 25, 25 and 21).

## Selected Base: Variant 3 (opus:qa, `variant-3-opus-qa`)

### Selection Rationale

1. It is the only paper that meets all five Correctness criteria after reconciliation. Variant 1 lost CORR-5 on re-evaluation because two of its rebuttal claims are contradicted by the lines it cites, and diff-analysis X-001 and X-003 show variant 1 wrong on the freeze rule and on `check-dir`. Variant 4 lost CORR-3 and CORR-5 (X-004 and X-010 show wrong or misread citations). Variant 2 was clean on facts but is weaker on definitions (CLR-4).
2. It is the paper that found the one real defect in the plain YES rule: the parse-time `--force` refusal (`E-NO-RULING`) has no defined `blocked_question`, so a `blocked` record would be empty (invalid) or invented (diff-analysis X-009, U-007). It also separates a tokenizer failure from a recognised refusal (U-008).
3. It argued the assigned NO side honestly and then said plainly that the evidence favours a narrower YES; the debate converged on that answer, so choosing it as base starts the merge from the paper closest to the converged position.

### Strengths to Preserve from Base

1. The fixed `--force` question that ends `Next: fix` with no `ruling` option (U-007), and the rule that a `blocked` record must carry a non-empty question.
2. The tokenizer-failure carve-out: only a recognised refusal writes a record (U-008).
3. The reference sentence that `tasks_total: 0` next to a pre-plan stop code means "no plan was read", not "an empty plan".
4. Its MF-1 test additions and its eight-point evidence layout (E1 to E8), including the honest withdrawal of its workflow-precedent point (X-008).

### Strengths to Incorporate from Non-Base Variants

1. From variant 1 (U-001, U-002, U-003, X-006): the `--plan-only` preflight argument (UI-36 and UI-37 promise a record for every refusal, so NO contradicts the issue), "YES degrades to NO at worst", and the dead-after-write case where liveness state S9 lets the coordinator read the record. Drop its "the freeze is empty" claim (X-001) and its `check-dir` completeness claim (X-003).
2. From variant 2 (U-004, U-005, U-006): the sweep evidence that a settled worker with no record shows as "unknown, no contract read" while a record shows "failed result"; the point that NO also needs a branch, so YES is the single uniform exit; the trigger conditions (`--unattended` must be a real switch; the three flags without `--unattended` stay chat-only).
3. From variant 4 (U-010, U-012, X-006): the write-once mis-call guard (a helper call with no `--plan` is accepted only for the pre-plan stop codes and no ledger) and the freeze carve-out keyed to stop codes (`E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`), with the sweep gap disclosed.
4. From the invariant probe (`invariant-probe.md`, MEDIUM, UNADDRESSED): INV-001 (which plan a frozen `--force` record covers), INV-002 (a pre-plan record must not replace an earlier freezing record as "latest implement contract"), INV-004 (unreadable source), INV-008 (how "exactly one `--report-dir`" is counted), INV-011 (the seven top-level keys the sweep requires, including `blocked_question` when null), INV-014 (a retry must use a new report directory), INV-015 (the `--force` question must not say "create a new Task" while the record stays frozen), INV-020 (the record does not remove the silent worker for the cases that stay chat-only).
