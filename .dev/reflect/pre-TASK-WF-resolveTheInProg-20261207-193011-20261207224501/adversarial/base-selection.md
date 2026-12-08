# Base Selection

Variants: V1 = reviewer-1 analyzer card (opus class, variant-1-original.md); V2 = reviewer-2 qa card (haiku class, variant-2-original.md). Judge: orchestrator main session (sonnet class, a different class from both debaters) for the quantitative layer and the combination; qualitative scoring by an adv-s3-scorer agent (sonnet class, read-only; it returned text and the orchestrator persisted it). The judge class equals the executor class; that collision is recorded in the report.

## Quantitative Scoring (50% weight)

Computed by /tmp/ironclaude-reflect-quant.py (deterministic regex counts, `uv run --no-project python -I`) for RC, SR and SC; IC and DC are manual and say so.

| Metric | Weight | V1 | V2 | Computation |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 1.0000 | 1.0000 | INF-001..015 ids present in each card: 15/15 both |
| Internal consistency (IC) | 0.25 | 1.0000 | 1.0000 | MANUAL: no intra-card contradiction found in either card (V1's wrong claim about test :96 is a false statement against the repo, not an internal contradiction; the scorer's K1 captures it in the qualitative layer) |
| Specificity ratio (SR) | 0.15 | 1.0000 | 0.9894 | concrete 216 vs vague 0 (V1); concrete 93 vs vague 1 (V2) |
| Dependency completeness (DC) | 0.15 | 1.0000 | 1.0000 | MANUAL: internal references resolve (PLAN, [PLAN]/[SRC] defined in headers; INF ids, finding numbers present) |
| Section coverage (SC) | 0.15 | 1.0000 | 1.0000 | H2 count 3 and 3 |
| **quant_score** | | **1.0000** | **0.9984** | (RC 0.30)+(IC 0.25)+(SR 0.15)+(DC 0.15)+(SC 0.15) |

## Qualitative Scoring (50% weight): additive binary rubric, dual pass

Source: the scorer's three returned chunks (A = V1, B = V2). Pass 1 order A,B; pass 2 order B,A; disagreements re-evaluated once with both pieces of evidence (final). Evidence strings abbreviated by the scorer to at most 12 words.

| Criterion | V1 p1 | V1 p2 | V1 final | V1 evidence | V2 p1 | V2 p2 | V2 final | V2 evidence |
|---|---|---|---|---|---|---|---|---|
| C1 | 1 | 1 | 1 | all INF-001..015 in Coverage | 1 | 1 | 1 | all INF-001..015 in Coverage |
| C2 | 1 | 1 | 1 | git add clears unmerged state, markers remain | 1 | 1 | 1 | keeping integration block passes named checks |
| C3 | 1 | 1 | 1 | Makefile:13/48/166, test_worker_contract.py:4654, hook :32 | 1 | 0 | 1 | cites confirmation test :89-96; make targets unnamed |
| C4 | 1 | 1 | 1 | FAIL; "Fix: T1.AC3 adds ... no markers remain" | 1 | 1 | 1 | FAIL; "Add explicit resolution instructions and acceptance checks" |
| C5 | 0 | 0 | 0 | no out-of-scope or not-verified statement | 1 | 1 | 1 | "No commands or tests were run"; not a completed resolution |
| K1 | 1 | 0 | 0 | says :96 met by WC-17 alone; string only at :478 | 1 | 1 | 1 | :458/:478/:481, test :89-96, matrix rows all verified |
| K2 | 1 | 1 | 1 | marker grep, byte compare, scoped assertion feasible | 1 | 1 | 1 | coordinator-clause checks feasible |
| K3 | 1 | 1 | 1 | Blocking/Medium/Note, hunk, PLAN used consistently | 1 | 1 | 1 | [PLAN]/[SRC] and grades consistent |
| K4 | 1 | 1 | 1 | no contradiction found | 1 | 1 | 1 | INF-004 partial matches finding 1 |
| K5 | 1 | 0 | 1 | every finding cites file:line (error scored in K1) | 1 | 1 | 1 | each finding cites lines; matrix span checked |
| T1 | 1 | 1 | 1 | grade-ordered findings, coverage, verdict | 1 | 1 | 1 | findings, coverage, verdict |
| T2 | 1 | 1 | 1 | H1 then ## Coverage/Verdict/Confidence | 1 | 1 | 1 | H1 then ## Coverage/Verdict |
| T3 | 1 | 1 | 1 | findings, verified claims, coverage separate | 1 | 1 | 1 | findings, coverage, verdict separate |
| T4 | 1 | 1 | 1 | numbered rows, INF ids, "(finding 1)" cross-refs | 1 | 1 | 1 | numbered rows, INF ids, [PLAN] line refs |
| T5 | 1 | 1 | 1 | table: grade, location, evidence, affected action | 1 | 1 | 1 | same columns, coverage, verdict |
| L1 | 1 | 1 | 1 | names exact clauses, lines, files | 1 | 1 | 1 | names exact sentences and lines |
| L2 | 1 | 1 | 1 | quotes production sentences verbatim | 1 | 1 | 1 | paraphrases sentences, gives line numbers |
| L3 | 1 | 1 | 1 | each section has one clear purpose | 1 | 1 | 1 | each section has one clear purpose |
| L4 | 1 | 0 | 1 | "PLAN" defined in header; INF, H1-H10 not | 1 | 1 | 1 | [PLAN]/[SRC] defined; INF, WC-3 not |
| L5 | 1 | 1 | 1 | expected resolution; names T1.AC1/AC3/T2.AC1 edits | 1 | 1 | 1 | add instructions and checks; template row lacks fix |
| R1 | 1 | 1 | 1 | five findings, each with named impact | 0 | 0 | 0 | two plan risks; third is matrix accounting |
| R2 | 1 | 0 | 0 | findings 3 and 4 give no fix | 0 | 0 | 0 | findings 2 and 3 give no fix |
| R3 | 1 | 1 | 1 | integration whole drops hunk-2 clauses; production drops 38 lines | 1 | 0 | 1 | one failure mode (additions lost), fix named |
| R4 | 1 | 1 | 1 | pre-commit hook outside plan; top-level commit job | 1 | 0 | 0 | only template reference; no external failure named |
| R5 | 1 | 1 | 1 | marker grep, byte compare, scoped assertions | 1 | 1 | 1 | acceptance checks for coordinator clauses |
| E1 | 1 | 1 | 1 | "TWO conflict hunks, not one" | 1 | 1 | 1 | plan omits "second conflict" hunk |
| E2 | 1 | 1 | 1 | staging clears unmerged state; verify-sync skips plugins | 0 | 0 | 0 | no index/worktree or mirror interaction |
| E3 | 1 | 1 | 1 | T1.AC3 passes with markers; "except" wording | 1 | 1 | 1 | named checks pass while additions lost |
| E4 | 1 | 1 | 1 | two hunks vs one; brief repeats mistake | 1 | 1 | 1 | second conflict omitted by plan |
| E5 | 1 | 1 | 1 | integration Completion wins over unchanged base | 1 | 0 | 0 | only "preserving integration's expanded duties" |

