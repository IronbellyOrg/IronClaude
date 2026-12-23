
## Margin analysis and tiebreaker

- Combined score is `0.50 x quant + 0.50 x qual` (the per-candidate numbers are in the validated block above).
- The top two eligible candidates, `opus:architect` and `haiku:backend`, differ by 0.0045, which is inside the 0.05 tiebreaker window, so the tiebreaker protocol applies. `sonnet:analyzer` ranks third.
- Level 1 (debate performance): points won in the Round 2 verdict tables, counted where at least two of the three advocates named the same single variant as superior (MERGE, NEITHER and the shared-assumption stances do not count as a win): `haiku:backend` 14, `sonnet:analyzer` 11, `opus:architect` 7. The 7-point gap decides it, so level 2 (correctness count) and level 3 (input order) are not reached.
- Caveat: this count is derived from the verdict tables, not from a separate confidence-weighted matrix. The per-point table with winners and confidences is in `debate-transcript.md`.
- Tiebreaker applied: yes, level 1. Selected base: `haiku:backend`.

## Selected Base: Variant 3 (haiku:backend)

### Selection rationale

Variant 3 won on debate performance after a statistical tie on combined score. Its design is the one the debate moved towards most often: package-level facts (`worktrees[].packages[]`) that are summed per worktree, document-level fields that let a consumer judge freshness and completeness (`revision`, `observedAt`, `coverage`, `omittedWorktrees`), unknown written as null plus a reason, and the strictest account of what the reader must refuse to count. Where Variants 1 and 2 were better, the advocates themselves said so (done rule, active-worktree evidence, the sweep-file reader, the screen placement); those parts are incorporated below. Variant 3 also lost points that the merge must repair: it asks for a new `spec-progress.json` writer (deferred to an owner-approved adapter by all three advocates), it requires an atomic-replace publication that the sweep writer does not use (withdrawn by its own advocate), it gives no mock-ups and no test ids, and it left "no valid plan means stage 1" in place, which the invariant probe shows is wrong for finished work (INV-002).

### Strengths to preserve (from the base)

1. Contract envelope fields `revision`, `observedAt`, `coverage`, `omittedWorktrees`, `inputRevision` and unknown written as null plus a reason.
2. Plan and ledger read as a pair with one retry, then a `conflict` state; duplicate task ids, unknown ledger ids and unrecognised plan forms are conflicts; never pair an old numerator with a new denominator.
3. Strict ledger parse (truncated tail gives unknown, never a new completion), the stated single-writer limit (`ledger.md:149` says there is no lock), the transport budget inside the 2 MiB sweep-file limit with whole-record omission, and the consumer rules (keep the last good document, never merge two revisions).
4. Meaning limits: stage 3 is review or closeout, never "finished"; a 100 percent bar grants no permission to archive, commit or merge.
5. The `Known` KPI and the monochrome accessibility note.

### Strengths to incorporate (from the other variants)

| From | What | Why (debate evidence) |
|---|---|---|
| sonnet:analyzer | Done rule: latest verdict `complete` and latest `start` before it; ruled completions counted and labelled | All three advocates ended on it (C-005); checked against `unattended_report.py:576-585` |
| sonnet:analyzer | Refuse `PackageRecord.active` as the active-worktree rule; ledger parser placement with a pin test against the grammar block of `ledger.md`; `show_progress` switch with a golden test that the existing screen is unchanged; owner questions on who runs the sweep timer and on the triage line | U-008, U-010, U-016, U-017 |
| sonnet:analyzer | Phase enum and "awaiting final" KPI; no percent stored | U-012, U-013 |
| opus:architect | Active evidence from the worktree's own changed paths (not folder presence); spec sub-stage count from brainstorm milestones as the only v1 spec adapter; adapter seam | C-001, C-029, U-002, U-005 |
| opus:architect | Height-budget formula, hide rules and the mock-ups; allowlist tests proving the producer reads nothing else | U-003, U-004 |
| debate (all three) | Progress lines go inside the OBSERVATION pane (framed layout) and into the plain head, with a row budget that never forces a layout switch | A-009 resolution |
| invariant probe | Resolutions for INV-001 to INV-011 | `invariant-probe.md`, section "What to add to the merged specification" |
