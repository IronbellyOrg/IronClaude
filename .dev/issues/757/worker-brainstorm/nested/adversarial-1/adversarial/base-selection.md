# Base Selection (issue #757)

Method: hybrid score, 50% quantitative and 50% qualitative. Quantitative counts below are the orchestrator's counts from the text, not a script, so "deterministic" holds only for the same reader. The qualitative layer is a dual pass: pass 1 by the orchestrator in input order (V1, V2, V3), pass 2 by an independent evaluator in reverse order (`rounds/pass2-reverse-scoring.md`), with disagreements settled below. Variant files are in this folder.

## Quantitative Scoring (50% weight)

The issue has no formal requirement ids, so RC uses section-level topic matching over 11 required topics: scheduler, state-comparison format, wake channel, WC-16 wording, Liveness supervision wording, tests, risks, UNVERIFIED list, read-only constraint, wait compatibility, cron-pattern reuse.

| Metric | Weight | V1 | V2 | V3 | How counted |
|---|---|---|---|---|---|
| RC requirement coverage | 0.30 | 1.00 | 1.00 | 0.91 | V3 describes the Liveness change but gives no text (10 of 11) |
| IC internal consistency | 0.25 | 0.95 | 0.97 | 0.94 | V1: same-file lock, heartbeat wake; V2: rule order after the S9 clause; V3: `report_path` in a status body |
| SR specificity | 0.15 | 0.92 | 0.90 | 0.80 | Concrete commands, paths, numbers vs "proposed" caps |
| DC dependency completeness | 0.15 | 0.95 | 0.95 | 0.90 | Internal references that resolve |
| SC section coverage | 0.15 | 0.80 (8 H2) | 1.00 (10 H2) | 0.70 (7 H2) | Normalized to the longest |
| **quant_score** | | **0.938** | **0.970** | **0.868** | |

## Qualitative Scoring (50% weight)

| Dimension (max 5) | V1 | V2 | V3 | Settling of the two passes |
|---|---|---|---|---|
| Completeness | 5 | 5 | 4 | Passes agree. V3 gives no out-of-scope statement (C5). |
| Correctness | 4 | 4 | 4 | Pass 1 gave 3 / 4 / 3, pass 2 gave 5 / 5 / 4. Re-evaluated with both evidence sets: K2 (feasible with the stated constraints) is NOT MET for V1 (same-file lock makes every tick exit `locked`, conceded in `rounds/r2-advocate-1.md:5`), for V2 (rule after the S9 clause, conceded in `rounds/r2-advocate-2.md:5`) and for V3 (`report_path` in a status body, conceded in `rounds/r2-advocate-3.md:5`). K1 and K4 MET for all three: no unverified source claim was found and V3 flags its own S9 collision. |
| Structure | 5 | 5 | 4 | Pass 1 gave V3 3, pass 2 gave 4. T3 (separation of concerns) MET for V3, T4 (navigation aids) NOT MET for V3, which has no tables. |
| Clarity | 4 | 4 | 4 | Pass 1 gave 5 / 5 / 3, pass 2 gave 4 / 4 / 4. L4 (terms defined on first use) NOT MET for all three: S9, WC-6, WC-10, A3 are used undefined. V3's L5 MET (ends with gates). |
| Risk coverage | 5 | 5 | 4 | V3 R5 (monitoring mechanism) NOT MET: `last_error` is recorded and nothing reads it. |
| Invariant and edge | 5 | 5 | 5 | Passes agree. All three are at or above the floor of 1 of 5. |
| **Total (30)** | **28** | **28** | **25** | |
| **qual_score** | **0.933** | **0.933** | **0.833** | |

Position-bias log: 18 dimension cells compared; 10 differed between the passes; 4 criterion verdicts changed on re-evaluation (V1 K2 stays NOT MET, V2 K2 changed to NOT MET, V3 K4 changed to MET, V3 T3 changed to MET). Edge-case floor: all variants eligible.

## Combined Scoring

| Variant | quant x 0.50 | qual x 0.50 | Combined |
|---|---|---|---|
| V1 opus:architect | 0.469 | 0.467 | **0.936** |
| V2 opus:analyzer | 0.485 | 0.467 | **0.952** |
| V3 haiku:backend | 0.434 | 0.417 | **0.851** |

Margin V2 over V1: 0.016 (1.7%), inside the 5% tiebreaker window.

Tiebreaker level 1, debate performance (points a variant won alone in the agreed table of `debate-transcript.md`): V1 won 7 (S-002, S-003, S-004, C-004, C-007, C-011, X-004), V2 won 5 (S-001, C-001, C-006, C-009, X-001), V3 won 0. V1 wins the tiebreak.

## Selected Base: Variant 1 (opus:architect)

- **Why:** it has the module split with one writer and one process start, the only full three-part contract text, the safe placement of the new rule before the S9 clause, the 2-tick key rule and the run-file idea. Both opposing advocates named V1's module layout and contract text as what the merge should keep.
- **Strengths to preserve:** `coord_watch` package with `facts.py`, `state.py`, `wake.py`, `commands.py`; JSON v1 schema-version gate; `WAKE_RULES` table with quiet and wake kinds; AST boundary tests; the allowlist pin of the 10 sweep templates; `print-cron` that never edits the crontab.
- **Strengths to incorporate from V2:** the cost table (S-001), state under `.dev/sweeps/watch/` (C-001, X-001), contract fields in the facts (C-006), health check on age and Run mismatch (C-009), body without path or "complete" (X-004), the 3600000 ms wait as a follow-up only (C-010).
- **Strengths to incorporate from V3:** fail-closed state validation and file modes, the outer `timeout`, separate cron and state locks, a stable event id with a pending event kept until the send succeeds, "never ack externally", the explicit at-least-once statement and sampling blindness.
- **Fixes from the invariant probe and Round 3** are listed in `refactor-plan.md`.