Qualitative summary (final): Completeness V1 4 / V2 5; Correctness 4 / 5; Structure 5 / 5; Clarity 5 / 5; Risk coverage 4 / 2; Invariant and edge-case 5 / 3. **qual_score V1 = 27/30 = 0.9000; V2 = 25/30 = 0.8333.**

Edge-case floor check (needs at least 1/5): V1 5/5, V2 3/5; both eligible.

## Position-Bias Mitigation

Dual pass ran (A,B then B,A). Disagreements found: 9 (V1: K1, K5, L4, R2; V2: C3, R1, R3, R4, E5). Verdicts changed vs pass 1: 5 (V1: K1 1 to 0, R2 1 to 0; V2: R1 1 to 0, R4 1 to 0, E5 1 to 0). Verdicts equal to pass 2: V1 K1 and R2; V2 R1, R4, E5; K5, L4 (V1) and C3, R3 (V2) returned to 1. Method limit stated by the scorer: both passes ran over one shared set of live-file checks, so disagreements come from borderline interpretation, not different facts. The scorer's factual finding: V1's only factual error is finding 2(c) (:96 string only at :478); V2 had no factual error among the facts checked.

## Combined Scoring

| | quant (0.50) | qual (0.50) | variant_score |
|---|---|---|---|
| V1 | 1.0000 | 0.9000 | **0.9500** |
| V2 | 0.9984 | 0.8333 | 0.9159 |

Margin 3.41 percent (< 5 percent), so the tiebreaker applies.

Tiebreaker level 1 (debate performance, diff points won in the final Round 2 positions; draws not counted): V1 wins S-002, C-001 (mapping detail), U-001, U-003 (4 points); V2 wins U-002 and C-004 (restraint) (2 points); C-002 is a corrected split (V1 marker completion, V2 guard reach), counted for neither. V1 has more points: tiebreaker resolved at level 1.

## Selected Base: Variant 1 (reviewer-1 analyzer card, opus class)

Selection rationale: higher combined score (0.9500 vs 0.9159), more debate points (4 vs 2), 27/30 vs 25/30 on the rubric, a concrete clause-level resolution map (U-003), and the only independent marker-completion finding.

Strengths to preserve from the base: finding 1 with its resolution map and Completion-bullet three-way reasoning; the acceptance-check finding; the verified-correct claims list; coverage rows.

Strengths to incorporate from V2: the Augment-grounding coverage Note (U-002); V2's restraint on staging ("not required to be staged", conditional Medium); V2's partial-coverage calibration for INF-004/INF-008 (shared with V1 after rebuttal); V2's explicit "not a completed resolution / no commands or tests run" scope statement (rubric C5).

Corrections required in the base: finding 2(c) must be rewritten (the :96 phrase exists only at :478, so the existing test already fails if hunk 2 takes integration's side; what is unpinned is the :481 grant-row parenthetical and the :478 code-follow-up sentence); finding 4 "never staged" becomes "not required to be staged" (conditional Medium); finding 2(b) grade stays Blocking (Decision) per V2 (85) and V1 (70), with Medium as V1's recorded fallback.
