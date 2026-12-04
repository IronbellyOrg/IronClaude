# Base Selection Report

Blind labels: Variant A, Variant B, Variant C. Model identities are kept out of this report until the base is chosen.

## Quantitative Scoring (50% weight)

Method note: these five metrics were counted by hand by the orchestrator from the variant text. They are indicative, not script output, and the protocol's "deterministic" wording does not apply to them. The requirement list is the 11 items of the seed brief (R1 duty after closeout; R2 no release while a hand-back may be sent; R3 no stop or abandon; R4 project and Run scope; R5 repeat safety; R6 retention reason persisted; R7 consent choice with effects; R8 closeout never controls terminals; R9 negative tests; R10 fixture Run accounting; R11 reuse of existing Orca operations, no new watcher or CLI).

| Metric | Weight | Variant A | Variant B | Variant C |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage | 0.30 | 1.000 (11 of 11) | 0.909 (10 of 11; no fixture-Run accounting test, R10) | 1.000 (11 of 11) |
| internal_consistency | 0.25 | 0.967 (1 contradiction in about 30 claims: X-006) | 0.929 (2 in about 28: X-005, X-007) | 0.923 (2 in about 26: Q5 unreachable, Q3 deadlock) |
| specificity_ratio | 0.15 | 0.93 | 0.92 | 0.78 (words such as "meaningful", "relevant") |
| dependency_completeness | 0.15 | 0.95 | 0.90 (cites test helpers it did not read) | 0.95 |
| section_coverage | 0.15 | 1.000 (5 of 5) | 1.000 | 1.000 |
| **quant_score** | | **0.974** | **0.928** | **0.940** |

## Qualitative Scoring (50% weight) - Additive Binary Rubric

The 30 criteria (6 dimensions of 5) were scored with claim, evidence and verdict. The per-criterion tables with evidence are on disk: pass 1 in `debate/pass1-forward.md` (orchestrator, order A, B, C) and pass 2 in `debate/pass2-reverse.md` (independent evaluator, order C, B, A). The table below shows the final verdicts after the disagreement re-evaluation in the next section.

| Dimension | Variant A | Variant B | Variant C | Where the variants lost points |
|-----------|-----------|-----------|-----------|--------------------------------|
| Completeness (5) | 5 | 5 | 5 | |
| Correctness (5) | 4 | 3 | 3 | CR4 contradictions (all three); CR1 B (149 vs 175, classifier misread); CR2 C (Closure rule unreachable, retention needs an unverified operation) |
| Structure (5) | 5 | 5 | 5 | |
| Clarity (5) | 5 | 5 | 4 | CL1 C ("meaningful", "relevant" without a test) |
| Risk Coverage (5) | 5 | 3 | 5 | RK2 B (no mitigation for unverified behaviour); RK3 B (no way to retry after a failed release) |
| Invariant & Edge Case Coverage (5) | 4 | 5 | 5 | IV1 A (no empty, several or paged read handling in the variant) |
| **qual_score** | **28/30 = 0.933** | **26/30 = 0.867** | **27/30 = 0.900** | |

### Edge Case Floor Check

Every variant scores at least 4 of 5 on Invariant & Edge Case Coverage, so none is below the 1 of 5 floor and all three are eligible as base.

## Position-Bias Mitigation

Pass 1 scored in order A, B, C (orchestrator). Pass 2 scored in reverse order C, B, A by a separate evaluator that was given the rubric and the three blind variants and did not see pass 1, the debate or the diff analysis. The two passes agreed on 85 of the 90 criterion-variant pairs (30 criteria times 3 variants) and disagreed on 5. Each was re-evaluated against the text and the re-evaluation is final.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation |
|-----------|---------|--------|--------|-----------|-------|---------------|
| CR4 no internal contradictions | B | NOT MET | MET | DISAGREE | NOT MET | B recommends the shared yes while its Risks section calls that choice "the main argument" for a different answer; B's own advocate conceded the tension (X-005) |
| CR4 no internal contradictions | C | NOT MET | MET | DISAGREE | NOT MET | C's Q5 requires a `handed-off` handoff, yet its FR-2 matches the Dispatch through that handoff; a `handed-off` handoff has no work-agent Dispatch yet (lines 425-435) |
| CL2 concrete rather than abstract | C | NOT MET | MET | DISAGREE | MET | C's requirements name concrete states and actions (reread, readback of `released`); its vague wording is already penalised under CL1 |
| RK2 mitigation for each risk | B | NOT MET | MET | DISAGREE | NOT MET | B's risk about unverified release behaviour carries only an UNVERIFIED flag, no mitigation |
| RK3 failure modes and recovery | B | MET | NOT MET | DISAGREE | NOT MET | B's failed release is reported once and never retried, with no route to try again; A needs a new yes, C rereads before any retry |

