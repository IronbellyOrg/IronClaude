# Base Selection

Variants are scored under their blind labels A, B and C (the mapping to the agent specs is in `blind-map.md`, opened only after the scoring below was final).

## Quantitative Scoring (50% weight)

Computed by `quant-calc.py` in this folder (deterministic; run `uv run --no-project python -I quant-calc.py` from this folder) except IC, which uses the counts in the second table.

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC requirement coverage (11 seed-brief items: 7 open questions, 4 success criteria; keyword match) | 0.30 | 1.000 (11/11) | 1.000 (11/11) | 1.000 (11/11) |
| IC internal consistency = 1 - contradictions / claims | 0.25 | 0.920 | 0.960 | 0.958 |
| SR specificity ratio = concrete / (concrete + vague) | 0.15 | 1.000 (161 / 0) | 1.000 (112 / 0) | 1.000 (31 / 0) |
| DC dependency completeness (internal REQ and section references resolved) | 0.15 | 1.000 (14/14) | 1.000 (13/13) | 1.000 (11/11) |
| SC section coverage (H2 sections / max) | 0.15 | 1.000 (8/8) | 1.000 (8/8) | 1.000 (8/8) |
| **quant_score** = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC | | **0.980** | **0.990** | **0.990** (0.9895) |

IC inputs: claims counted as REQ items + decisions + new-wording sentences (A 25, B 25, C 24). Contradictions attributed from diff-analysis X-001 to X-004 and the evaluators' correctness findings: A 2 (X-001 order breaks `WORKER-CONTRACT.md:344-345,349-354`; X-004 own-`ask` route against `:59`), B 1 (X-003 an "attended session" that is not the owner's "resumed session"), C 1 (X-001 the resumed session records before the check that must pass before it exists).

Note on discrimination: RC, SR, DC and SC saturate at 1.0 for all three variants (the 11 items were all addressed, no vague terms were found, every internal reference resolves, all have 8 sections), so only IC separates them. Concrete-indicator counts (A 161, B 112, C 31) show A and B are far more specific than C, but the formula caps SR at 1.0, so that gap enters the score only through the qualitative layer (L2).

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Two independent passes (pass 1 evaluated A, B, C; pass 2 evaluated C, B, A; both by agents that did not read the debate or the blind map). Final verdicts below; M = MET, N = NOT MET. Evidence is condensed from the evaluators' CEV rows (quotes at most 15 words, or a section reference).

### Completeness (5)

| # | Criterion | A | B | C | Evidence (A / B / C) |
|---|---|---|---|---|---|
| C1 | covers all explicit requirements of the seed brief | N | M | M | A: no pointer from `ledger.md:68` and `qa.md:256` to the single limit sentence (§5); B: REQ-4 "Each points to the WC-3 Relay limit"; C: §5 "reference WC-3's ownership limit without redefining it" |
| C2 | edge cases and failure scenarios | M | M | M | A §7 "A malformed line makes `/sc:implement` stop with `E-NO-RULING`"; B §2.4, §2.5; C REQ-7 "Conflicting, malformed or ambiguous evidence ... blocked" |
| C3 | dependencies and prerequisites | M | M | M | A §1 base `integration`, §5 `make sync-dev`; B header, §5 sync steps; C REQ-10 |
| C4 | success/completion criteria | M | M | M | A §6 run commands; B REQ-9; C REQ-10 |
| C5 | explicit out of scope | M | M | M | A §1 Non-goals; B §1, §8; C §1 |

### Correctness (5)

| # | Criterion | A | B | C | Evidence |
|---|---|---|---|---|---|
| K1 | no factual errors | M | M | M | A `:103`, `:79`, `:510`, test lines checked; B `launch-level-guard.sh:666`, architecture reference `:720` checked; C "seven pre-resume checks" matches `:355-361` |
| K2 | approach feasible under the stated constraints | N | M | N | A dispatches the resume Task before the line exists, against `:345`, `:349-350`; B writes the line before the check and dispatch; C has the resumed session record before the check that precedes its own dispatch (`:354`) |
| K3 | consistent terminology | M | N | M | B: REQ-2 "The worker (the recording agent)" against REQ-5 "an attended session in the halted worktree" (pass 2); pass 1 had MET; see the disagreement log |
| K4 | no internal contradictions | M | N | N | B §1 "does not restate it as a contract rule" against §4(d) "never by an unattended run"; C §4 sentence 2 against REQ-6 |
| K5 | claims supported by rationale | M | M | M | each §2 decision carries a reason with a line reference |

