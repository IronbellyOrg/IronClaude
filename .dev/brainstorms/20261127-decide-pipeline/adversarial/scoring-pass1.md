# Scoring pass 1 (order V1, V2, V3, V4)

Sources: four variant files in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/`. Requirements R1..R11 = the 11 questions of Step 1 in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/00-LAUNCH-BRIEF.md`.

## FINAL RANKING
1. V1 scribe 0.933 | 2. V3 architect 0.888 | 3. V4 qa 0.877 | 4. V2 analyzer 0.854
Top two within 0.05 (gap 0.045): tiebreaker needed, see end. No variant under the floor (last dimension: V1 4/5, V2 4/5, V3 3/5, V4 5/5).

## PART A quantitative
Raw counts (grep/wc): H2 sections V1 13, V2 11, V3 15, V4 11. Section/stage references V1 15, V2 0, V3 14, V4 0. Digit tokens V1 128, V2 27, V3 119, V4 24. Backticked names V1 57, V2 0, V3 141, V4 1. Vague phrases (relevant, meaningful, sufficient, materially, where needed, where supported, reasonably; the "etc" grep hits were false matches inside words like "detect") V1 1, V2 6, V3 0, V4 6.

| Metric | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| RC (R1..R11 under own heading) | 11/11 = 1.00 | 11/11 = 1.00 (no explicit "no Opus" line, models pinned sonnet/haiku) | 11/11 = 1.00 | 11/11 = 1.00 (same note as V2) |
| IC contradictions / ~40 claims | 2: s11 "55 haiku, 31 sonnet" vs its own table (65 haiku, 26 sonnet); s2 flips required on every card vs s8 lint only for non-owner premises (DECIDED cards may have none). IC 0.95 | 0 found. IC 1.00 (budget 4 sonnet + 4 haiku matches the role list) | 2: s13 "4 to 6 times the old process" vs its own 57 calls vs 5 (about 11x); "stage 8 to 9" heading while stages 6 and 7 are never defined. IC 0.95 | 2 mild: s1 "independent verifier" comparing blind answers vs s7 verifier and a budget with one verifier; s8 "before verification closes" vs s7 ordering. IC 0.95 |
| SR concrete / (concrete+vague) | 185/186 = 0.995 | 41/47 = 0.87 | 260/260 = 1.00 | 27/33 = 0.82 |
| DC resolved / total refs | 15/15 = 1.00 | 0/0, taken as 1.00 (no cross references at all; penalised in B STRUCTURE 4) | 13/14 = 0.93 (stage 8 to 9 unresolved) | 0/0, taken as 1.00 (same) |
| SC H2 / 15 | 0.867 | 0.733 | 1.00 | 0.733 |
| **quant** | **0.967** | **0.941** | **0.977** | **0.921** |

quant = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC. If V2 and V4 DC were 0.5 instead of 1.0, their quant drops by 0.075 (V2 0.866, V4 0.846); ranking unchanged.

## PART B qualitative (30 binary criteria, 1 = MET)
Totals: V1 27/30 = 0.900, V2 23/30 = 0.767, V3 24/30 = 0.800, V4 25/30 = 0.833.

By dimension (C completeness, K correctness, S structure, L clarity, R risk, I invariants): V1 5/4/5/5/4/4, V2 5/5/4/1/4/4, V3 5/3/5/4/4/3, V4 5/5/4/2/4/5.

