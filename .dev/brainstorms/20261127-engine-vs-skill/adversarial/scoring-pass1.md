# Scoring pass 1 (V1 then V2)

Scorer: pass 1. Order evaluated: V1 (inside the engine), then V2 (skill integrating the engine).

## Part A: quantitative (counts from grep/wc)

| Metric | V1 | V2 | Evidence |
|---|---|---|---|
| Words | 2963 | 2940 | wc -w; both over the 2,500 cap in source.md |
| H2 count | 9 | 10 | grep '^## ' |
| RC (R1..R8 under own heading) | 8/8 = 1.000 | 8/8 = 1.000 | V1 s2..s9 map to R1..R8 (no point labels); V2 s3..s10 labelled "(point N)" |
| IC (1 - contradictions / ~30) | 1 - 2/30 = 0.933 | 1 - 1/30 = 0.967 | V1: (a) counts 2+5+1+7=15 vs "14"; (b) "three engine edits" (s4) vs source's five incl. dispatch map filled in s7. V2: counts 15 vs "14" (s5) |
| SR concrete / (concrete + vague) | 202/222 = 0.910 | 204/217 = 0.940 | concrete = path or command spans + issue ids + numeric tokens (V1 66+22+114; V2 94+15+95); vague words (small, real, cheap, thin, many, better ...) V1 20, V2 13 |
| DC (internal refs resolved) | 4/4 = 1.000 | 3/3 = 1.000 | V1 refs: s9, s8, s5, s5 (external "sections 2 to 4 of merged requirements" excluded). V2 refs: s6, s3, s4 (external "section 7.1" excluded). Both resolve |
| SC (H2 / 10) | 0.900 | 1.000 | |
| quant | 0.300+0.233+0.137+0.150+0.135 = 0.955 | 0.300+0.242+0.141+0.150+0.150 = 0.983 | RC*.30 + IC*.25 + SR*.15 + DC*.15 + SC*.15 |

Em dashes: 0 in both. UNVERIFIED marks: V1 9, V2 7.

## Part B: qualitative (30 binary criteria; 1 = MET with evidence)

| # | Criterion | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|---|
| C1 | R1..R8 covered | 1 | s2..s9 each answer one point | 1 | s3..s10 labelled by point |
| C2 | Edge cases, failure scenarios | 1 | s9 five failure modes | 1 | s10 six failure modes |
| C3 | Dependencies, prerequisites | 1 | s4 three engine seams, what starts now | 1 | s5 five engine changes, first slice |
| C4 | Success criteria | 1 | s6 exemplar passes, counterexample fails, byte-identical tests | 1 | s7 exemplar/counterexample, mutation assertions |
| C5 | Out of scope | 1 | s5 D11 ignored; s4 no day estimate | 1 | para 5 D11; s1 "do not change the engine" |
| K1 | No factual errors on repo | 0 | CLI "cannot launch agents" (s2, s9); spec review "runs on the same code" (s5) | 0 | CLI cannot launch agents (s4); skill scripts "need matching package version" (s2) |
| K2 | Feasible within constraints | 1 | s4 own stage list and quote check as fallback | 1 | s5 first slice needs no model call |
| K3 | Terminology consistent | 1 | Option I/S, engine, lens used steadily | 1 | copies/mirrors/adapter used steadily |
| K4 | No internal contradictions | 0 | 15 vs 14; "three edits" vs dispatch work in s7 | 0 | 15 vs 14 |
| K5 | Claims supported | 1 | line numbers, UNVERIFIED flags (s2, s4) | 0 | "Option I makes first release wait on five changes" and "pilot cannot start" (s8) contradicted by a feasible interim path; "23 test files" uncited |
| S1 | Logical order | 1 | steelman, design, reuse, deps, risks | 1 | position, steelman, then R1..R8 |
| S2 | Consistent hierarchy | 1 | numbered H2 only | 1 | numbered H2 only |
| S3 | Separation of concerns | 1 | one topic per section | 1 | one topic per section |
| S4 | Navigation aids | 1 | in-text section refs (s3, s5, s8, s9); no contents | 1 | point labels in headings, refs s3, s4, s6 |
| S5 | Spec-paper conventions | 0 | 2963 words > 2,500 | 0 | 2940 words > 2,500 |
| L1 | Unambiguous | 1 | named options and files | 1 | same |
| L2 | Concrete | 1 | paths and line numbers | 1 | paths, exit codes, schema strings |
| L3 | Sections summarizable | 1 | yes | 1 | yes |
| L4 | Terms defined on first use | 0 | "lens", "findings-v2", "D11", "C2" used undefined | 1 | para 5 defines Decide, engine, 520, 549, D11 |
| L5 | Actionable next steps | 1 | s9 first PR touches no engine file; flip list | 1 | s5 first slice; s10 flip list |
| R1 | >=3 risks with likelihood and impact | 0 | five failure modes, no likelihood or impact | 0 | six failure modes, no likelihood or impact |
| R2 | Mitigation each | 1 | "Control:" per mode (s9) | 1 | control per mode (s10) |
| R3 | Failure modes and recovery | 1 | s9 mode 4 fallback to own stage list | 1 | fail-closed E-ENGINE-CONTRACT, resume (s3, s10) |
| R4 | External dependency failures | 1 | s9 modes 2 and 4 | 1 | s6, s10 engine output change, CLI absent |
| R5 | Monitoring or validation | 1 | byte-identical tests, `decide contract` | 1 | contract tests, served-model gate |
| I1 | Boundaries 0, 1, 40 decisions | 0 | none | 0 | EMPTY state and "one among forty" claim rows only; no 1-decision case |
| I2 | State across stages, versions, resume | 1 | s3 schema strings, s5 manifest hash chain and resume | 1 | s3 run.lock, digests, resume; s4 schema majors |
| I3 | Guard gaps (old CLI, no uv, no Bash) | 1 | s3 sub-agent with Read only; `decide contract` | 1 | s10 CLI absent or older; s4 sub-agent without Bash or Agent tool |
| I4 | Count divergence (versions, exit codes, ids) | 1 | s2 exit codes UNVERIFIED, schema versions | 1 | s3 exit codes, major-version refusal |
| I5 | Interaction effects | 1 | s5 byte-identical guards, 520/549 reshaping seams | 1 | s6 23 pinned test files, 520/549 |

Invariants: V1 4/5, V2 4/5. Both clear the floor (needs at least 1/5).

| Group | V1 | V2 |
|---|---|---|
| Completeness | 5 | 5 |
| Correctness | 3 | 2 |
| Structure | 4 | 4 |
| Clarity | 4 | 5 |
| Risk | 4 | 4 |
| Invariants | 4 | 4 |
| MET / 30 (qual) | 24 = 0.800 | 24 = 0.800 |

## Combined (0.5 quant + 0.5 qual)

| Paper | quant | qual | Combined |
|---|---|---|---|
| V1 | 0.955 | 0.800 | 0.877 |
| V2 | 0.983 | 0.800 | 0.891 |

Ranking: V2 (0.891) > V1 (0.877). Margin 0.014 is within scorer noise; V2 edges ahead on defined terms, point-labelled headings and one fewer contradiction, but loses a Correctness point for an unsupported claim.

Note for the pass-2 comparison: verified false claims are shared (CLI cannot launch agents; 15 vs 14). Paper-specific: V1 spec review on engine; V2 skill needs matching package version.