### Structure (5)

| # | Criterion | A | B | C | Evidence |
|---|---|---|---|---|---|
| S1-S5 | ordering, depth, separation, navigation, spec conventions | M each | M each | M each | all three use the same eight-section order with REQ ids and tables; B adds a per-edit §4(a)-(d), A a literal example, C shall-form REQs |

### Clarity (5)

| # | Criterion | A | B | C | Evidence |
|---|---|---|---|---|---|
| L1 | unambiguous language | M | N | N | A §4 exact route text; B never says who starts the "attended session" (§2.3, §4(d)); C REQ-6 "wait for the Ruling to be durable", REQ-3 "existing Run-binding context" undefined |
| L2 | concrete rather than abstract | M | M | N | A §5 literal `:208` example, §6 constants; B §5 table with line numbers, `\d{4}-\d{2}-\d{2}`; C §5 "Align provenance..." no lines or strings |
| L3 | clear section purpose | M | M | M | headings state the job |
| L4 | terms defined on first use | N | N | N | "Ruling", "UI-20", "freeze", "item 3" used undefined in all three |
| L5 | actionable next steps | M | M | M | A §7 "The owner records it in the PR"; B REQ-10; C REQ-11 |

### Risk Coverage (5)

| # | Criterion | A | B | C | Evidence |
|---|---|---|---|---|---|
| R1 | at least 3 risks with probability and impact | N | N | N | impact only, no probability, in all three §7 |
| R2 | mitigation for each risk | N | N | N | "honour-based ... not solved" (A), "does not close that gap" (B), "procedurally checked, not authenticated" (C) |
| R3 | failure modes and recovery | M | M | M | A "plan re-freezes", `git revert`; B failure sentence; C REQ-9 and rollback keeps recorded Rulings |
| R4 | external dependencies and their failure | M | M | N | A "terminal text is indistinguishable", cross-issue drift; B launch guard is the only routing mechanism; C names no external component |
| R5 | monitoring or validation mechanism | M | M | M | pin tests and run commands in each |

### Invariant and Edge Case Coverage (5)

| # | Criterion | A | B | C | Evidence |
|---|---|---|---|---|---|
| E1 | collection boundaries (zero, one, several) | M | N | N | A REQ-4 "exactly one Ruling line per halted task"; B and C have no multi-task case |
| E2 | state-variable interactions across components | M | M | M | run notes, ledger, Task order handled in REQ-3 (A), §4(d) (B), REQ-6 (C) |
| E3 | guard-condition gaps | M | M | M | A "cannot see the sender"; B "We do not claim enforcement"; C "unverified sender shall not qualify" |
| E4 | count divergence (repeated delivery, duplicates) | M | N | M | A "exactly one ... per halted task"; B none; C REQ-7 reuse not duplicate |
| E5 | interaction effects when features combine | M | M | M | WC-17 and `--commit-tasks` untouched in all three |

### Qualitative Summary

| Dimension | A | B | C |
|---|---|---|---|
| Completeness | 4 | 5 | 5 |
| Correctness | 4 | 3 | 3 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 3 | 2 |
| Risk Coverage | 3 | 3 | 2 |
| Invariant and Edge Case Coverage | 5 | 3 | 4 |
| **Total / 30** | **25** | **22** | **21** |
| qual_score = total / 30 | 0.8333 | 0.7333 | 0.7000 |

### Edge Case Floor Check

Floor: at least 1/5 on Invariant and Edge Case Coverage. A 5/5, B 3/5, C 4/5: all three eligible.

## Position-Bias Mitigation

Dual-pass results (pass 1 order A, B, C; pass 2 order C, B, A). Both passes gave totals A 25, B 23, C 21 before adjudication. They disagreed on 2 of 90 criterion-variant pairs:

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| K3 consistent terminology | B | MET ("Relay limit" defined in §4(b) and reused) | NOT MET (REQ-2 "The worker (the recording agent)" against REQ-5 "an attended session") | no | NOT MET |
| L1 unambiguous language | B | NOT MET (the attended session has no stated starter) | MET (§4(a)-(d) give verbatim text and an insertion point) | no | NOT MET |