Disagreements re-evaluated: 5
Final verdicts that differ from pass 1: 2 (CL2 for C, RK3 for B). Final verdicts that differ from pass 2: 3 (CR4 for B, CR4 for C, RK2 for B).
The first pass read the same text more strictly than the second; the second evaluator also could not check claims about files it was told not to open (closeout line 76, the test file), and counted none of them against any variant.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| A | 0.487 | 0.467 | **0.954** | 23 of 27 points won or shared |
| B | 0.464 | 0.433 | **0.897** | 4 of 27 (all shared except C-012) |
| C | 0.470 | 0.450 | **0.920** | 3 of 27 (all shared) |

**Margin**: A over C is 0.034 (3.4 points), below the 0.05 threshold.
**Tiebreaker applied**: Yes, level 1 (debate performance). Variant A won or shared the top place on the most diff points in the scoring matrix of `debate-transcript.md` (23 against C's 3; the three points settled by a conceded self-contradiction, X-005 to X-007, count for no one), so A is the base. Level 2 and level 3 were not needed.

## Selected Base

### Selected Base: Variant A (opus:architect)

The blind labels are revealed only now: Variant A = `opus:architect`, Variant B = `sonnet:refactorer`, Variant C = `haiku:qa`.

### Selection Rationale

- Highest combined score (0.954) and the only variant with no factual error and no unreachable rule: its citations (README lines 18 and 20, `classify.py` 584, contract lines 439-457, test helpers at 5225-5259 and `closeout.md` line 76) all checked true.
- Both sources of risk the debate found in the other variants were absent from A: B's miscount and mis-cited README rows, and C's rule that cannot be met for a work agent.
- A gives the most testable shape: one home for the duty, closed marks and reasons, a seam for the owner's open consent choice, and the fixture test that matches the issue's acceptance wording.
- A's two known defects were conceded by its advocate and have a concrete fix (X-006 narrowing of the accounting scope; the missing zero-or-several rule and reread).

### Strengths to Preserve from Base

1. One new sub-bullet "Terminal settlement" before Cleanup, with every later sentence referring to it by name (FR-1).
2. Closed vocabularies: marks and reasons, so tests can check that nothing else appears (U-001).
3. The extension seam for the owner's open consent choice (FR-13), widened as INV-008 requires.
4. Per-Dispatch marks; match on Dispatch id and never on the handle.
5. Tests tied to `_post_merge_block`, `_PM_PHRASES` and `_PM_ORDER`, plus the fixture accounting test (U-003) and the `closeout.md` line 76 unchanged test.

### Strengths to Incorporate from Non-Base Variants

1. From Variant B: release nothing on zero or several matching rows and tell the person once (FR-4); archive-style stop rules are NOT copied (X-004 was conceded); honest statement that the rule stops new strays and does not clear the existing backlog of 76 reclaimable rows (U-004); negative-scan test that the new text has no stop, abandon or terminal close as an action (U-005); Closure clause unchanged test.
2. From Variant C: exact-target consent wording; freshness reread just before release and read-before-retry after an interruption; fail-closed paging; the evidence that a completed Task is not proof of done (closeout completes the Dispatch's Task whatever the verdict, closeout skill line 66; classifier "could not determine"); "locally retained" versus "Orca-confirmed retained" wording; `identity-uncertain` reason; mutation ideas (blank reasons, local-note-only success, success on command return alone); restart-with-missing-worktree test (U-006, U-007, U-008).
3. From the debate: a `terminal-pending` mark set with the cleanup-pending mark and cleared only by a final mark (A-004); an asked question stays waiting and a later exact yes still releases; accounting counts only rows whose issue reached an eligible closeout, with a separate outside-scope count (X-006 fix).
4. From the invariant probe, as new requirements not debated: the five HIGH items INV-001, INV-004, INV-005, INV-014, INV-016, and the MEDIUM items INV-002, INV-007, INV-008, INV-009, INV-010, INV-011, INV-013.
