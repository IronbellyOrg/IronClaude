# Base Selection Report

Variants (blind labels): A = variant-1 (architect lens), B = variant-2 (analyzer lens), C = variant-3 (backend lens). The files `variant-1-opus-architect.md`, `variant-2-opus-analyzer.md` and `variant-3-haiku-backend.md` hold the agent specs behind the labels; they were withheld from the advocates and evaluators (`--blind`).

## Quantitative Scoring (50% weight)

Computed by the orchestrator from the variant texts. Source requirements for RC are the five success criteria of the seed brief (dataset with clock rules; per-class distributions with n and thin evidence; claim proposal covering breakdown, subsystem, scout guess and 16-hour line; back-test design with frozen sample and pre-fixed acceptance; plan consistent with #774, #772, #773, #899, #572, #918, #923, #930). Claim counts for IC are my own tally of about 40 falsifiable statements per variant; they involve judgement and are not machine-checked.

| Metric | Weight | Variant A | Variant B | Variant C |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage | 0.30 | 1.00 (5 of 5) | 1.00 (5 of 5; related issues are in Risks and Launch sections) | 1.00 (5 of 5; related issues are in consumer obligations and launch) |
| internal_consistency | 0.25 | 0.975 (1 contradiction in about 40 claims: estimator may read "comments" while D-5 withholds size lines) | 0.950 (2: E-A or E-B left open; replay checkout against the worktree rule) | 0.925 (3: `unavailable hours` against FR-6; project-relative table against installed use; median-as-total against keeping the hours-coupled rubric) |
| specificity_ratio | 0.15 | 0.90 | 0.93 | 0.85 ("approved", "owner-approved" without values) |
| dependency_completeness | 0.15 | 0.97 | 0.97 | 0.94 (ledgers named but not all defined) |
| section_coverage | 0.15 | 1.00 (10 H2) | 1.00 (10 H2) | 1.00 (10 H2) |
| **quant_score** | | **0.974** | **0.973** | **0.950** |

## Qualitative Scoring (50% weight): Additive Binary Rubric

Two independent evaluations of the 30 criteria with Claim-Evidence-Verdict: pass 1 in input order A, B, C by the orchestrator (`qual-pass1.md`, evidence per row); pass 2 in reverse order C, B, A by a separate evaluator that read no debate file (`qual-pass2.md`, evidence per row). The rows with their quoted evidence are in those two files; the table below gives the final verdict per criterion after resolving disagreements (next section). The sixth dimension, Invariant and Edge-Case Coverage, is included (6 dimensions, 30 criteria).

| Criterion | A | B | C |
|---|---|---|---|
| C1 covers all explicit requirements | 0 | 0 | 0 |
| C2 edge cases and failures | 1 | 1 | 1 |
| C3 dependencies | 1 | 1 | 1 |
| C4 success criteria | 1 | 1 | 1 |
| C5 out of scope | 1 | 1 | 1 |
| **Completeness** | **4/5** | **4/5** | **4/5** |
| K1 no factual errors | 1 | 1 | 0 |
| K2 feasible | 1 | 1 | 0 |
| K3 consistent terms | 1 | 1 | 0 |
| K4 no contradictions | 1 | 1 | 1 |
| K5 supported claims | 1 | 1 | 1 |
| **Correctness** | **5/5** | **5/5** | **2/5** |
| S1 ordering | 1 | 1 | 0 |
| S2 hierarchy | 1 | 1 | 1 |
| S3 separation | 1 | 1 | 0 |
| S4 navigation | 1 | 1 | 0 |
| S5 conventions | 1 | 1 | 1 |
| **Structure** | **5/5** | **5/5** | **2/5** |
| L1 unambiguous | 1 | 1 | 0 |
| L2 concrete | 1 | 1 | 1 |
| L3 one purpose | 1 | 1 | 0 |
| L4 terms defined | 0 | 0 | 0 |
| L5 actionable | 1 | 1 | 1 |
| **Clarity** | **4/5** | **4/5** | **2/5** |
| R1 risks with probability and impact | 0 | 0 | 0 |
| R2 mitigation per risk | 0 | 1 | 0 |
| R3 failure and recovery | 1 | 1 | 1 |
| R4 external dependencies | 1 | 1 | 1 |
| R5 monitoring | 1 | 1 | 1 |
| **Risk Coverage** | **3/5** | **4/5** | **3/5** |
| E1 collection boundaries | 1 | 1 | 1 |
| E2 state across boundaries | 1 | 1 | 1 |
| E3 guard conditions | 1 | 1 | 1 |
| E4 count divergence | 1 | 1 | 1 |
| E5 interaction effects | 1 | 1 | 1 |
| **Invariant and Edge-Case Coverage** | **5/5** | **5/5** | **5/5** |

### Qualitative Summary

| Dimension | A | B | C |
|-----------|---|---|---|
| Completeness | 4/5 | 4/5 | 4/5 |
| Correctness | 5/5 | 5/5 | 2/5 |
| Structure | 5/5 | 5/5 | 2/5 |
| Clarity | 4/5 | 4/5 | 2/5 |
| Risk Coverage | 3/5 | 4/5 | 3/5 |
| Invariant and Edge-Case Coverage | 5/5 | 5/5 | 5/5 |
| **qual_score** | **26/30 = 0.867** | **27/30 = 0.900** | **18/30 = 0.600** |

### Edge Case Floor Check

Floor: at least 1 of 5 on Invariant and Edge-Case Coverage. A 5/5, B 5/5, C 5/5: all eligible as base. The floor is not suspended.

## Position-Bias Mitigation

Disagreements between pass 1 and pass 2, with the re-evaluation of each (both passes' evidence weighed; the re-evaluation verdict is final):

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation evidence |
|---|---|---|---|---|---|---|
| C1 | A | MET | NOT MET | DISAGREE | NOT MET | The seed constraints include "never stage `.claude/` or `.dev/issues/`" and "PR target is the fork only"; A's FR-28 covers sync-dev and source paths only |
| L4 | A | MET | NOT MET | DISAGREE | NOT MET | "Jev", "Wave 4" and "T1 to T2 fallback" are used without definition |
| C1 | B | MET | NOT MET | DISAGREE | NOT MET | Same missing constraints; B's FR-12 covers the source path rule only |
| L4 | B | MET | NOT MET | DISAGREE | NOT MET | "Jev", "METR", "Wave 4" undefined |
| R2 | B | NOT MET | MET | DISAGREE | MET | Each listed risk has a control in the text: FR-6 (small sample), FR-4 (parallel agents), FR-22 (conflicts), the wall-clock measure (thin coverage), D3 and D5 (circular classes) |
| C1 | C | MET | NOT MET | DISAGREE | NOT MET | Same missing constraints |
| K1 | C | NOT MET | MET | DISAGREE | NOT MET | Borderline. C says its #930 obligation "comes from the seed", but the story file names the plan task count as #930's interim source; the fields `pipeline_level` and `launch_status` do exist (`SKILL.md:124,131`). Attribution is wrong, so NOT MET |
| K2 | C | NOT MET | MET | DISAGREE | NOT MET | `unavailable hours` sends bugs to `worktree` first (`refs/claim.md:82`, pinned at `test_issue_protocol.py:905-907`); C withdrew it in Round 2 |
| K3 | C | MET | NOT MET | DISAGREE | NOT MET | "exclusion ledger" and "rejection ledger" for one thing; only `rejects.jsonl` is defined |
| K4 | C | NOT MET | MET | DISAGREE | MET | FR-6 rejects malformed numbers, but `unavailable` is a defined enum value; the hours-coupled rubric is held open, not contradicted |
| S1 | C | MET | NOT MET | DISAGREE | NOT MET | Clock start, end and active time are defined in the last section, after the fields that use them |
| S3 | C | MET | NOT MET | DISAGREE | NOT MET | "Back-test and operations" carries five concerns |
| L1 | C | MET | NOT MET | DISAGREE | NOT MET | "where applicable"; "bound retries in the approved operations policy" names no bound |
| L2 | C | NOT MET | MET | DISAGREE | MET | The data contract table names every field, type and enum |
| L3 | C | MET | NOT MET | DISAGREE | NOT MET | Same section carries five purposes |
| L4 | C | MET | NOT MET | DISAGREE | NOT MET | "Wave 5", "Full" and "Clay" undefined |

Agreements (all other criterion and variant pairs, 74 of 90): the pass-1 and pass-2 verdicts matched.
Disagreements re-evaluated: 16 (A 2, B 3, C 11).
Final verdicts that differ from pass 1: 14 (A 2, B 3, C 9). Final verdicts that differ from pass 2: 2 (both C: K1, K2).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| A (architect) | 0.487 | 0.433 | **0.921** | 6 points won of 32 (18.8%) |
| B (analyzer) | 0.487 | 0.450 | **0.937** | 2 points won of 32 (6.3%) |
| C (backend) | 0.475 | 0.300 | **0.775** | 0 points won |

Points won outright in the Step 2 scoring matrix: A took S-002, S-003, S-004, C-012, X-002, X-004; B took C-005 and C-013; C took none; the rest were merges.

**Margin**: A and B differ by 0.016 (1.6%), below the 5% threshold. C trails both by more than 14%.
**Tiebreaker applied**: Yes. Level 1 (debate performance): A won 6 points and B won 2, a gap of 12.5 percentage points, above 5%, so Level 1 decides: Variant A is the base. (B scored higher on the arithmetic, so this choice rests on the tiebreaker, not on the score.)

## Selected Base: Variant A (opus:architect)

### Selection Rationale

A and B are close on content; A wins the debate-performance tiebreaker (6 outright points to 2) and supplied the structure the other variants and the advocates adopted: the five-part model with one-way data flow, the Wave 5 step 3 label that keeps the pinned order test passing, the grep-testable anchoring rule, and the `git show` replay that follows the worktree rule. The Round 3 resolutions amended A's rules heavily (shadow-until-switch, an estimate agent without Bash, the registry in the repository), and A's advocate made those amendments, which a merge onto A's skeleton absorbs without restructuring. B's lead in arithmetic comes from risk mitigations and a slightly higher internal-consistency score. C trails on correctness, structure and clarity.

### Strengths to Preserve from Base

1. P1-P5 component model with a "Changes when" column (A section 1).
2. Source adapters and the stub-adapter test (section 2, FR-5).
3. Definitions in their own file because Wave 4 text reveals the routing outcome (section 4, D-11).
4. Wave 5 step 3 label and the edit-last order (section 6, FR-19 to FR-22).
5. Interactions table, one row per issue (section 8).
6. 28 grouped, testable requirements and numbered decisions D-1..D-11.
7. `git show` replay and the refusal guard (FR-24).

### Strengths to Incorporate from Non-Base Variants

1. From B: the measured root causes RC1-RC5 with their caveats (the recount in B's Round 2: 9 of 10 real claims, 28 of 51 against claim-to-close), the `updatedAt` re-claim flag, the three PR-link channels, the pre-registered acceptance rule with margin M and a null outcome, the both-sides-of-16 table, and the `piece` fields (subsystem id and kind).
2. From C: the record contract (schema version, canonical key, quality flags, source hashes, rejects ledger, deterministic bytes), null authoritative hours on partial coverage, no escalation of a launched agent on re-claim, duplicate and legacy summary tests.
3. From the debate (Rounds 2 and 3): the converged rules D1-D8 and the resolutions of INV-001..INV-040, including the estimate agent without Bash plus a per-agent tool guard, the registry in the repository with `ignore` and `restates`, shadow-only new lines until one switch commit, prospective evaluation as primary, and the owner-decision list.
