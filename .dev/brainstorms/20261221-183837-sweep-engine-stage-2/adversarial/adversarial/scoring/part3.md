
## Position-Bias Mitigation

Pass 1 evaluated A, B, C in order; pass 2 evaluated C, B, A. Both passes held the same 30 criterion IDs for every variant. Criterion-variant pairs checked: 90. Disagreements: 6. Final outcome of the six: 5 resolved NOT MET (B STR-3, CLR-4, INV-4; C CLR-1, RISK-2) and 1 resolved MET (A CLR-1); against pass 1, four verdicts moved (B x3, C CLR-1), and C RISK-2 kept its pass 1 verdict. Final verdicts for the six disagreements are in the validated block's final rows and in `scoring-record.json` (`reconciliation`).

| Variant | Criterion | Pass 1 | Pass 2 | Final | Reason in one line |
|---|---|---|---|---|---|
| A | CLR-1 | MET | NOT MET | MET | none of the listed hedge words appears; open points are marked UNVERIFIED |
| B | STR-3 | MET | NOT MET | NOT MET | section 1 mixes seven root-cause analyses and an unrelated contradictions paragraph |
| B | CLR-4 | MET | NOT MET | NOT MET | WC-16 and FU-3 used undefined on first mention |
| B | INV-4 | MET | NOT MET | NOT MET | no inclusive/exclusive or off-by-one analysis found by text search |
| C | CLR-1 | MET | NOT MET | NOT MET | 'bounded pagination and deadlines' (no numbers), 'meaningful reconciliation' |
| C | RISK-2 | NOT MET | MET | NOT MET | two risks carry prohibitions only, no mitigation mechanism |

This mitigates position bias; it does not establish factual correctness. Reconciliation was done by the orchestrator, not by a third evaluator, and five of six resolutions went against Variants B and C: a residual-bias risk that the 0.031 margin below does not remove.

## Edge Case Floor Check

Each candidate's final invariant subtotal is in the validated block (A 5, B 4, C 5 of 5). All three meet the floor of at least 1/5; no suspension applies.

## Combined Scoring

| Variant | quant (x0.50) | qual (x0.50) | variant_score | rank |
|---|---|---|---|---|
| A (`variant-1-opus-architect`) | 0.911842 | 27/30 = 0.9000 | 0.905921 | 1 |
| C (`variant-3-haiku-backend`) | 0.850000 | 27/30 = 0.9000 | 0.875000 | 2 |
| B (`variant-2-opus-analyzer`) | 0.850000 | 23/30 = 0.7667 | 0.808333 | 3 |

Margin A over C: 0.030921, under the 0.05 tiebreaker threshold, so the tiebreaker protocol ran.

Tiebreaker, level 1 (debate performance): diff points won in the Round 2 consensus (`debate/consensus.tsv`): A 12, B 9, C 6 (16 points went to MERGE, and the shared-assumption points voted ACCEPT, REJECT or QUALIFY are not wins). A has the most points won. Tiebreaker applied: yes (level 1); it confirms A. Level 2 (correctness count) was not needed (A 5 and C 5 are equal anyway).

## Selected Base: Variant A (`opus:architect`)

### Selection Rationale

A has the highest combined score (0.905921) and wins the debate tiebreaker (12 points won against 9 and 6). It is the only variant whose requirements all carry an acceptance proof with a named test or command, whose live steps each have a gate, a pass check and a rollback, and whose invariants are numbered (I1 to I5). Its weak points were conceded by its own advocate and are settled by code, not by opinion: it missed that lifting `--module sweep` also starts the ask relay (X-007), that the Coder template restores only the stage-one line (X-012), and that an inbox source would see the watcher's own wakes (X-006); it also put the restart check LC9 in the same pull request as earlier work (X-011).

Residual-bias note: the margin over C is small (0.031) and rests on the quantitative RC and IC metrics (0.911842 against 0.85) more than on the qualitative layer, where A and C tie at 27 of 30.

### Strengths to Preserve from Base (A)

- Requirement tables with an acceptance proof per row; CORE and conditional split (the conditional rows are now CORE, because the owner widened the scope).
- Live-step table with gate, pass check and rollback; step 0 build check.
- The read-only host diagnosis before changing the seed rule (D-1), now combined with the owner's request for a fix and a test.
- Invariants I1 to I5 and the boundary list; REQ-A06 (WC-16 wording corrected to match issue 989); REQ-A09 (chain map rows).
- The decision display stays `superclaude asks outstanding --if-changed`; watcher policy grows only by read templates, never a second send.

### Strengths to Incorporate from Non-Base Variants

| From | Strength | Why (debate point) |
|---|---|---|
| C | Use `--module coord_watch` for the watcher-only line; removing the module flag also starts the ask relay | X-007, C-012, A-004 |
| C | The boot-time writer must keep the chosen module selection, not only the workspace scope; LC9 passes only if the module selection survives | X-012, A-006 |
| C | Engine allowlist has only Orca and git slots; open-pull-request reads need a separately checked runner; paging, auth failure or rate limit mean unknown coverage, never "item disappeared" | X-009, U-018, U-019 |
| C | Exclude watcher-originated wakes from inbox change detection | X-006 |
| C | Wake format, event id, pending slot, retry and duplicate handling pinned by regression tests (crash before and after each write) | C-013, U-020 |
| C | Never reset durable watcher state to turn health green; safety escalations stay visible under the no-change rule | U-024, U-022 |
| B | Cause chain RC1 to RC7 for `not_seeded`: the recorded cause was unread finished workers on the real checkout, not an empty root; the issue 1443 fix never ran live with the watcher | C-001, X-002, U-007 |
| B | Host-shaped seed test through the real `run_tick`, plus negative cases (an `outside root` reason or a budget-cut show must still give `not_seeded`) | U-008, U-012 |
| B | `engine status --workspace`: one row per project, and settle the permanent-unhealthy case of projects without a coordinator Run | U-010, U-014 |
| B | The self-wake argument against reading the coordinator's own inbox; the coordinator's `check --wait` already wakes on inbox types | X-006, U-013 |
| B | Stale runbook sentences: line 96 (decision bootstrap) and line 100 | C-007, X-008, U-011 |
| all | Decide REQ-1347003 by a real WC-16 wording correction in the cutover pull request, never a cosmetic edit | C-005, X-010 |

Not taken: Variant C's separate liveness file (repeats `state.json`, X-005), its prose-only requirement form (S-002), and Variant B's omission of REQ-1347004 (S-006). Owner decisions are answered in `../../owner-answers.md`; the merge applies them.
