# Base Selection

All paths: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/adversarial/adversarial/`.

## Quantitative Scoring (50% weight)

Computed by `score_quant.py` (deterministic regex heuristics, fixed in the file; run `uv run python -I score_quant.py <variants>`).

| Metric | Weight | V1 | V2 | V3 |
|---|---|---|---|---|
| RC requirement coverage (15 requirement patterns) | 0.30 | 1.000 (15/15) | 1.000 (15/15) | 1.000 (15/15) |
| IC internal consistency (1 - contradictions / claims) | 0.25 | 1.000 (0 of 24) | 0.917 (2 of 24: "no schema bump" and the unbuildable detail guard, both conceded by V2 in Round 2) | 1.000 (0 of 20) |
| SR specificity (concrete / (concrete + vague)) | 0.15 | 1.000 (263 / 0) | 1.000 (224 / 0) | 1.000 (70 / 0) |
| DC dependency completeness | 0.15 | 0.960 (24/25) | 0.739 (17/23) | 0.818 (9/11) |
| SC section coverage (H2 count / max) | 0.15 | 1.000 (8) | 1.000 (8) | 1.000 (8) |
| **quant_score** | | **0.994** | **0.940** | **0.973** |

Limit stated plainly: RC, SR and SC are 1.0 for all three, so only IC and DC separate the variants; the claim and contradiction counts for IC are the orchestrator's count from the debate, not a script output.

## Qualitative Scoring (50% weight): Additive Binary Rubric

Two independent passes in opposite order: `rubric-pass-1.md` (V1, V2, V3) and `rubric-pass-2.md` (V3, V2, V1). Every verdict and its evidence quote is in those files.

### Position-Bias Mitigation: disagreements and their re-evaluation

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| E1 collection boundaries | V1 | NOT MET | MET | NOT MET | no case for many eligible entries or an empty marker list; probe INV-018 found the ordering gap open |
| L4 terms defined on first use | V1 | MET | NOT MET | NOT MET | FU-1, NG-5 and T-n are not defined at first use; no variant defines them, so the stricter pass is applied to all three |
| K2 feasible | V2 | NOT MET | MET | NOT MET | the detail guard cannot be built (the entry stores no `detail`) and "no schema bump" is false; V2 conceded both |
| L4 | V2 | MET | NOT MET | NOT MET | same as V1 |
| R1 at least 3 risks with probability or impact | V2 | MET | NOT MET | NOT MET | V2's risks carry no probability or impact labels |
| L2 concrete | V3 | NOT MET | MET | NOT MET | "durably reserve", "bounded result category" name no field, function or number |
| L4 | V3 | MET | NOT MET | NOT MET | same as V1 |

Disagreements found: 7 of 90 criterion-variant pairs. Verdicts changed by re-evaluation: 7 (each resolved to the stricter, evidence-backed reading).

### Qualitative Summary (after re-evaluation)

| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness (5) | 5 | 5 | 5 |
| Correctness (5) | 5 | 4 | 5 |
| Structure (5) | 5 | 5 | 5 |
| Clarity (5) | 4 | 3 | 3 |
| Risk coverage (5) | 5 | 4 | 3 |
| Invariant and edge case (5) | 4 | 5 | 5 |
| **Total / 30** | **28** | **26** | **26** |
| **qual_score** | **0.933** | **0.867** | **0.867** |

### Edge Case Floor Check

Invariant dimension: V1 4/5, V2 5/5, V3 5/5. All at or above 1/5; all eligible as base.

## Combined Scoring

| Variant | 0.50 x quant | 0.50 x qual | variant_score |
|---|---|---|---|
| V1 opus:architect | 0.497 | 0.467 | **0.964** |
| V3 haiku:qa | 0.487 | 0.433 | 0.920 |
| V2 sonnet:refactorer | 0.470 | 0.433 | 0.903 |

Margin between the top two: 0.044 (4.4 points), under the 5% limit, so the tiebreaker applies.

Tiebreaker level 1 (debate performance, points won in `debate-transcript.md` scoring matrix): V1 12 (S-001, S-002, S-003, S-004, C-001, C-003, C-011, C-014, X-001, X-003, plus C-004 and C-002 as base-led hybrids), V3 9 (C-005, C-006, C-007, C-008, C-012, X-004, A-002, A-004, and C-010 by definition), V2 0 alone. V1 wins at level 1. No later level needed.

## Selected Base: Variant 1 (opus:architect)

- **Selection rationale.** Highest combined score (0.964), confirmed by the debate tiebreaker. All three advocates named V1's structure as the base to merge into, including the V2 and V3 advocates.
- **Strengths to preserve.** `AUTO_RETRY_ALLOWED` default-off gate (`launch.py:49-62` pattern); one nullable `retry_at` with a schema step through `migrate`; T-14 and T-15 as table rows; one pure `retry_due`; separate `retry_outcome_of` mapper; the kept prompt, never rebuilt; the id-path reading (the retry never fires today; the danger is a partial fix); the 8-row unverified table; file-by-file change list with line ranges.
- **Strengths to incorporate.**
  - From V3: bounded recovery pass over retained `unknown` entries with every current check; one replay per cycle, then the cycle halts (`cycle.py:874-875`); hostile replies (zero-exit error, different id, returned recovery text) are never success; a failed marker read defers without spending; legacy entries closed by the migration stamp; crash-boundary and reply-envelope test matrices; the no-fresh-relaunch property test; FU-1 only on a disposable issue with an observed session count and prompt count.
  - From V2: `test_t14_table`-style negative test (every other new state pair still raises `TransitionError`); the explicit refusal split; the path fix as its own first change; Q2 option C stated as a real decline.
  - From the probe (Round 2.5): the three HIGH findings and the MEDIUM guards become requirements (see `refactor-plan.md`).
- **To drop.** V1's `RETRY_SETTLE` wait (all three advocates agree marker absence proves nothing, so the wait adds no safety); V3's saved host and request identity; V2's `last_reason` reuse and the detail guard.
