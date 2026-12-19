# Scoring pass 2 (V2 first, then V1)

Scorer: pass 2, qualitative only, 30 binary criteria per paper. V2 = skill (variant-2-sonnet-backend.md), V1 = inside engine (variant-1-sonnet-architect.md).

## Subtotals

| Dimension | V2 | V1 |
|---|---|---|
| Completeness | 4 | 4 |
| Correctness | 3 | 3 |
| Structure | 4 | 4 |
| Clarity | 5 | 4 |
| Risk | 4 | 4 |
| Invariants | 4 | 4 |
| Total qual (of 30) | 24 | 23 |

Floor check (invariants >= 1 of 5): V2 4/5 eligible, V1 4/5 eligible.

## V2 cells (1 = MET)

- C1 1: R1..R8 in sections 3 to 10. C2 1: failure modes, sub-agent hand-off, run.lock. C3 1: 520/549, Agent tool need. C4 1: exemplar/mutation pass-fail expectations, READY/PARTIAL/EMPTY. C5 0: no out-of-scope statement.
- K1 0: says skill scripts need a matching package version (false) and a CLI cannot launch agents (false). K2 1: evals route flagged UNVERIFIED with pilot. K3 1: terms stable. K4 0: reuse counts 2+5+1+7=15 stated as 14; "8 of 14 + 5 mirrors" does not add up. K5 1: path/line citations, UNVERIFIED marks.
- S1 1, S2 1, S3 1, S4 1 (in-text section cross-references). S5 0: 2,940 words vs 1,500 to 2,500 limit.
- L1 1, L2 1, L3 1, L4 1 (terms paragraph up front), L5 1 (recommendation, first slice, flip evidence).
- R1 0: failure modes listed with no likelihood or impact. R2 1: control per mode. R3 1: fail closed, resume from digests. R4 1: engine output change, CLI absent or older. R5 1: contract tests, models.jsonl served-model log.
- I1 0: only 40 claims and EMPTY state; no 1-decision case. I2 1: digests, resume, schema per file. I3 1: old or missing CLI schema check, sub-agent without Agent tool; missing uv not guarded. I4 1: schema major refusal, exit codes. I5 1: 23 pinned review tests, alias-policy test, 520/549 move.

## V1 cells (1 = MET)

- C1 1. C2 1: failure modes section 9. C3 1. C4 1: byte-identical default tests, exemplar must pass and counterexample must fail. C5 0: no out-of-scope statement.
- K1 0: says a CLI cannot launch agents (false) and that spec review runs on the engine (false). K2 1: edits flagged small and default-preserving, risk admitted. K3 1. K4 0: "three engine things" vs five in the brief; "does not wait" vs engine edits on the critical path; 2+5+1+7=15 stated as 14. K5 1: cited lines, UNVERIFIED marks.
- S1 1, S2 1, S3 1, S4 1 (cross-references). S5 0: 2,963 words vs limit.
- L1 1, L2 1, L3 1. L4 0: no terms paragraph; "Decide", "lens", D11 used before explained. L5 1: first PR touches no engine file, flip evidence.
- R1 0: no likelihood or impact. R2 1. R3 1: fallback to own stage list and quote check. R4 1: maintainers unavailable, 520/549 reshape seams. R5 1: byte-identical tests, `decide contract`, proxy served-model log.
- I1 0: no 0, 1, 40 boundary case. I2 1: manifest hash chain, atomic save, resume, schema strings. I3 1: sub-agent with no shell, CLI cannot launch agents, skill-versus-CLI skew; missing uv not guarded. I4 1: `decide contract`, schema bump, exit codes. I5 1: byte-identical tests protect spec review and reflect, 520/549 reshaping.

## Ranking

V2 (24/30) > V1 (23/30). Margin is 1 point (clarity L4). Both fail the same facts (agent-launch claim, 14 vs 15 count, word limit); each adds one own false claim.