Re-evaluation by the orchestrator with both pieces of evidence in view: B §2.3 says "The agent in an attended session in the halted worktree writes the line" but never says who starts that session, and REQ-2 calls the recorder "The worker (the recording agent)" while REQ-5 says "an attended session in the halted worktree", so both terms and actor stay ambiguous. Both verdicts become NOT MET (final, no appeal). Metrics: disagreements found 2; verdicts changed 2 (one from each pass). B's total moves from 23 to 22.

## Combined Scoring

| Variant | quant (x0.50) | qual (x0.50) | Combined |
|---|---|---|---|
| A | 0.9800 -> 0.4900 | 0.8333 -> 0.4167 | **0.9067** |
| B | 0.9900 -> 0.4950 | 0.7333 -> 0.3667 | **0.8617** |
| C | 0.9895 -> 0.4948 | 0.7000 -> 0.3500 | **0.8448** |

Ranking by combined score: A, B, C. Margin A over B: 0.045 (4.5%), below the 5% tiebreak threshold, so the tiebreaker applies.

### Tiebreaker

- **Level 1, debate performance (diff points won in the scoring matrix of `debate-transcript.md`):** A 6, B 8, C 6, unresolved 2 (22 points). B leads A by 2 points, 9% of 22, which is not within 5%, so Level 1 decides: **B**.
- Sensitivity, stated for review: the points won depend on how a "merge" point is attributed to its primary contributor (see the matrix). If the attributions of S-002, S-003 and C-002 were all given to A, the count would be A 9, B 5 and A would win; if they stay as recorded B wins. Level 2 (correctness criteria MET: A 4, B 3) would favour A. The decision below follows the protocol with the recorded attributions; because the merge incorporates the winning elements of all three variants, the choice of base changes the structure of the merged document, not its content.

## Selected Base: Variant B (sonnet:analyzer)

(The agent spec was read from `blind-map.md` after the scoring above was final.)

**Selection rationale.** B won the Level 1 tiebreaker (8 of 22 diff points, against 6 for A) after A led the combined score by 4.5%. B is also the only variant whose recording order matched the freeze rules as the debate first read them (write, check, dispatch), has the most placed and verbatim edits (§4(a)-(d)), and its separate "Relay limit" bullet is the more readable home for the owner limit.

**Strengths to preserve from B.** The four placed verbatim edits; the per-file change table; the separate Relay limit bullet (with the Scope-bullet sentence as fallback); the explicit pin list; the statement of the enforcement limit (the launch guard is the only routing mechanism).

**Strengths to incorporate from non-base variants.**
- From A: the route check (a Ruling relay travels only in a Task brief of the bound Run; WC-17 keeps its reply route); the dated relay example line and its ISO-date regex assert; exact pin constants with removal cases; whole-file mirror equality; "an `--unattended` run never writes a Ruling line itself" stated in WC-3 and the resume brief carrying no `--unattended`; the `HOW-WE-WORK.md:114` edit with its mirror; the own-session fallback limited to failed safety conditions.
- From C: idempotency (read the ledger, reuse an eligible Ruling, leave conflicting evidence blocked); a new relay counts only from the coordinator bound now while earlier eligible Rulings stay valid; no forced repeat because the channel was a relay; the same relay evidence for grant rows and pass records in their existing formats (no new schema); rollback never rewrites recorded Rulings; fail closed on unresolved ownership.
- From the debate itself (Round 2, adopted by all three advocates): the recorder is the resume Task, which keeps its `Command: /sc:implement` line and records the Ruling as its first step; the freeze rule's parent sentence at `WORKER-CONTRACT.md:349` is amended with an explicit "Ruling relayed" exception.
- From the invariant probe (amendments not debated, listed in the refactor plan): build the candidate lines and append only if every check passes (INV-001); re-check conditions (5) and (6) just before appending (INV-002); the parent-sentence amendment (INV-003); the resume brief quotes the explanation the person confirmed (INV-007); a relay Ruling travels only in a Task brief while WC-17 keeps its reply route (INV-009).
