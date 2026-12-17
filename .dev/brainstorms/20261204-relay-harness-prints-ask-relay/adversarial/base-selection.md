# Base Selection Report

Blind mode: variants are A (architect lens), B (refactorer lens), C (qa lens). Variant files: A = `variant-1-*`, B = `variant-2-*`, C = `variant-3-*` (the file names carry the model names; nothing else in this report does).

## Quantitative Scoring (50% weight)

Method note: the five metrics are computed by the orchestrator from the variant texts with the counts shown (grep counts of headings, concrete tokens, vague words, requirement ids), plus a counted list of internal contradictions found in the debate. They are approximations of the deterministic formulas; two metrics (RC, SR, DC) do not separate the variants.

| Metric | Weight | Variant A | Variant B | Variant C |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage | 0.30 | 1.000 (9 of 9 source topics: 5 open questions, 4 success criteria) | 1.000 (9 of 9) | 1.000 (9 of 9) |
| internal_consistency | 0.25 | 0.864 (3 contradictions in 22 claim sets: C4 treated as a titled Dispatch row, R6 push could match a `worker-start` echo, R3 fallback is dead once ids exist) | 0.875 (2 in 16: `[PUSH-SEEN]` kept against the no-wording criterion, C4 sleep deleted while "once" still needs a later observation) | 0.846 (2 in 13: non-Dispatch filtering need against the isolated-HOME reading, inclusion token as a product test switch) |
| specificity_ratio | 0.15 | 1.000 (62 concrete tokens, 0 vague words) | 1.000 (83, 0) | 1.000 (44, 0) |
| dependency_completeness | 0.15 | 1.000 (R1 to R17 all defined; U-1 to U-5 resolved) | 1.000 (R1 to R11; V1 to V5 resolved) | 1.000 (R1 to R8; source key resolves every key) |
| section_coverage | 0.15 | 0.857 (6 H2 of max 7) | 1.000 (7 of 7) | 1.000 (7 of 7) |
| **quant_score** | | **0.945** | **0.969** | **0.962** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Two independent passes were run (pass 1 in order A, B, C; pass 2 in order C, B, A), each with a Claim-Evidence-Verdict entry for every one of the 30 criteria and variant. The full CEV tables are in `rounds/score-pass-1.md` and `rounds/score-pass-2.md`. Final verdicts per criterion are below (the evidence column points at the pass row; for the six disagreements the evidence is in the Position-Bias section).

### Final verdicts per criterion

| Criterion | A | B | C |
|-----------|---|---|---|
| C1 covers all requirements of the brief | MET | NOT MET (disagreement 1) | MET |
| C2 edge cases and failures | MET | MET | MET |
| C3 dependencies, order, gates | MET | MET | MET |
| C4 testable acceptance | MET | MET | MET |
| C5 out of scope | MET | MET | MET |
| K1 no factual errors | MET | NOT MET (disagreement 2) | MET |
| K2 feasible | MET | MET | MET |
| K3 consistent terms | MET | MET | MET |
| K4 no internal contradictions | NOT MET (disagreement 3) | MET | MET |
| K5 claims supported | MET | MET | MET |
| S1 to S5 structure | 5 MET | 5 MET | 5 MET |
| L1 unambiguous | MET | MET (disagreement 4) | MET |
| L2 concrete | MET | MET | MET |
| L3 section purpose | MET | MET | MET |
| L4 terms defined | MET (disagreement 5) | NOT MET | NOT MET (disagreement 6) |
| L5 actionable steps | MET | MET | MET |
| R1 three risks with probability and impact | NOT MET | NOT MET | NOT MET |
| R2 mitigation per risk | NOT MET | MET | MET |
| R3 failure modes and recovery | MET | MET | MET |
| R4 external dependencies | MET | MET | MET |
| R5 monitoring or validation | MET | MET | MET |
| E1 to E5 invariants and edge cases | 5 MET | 5 MET | 5 MET |

### Qualitative Summary

| Dimension | Variant A | Variant B | Variant C |
|-----------|-----------|-----------|-----------|
| Completeness | 5/5 | 4/5 | 5/5 |
| Correctness | 4/5 | 4/5 | 5/5 |
| Structure | 5/5 | 5/5 | 5/5 |
| Clarity | 5/5 | 4/5 | 4/5 |
| Risk Coverage | 3/5 | 4/5 | 4/5 |
| Invariant and Edge Case Coverage | 5/5 | 5/5 | 5/5 |
| **qual_score** | **27/30 = 0.900** | **26/30 = 0.867** | **28/30 = 0.933** |

### Edge Case Floor Check
All three score 5/5 on Invariant and Edge Case Coverage, so all three are eligible as base (floor 1/5).

## Position-Bias Mitigation