### CEV table (criterion: V1 | V2 | V3 | V4, each verdict with short evidence)
COMPLETENESS
- C1 R1..R11: 1 (headings 1-11) | 1 (s1-s11) | 1 (s1-s11, "No Opus anywhere") | 1 (s1-s11)
- C2 edge/failure: 1 (rewrite cap two, failed quote dropped) | 1 (deleted comment becomes named gap) | 1 (second failure stops run) | 1 (interrupted runs, timed-out agent is failed stage)
- C3 dependencies: 1 (`--owner-login`, ledger UNVERIFIED) | 1 (caller supplies output dir; ledger unverified) | 1 (intake, install layout, ledger fallback) | 1 (build-time availability check)
- C4 success criteria: 1 (s1 four conditions) | 1 (all seven answers per card) | 1 (script plus blind-score) | 1 (script success and verifier PASS)
- C5 out of scope: 1 ("Not covered by this design") | 1 ("adds no runtime implementation"; advice not authority) | 1 ("Decide never writes to GitHub") | 1 ("authorizes no actual public write"; no configurable rigor levels)
CORRECTNESS
- K1 no repo errors: 1 (ledger flagged UNVERIFIED; new files proposed not claimed) | 1 (says evidence-validator command pass-through insufficient, matches known fact) | 0 (installed layout includes `~/.claude/agents/decide-*.md` with "user-level path first, then project copy": wrong for agents, which are project-first) | 1 (no repo-specific claims beyond build-time check)
- K2 feasible: 1 (about 90 calls, 20-25 min) | 1 (8 contexts) | 1 (57 calls, 25 min) | 1 (7 contexts)
- K3 terminology: 1 (card, label, legend) | 1 (named agents consistent) | 1 (scribe/collector minor) | 1 (state/disposition minor)
- K4 no contradictions: 0 (55/31 split vs table 65/26) | 1 (none found) | 0 ("4 to 6 times" vs 57 vs 5; stages 6-7 undefined) | 1 (only mild ambiguities, below bar)
- K5 supported: 1 (weaker reader rationale) | 1 ("chooses evidence coverage ... because the real failure propagated") | 1 (root-cause table) | 1 ("variable gates would make the same pack appear reliable")
STRUCTURE
- S1 order: 1 | 1 | 1 | 1 (DoD, schema, authority, then stages in order, then failure/skill)
- S2 hierarchy: 1 (flat H2, numbered) | 1 | 1 (also stage numbers in headings) | 1
- S3 separation: 1 ("Agents write prose, scripts own checkable") | 1 (skill, agents, one checker) | 1 (gate script between stages) | 1 (scripts must not judge truth)
- S4 navigation: 1 (15 section refs, index table) | 0 (zero cross references) | 1 (14 refs, stage table) | 0 (zero cross references)
- S5 spec conventions: 1 (status line, requirement tables) | 1 ("shall") | 1 ("MUST") | 1 ("shall")
CLARITY
- L1 unambiguous: 1 (numbered pass rules) | 0 ("reasonably disputable", "meaningful changed condition") | 1 (exact reject rules) | 0 ("materially distinct", "where needed", "where supported")
- L2 concrete: 1 (named scripts, files, counts) | 0 (no script or agent file names; "proposed checker") | 1 (`decide_check.py` subcommands, paths) | 0 (scripts unnamed)
- L3 one-sentence sections: 1 (s11 split into tables) | 0 (s11 lumps skill, agents, scripts, tests, cost) | 1 (11, 12, 13 split) | 0 (s11 lump)
- L4 terms defined: 1 ("Plain terms used below" paragraph) | 1 (Q9/Q17 glossed in s3) | 0 (Q9, Q17, Q11, Q18 never expanded) | 1 (ANSWERED/ACCEPTED mapping explained, "ninth and seventeenth questions")
- L5 actionable: 1 (manual replay gate before release) | 0 (ends with "not built or run"; no decision point) | 1 (build-time ledger check; owner replies on new record) | 1 (build-time checks; single-pipeline decision)
RISK
- R1 three risks with probability and impact: 0 (impact only) | 0 | 0 | 0 (none state probability)
- R2 mitigation per risk: 1 (s10 table, s12) | 1 (s10 table) | 1 (s10 table, s14) | 1 (s10 table)
- R3 failure modes and recovery: 1 (rewrite cap, downgrade) | 1 (two correction cycles, failed pack) | 1 (rewrite once, FAILED removed or re-judged) | 1 (resume only on matching digests)
- R4 external dependencies: 1 (live GitHub replay manual; ledger fallback) | 1 (inaccessible branch is named gap) | 1 (legend reader misread; ledger fallback) | 1 (failed reads retained; remote race disclosed)
- R5 monitoring: 1 (quote re-fetch, coverage rule) | 1 (claim coverage check) | 1 (legend grep check) | 1 (digest checking, record actual agents and time)
INVARIANTS
- I1 boundaries 0/1/max: 0 (none) | 0 (only "five-card batches") | 0 (none) | 1 ("Empty input produces an explicit empty result"; batches of at most five; fully decided input)
- I2 state across stages, re-entry: 1 (what-if rerun from saved briefs) | 1 (ambiguous answer prompts clarification; changed claims rechecked) | 1 (legend cache by blob id; gates between typed files) | 1 (stale approval, resume by digest)
- I3 guard gaps: 1 (unmapped word UNVERIFIED, owner-login list, source with no quotes fails) | 1 (unknown state unverified; unreadable record named gap) | 0 (only legend gap) | 1 (missing legend not guessed; failed reads kept)
- I4 count divergence: 1 (reader option count = card count; rewrite cap) | 1 (100% claim disposition; unique ids) | 1 (option count equality; 3-claim minimum) | 1 (each id exactly once; duplicates are aliases)
- I5 interactions: 1 (downgrade DECIDED to OPEN then 4-option rule) | 1 (label correction forces reconsidering dependents) | 1 (blocked-by only OWNER premises; DECIDED exempt from do-nothing row) | 1 (interacting conditions tested together; revision invalidates approval)

## Combined (0.5 quant + 0.5 qual)
| | quant | qual | combined |
|---|---|---|---|
| V1 | 0.967 | 0.900 | **0.933** |
| V3 | 0.977 | 0.800 | **0.888** |
| V4 | 0.921 | 0.833 | **0.877** |
| V2 | 0.941 | 0.767 | **0.854** |

## Tiebreaker (V1 vs V3, gap 0.045 under 0.05)
- Correctness MET count: V1 4 beats V3 3 (V3 lost K1 on the agent lookup order and K4 on the 4-to-6x claim).
- Debate plurality from round2-rebuttals (as given by the lead, not re-tallied by me; the file has no tally line): V4 and synthesis lead; neither V1 nor V3 wins on it. If the debate is counted, V4 (0.877, 0.011 behind V3) gains.
- Verdict inputs: V1 wins on the correctness tiebreaker. V3 and V4 gaps are 0.011, inside the same band.
- Weaknesses to repair in a V1 base: fix the 55/31 split to 65/26, no empty/one/max boundary rules (I1), no probability and impact on risks. Take from V3: the `## Terms` glossary idea, stage table, test fixtures layout; take from V4: empty-input result, stale approval, duplicate id aliases.