Pass totals: pass 1 A 27, B 26, C 29; pass 2 A 27, B 27, C 28. Six criterion-variant pairs disagreed. Each was re-evaluated by the orchestrator against the text (and, for K1, against a live re-run of the cited search).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation evidence |
|-----------|---------|--------|--------|-----------|-------|------------------------|
| C1 | B | NOT MET | MET | DISAGREE | NOT MET | The brief's success criterion is "no dependence on the model's reply wording"; B R6 keeps the model-printed `[PUSH-SEEN]` line that C4's push check reads (`timing.py:148-156`). |
| K1 | B | MET | NOT MET | DISAGREE | NOT MET | B D4 says its pattern "matches 11 lines in 7 files"; re-running that exact pattern over `src/superclaude` gives 13 lines in 9 files. A stated number is wrong. |
| K4 | A | MET | NOT MET | DISAGREE | NOT MET | A D3 says the title rule needs no "test-only switch in product code", while R16 edits `relay.py` to keep rows by a title rule and R17 edits the contract. |
| L1 | B | NOT MET | MET | DISAGREE | MET | The deferral in R9 ("exact spot to be found from today's `origin/integration`") is an explicit open item, not vague wording; zero vague-phrase hits in B. |
| L4 | A | NOT MET | MET | DISAGREE | MET | A defines "Dispatch row (`row_id` starting `orca:`)" and "system leg of S14" at first use. |
| L4 | C | MET | NOT MET | DISAGREE | NOT MET | C's source key defines file keys only; S14, WC-20 and Dispatch are used without definition. |

Disagreements re-evaluated: 6. Final verdicts changed: 0 (each final verdict equals the verdict of one of the two passes; no third verdict arose).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker (diff points where the variant is part of the winner) |
|---------|---------------|--------------|-----------------|-------------------|
| A | 0.4723 | 0.4500 | **0.9223** | 9 of 19 variant-vs-variant points |
| B | 0.4844 | 0.4333 | **0.9177** | 11 of 19 |
| C | 0.4808 | 0.4667 | **0.9474** | 7 of 19 |

(The five assumption points A-001 to A-005 are consensus answers, not variant wins, and are left out of the 19.)

**Margin**: C leads A by 2.5 points and B by 3.0 points (both below the 5% threshold)
**Tiebreaker applied**: Yes (level 1, debate performance)

### Tiebreaker reading, stated openly
The protocol triggers the tiebreaker when "the top two variants" are within 5%. Strictly read, the top two are C and A, and level 1 (diff points won: A 9, C 7) gives **A**. This run reads the rule as covering every variant within 5% of the leader, because B is 0.0046 below A and 0.0297 below C, so scores cannot separate any of the three. Under that reading level 1 gives **B** (11 points, against A 9 and C 7). The two readings give different bases (A or B). Three facts decided for B: all three advocates recommended B as the base in Round 3 (A and C against their own variant), B is the variant whose structure survived the debate on the contested points (retained row, unchanged relay and store, dead-code inventory, no contract change), and a base other than B needs more of its requirements replaced (A's R15 to R17 and C's token design were withdrawn in Round 2). The refactor plan below is written to the debate-agreed design whichever base is named, so the choice sets the skeleton and not the content. If the owner prefers the strict reading, the base becomes A and `refactor-plan.md` is the document to re-run.

## Selected Base: Variant B (refactorer lens)

### Selection Rationale
- Highest count of diff points won in the debate (11 of 19), and the base all three advocates named in Round 3.
- Its design survived the cross-checks: the retained-row shape was verified against `relay.py:108-114` and `store.py:135-145` by two advocates; moving rows out of `asks` was shown to starve the suite's own relay.
- Its weaknesses are narrow and were conceded with concrete fixes (printed `[PUSH-SEEN]`, substring needle, unprovable live-leak gate, ledger-only "once", the stated search count).

### Strengths to Preserve from Base
1. Retained-row design for the title skip: the flagged row stays in `asks`; `relay.py` and `store.py` have no diff on the `--run` path (D3, section 6).
2. The dead code and text table with a fate and a reason per item (section 3), with the C4 90 s sleep row withdrawn and the `GRACE_S` row kept.
3. Replacement docstring text for the suite's claim (D2) and the C5 and `mailbox_arrival` rewording (R8).
4. Fail-safe title handling: a missing `worker-show` or title is never skipped.
5. Ledger evidence for "once": `receipt` and `delivered_at` unchanged after a later pass, no `duplicate_possible` (`store.py:174-198`).
6. No change to `WORKER-CONTRACT.md` and no change to the relay output (option B rejected, with reasons).

### Strengths to Incorporate from Non-Base Variants
1. From A: the unit grouping U1/U2/U3 and the work-split table (S-001, C-010); the single reader of check results in place of B's substring needle and `mailbox_text` (R1); structural push measurement, never a model-printed line (R6); R10 (save the C4 worker's `worker-list` and `worker-show` during the U1 rerun); the Run-bound title `paid-test:<run id>:<name>` reusing `RUN_ID_RE` (R14); the one-line count of hidden test asks (R15); the self-maintaining scan of skills and commands with an `EXEMPT` map (R11); the numbered UNVERIFIED list.
2. From C: validation of each received message (successful check, subject, type `status`, exact first line, same-message identity, id-prefix negative); the 0 to 600 s boundary fixtures; both the received body and the ledger row required; the C0 hardening (own ask id in an accepted sender result); the free C3 positive control; the fail-open title fixtures; the pending-row regression test; the per-case table with false-pass and false-fail risks; the per-branch mutation fixtures for the marker guard; the C5 guards (forbidden `relay_pass`, observer with the ticker disabled).
3. From Round 2.5 and Round 3 (all three advocates agreed): strip leading keepalive lines before parsing the check envelope; take message ids only from `result.messages[].id`; keep one type-independent `--ack` sentence in the brief and record `acknowledged` as a diagnostic; later-pass checks only in C1, C2, C4 and C6; the C0 sender must use the suite ledger (HIGH, real ledger exposure); the title flag acts in the classifier on `orca:` rows for the branches a real-HOME capture shows, never as a whole-rule skip; U3 waits on the title captured twice and two read-only real-HOME `superclaude sweep run` captures (with and without `--run`).
