# Base Selection: two reviewer cards (second review, regenerated plan TASK-WF-designSpecR1-20261222-230129)

## Metadata

- Candidates (input order): `reviewer-1-card` (variant 1, analyzer on the sonnet class, `variant-1-original.md`) and `reviewer-2-card` (variant 2, qa on the haiku class, `variant-2-original.md`).
- Source: the plan under review and its spec, `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/source.md` (spec plus the closing Revision 1 section).
- Inputs to this step: both cards, `diff-analysis.md`, the Round 1 and Round 2 debate files, `invariant-probe.md`, `quant-scores.json`, `scoring-pass1.json`, `scoring-pass2.json`, `reconcile-output.json`, `candidate-inputs.json`, `scoring-record.json`.
- Debate result entering this step: 17 of 20 points agreed after Round 2 (85.0 percent; threshold 80 percent), every taxonomy level covered; three points stayed split (C-013, X-003, A-002).
- Invariant gate: Round 2.5 found 4 HIGH unaddressed items (INV-005, INV-006, INV-007, INV-022). They do not change the ranking below; they are resolved in the refactor plan.
- Judges: the two qualitative passes and the reconciliation ran on the opus class; both advocates ran on the sonnet class, so the judge class differs from every debater.

## Quantitative Scoring (50% weight)

Computed by `/tmp/ic-1099-quant2.py` (stdlib only, deterministic; the printout is in `quant-scores.log`, the numbers in `quant-scores.json`). The source requirements are the six acceptance ids of issue 1099.

| Metric | Weight | reviewer-1-card | reviewer-2-card | How it was computed |
|--------|--------|-----------------|-----------------|---------------------|
| Requirement coverage (RC) | 0.30 | 0.6667 (4 of 6) | 0.8333 (5 of 6) | A requirement id counts when it appears anywhere in the card (V1: REQ-1099002, 003, 004, 006; V2: 001, 002, 003, 004, 006) |
| Internal consistency (IC) | 0.25 | 1.0000 (0 of 46) | 1.0000 (0 of 31) | 1 minus contradictions between claims inside the same card; none found (V1's summary-count mismatch and V2's header-versus-self-report mismatch were graded under CORR-4) |
| Specificity ratio (SR) | 0.15 | 1.0000 (38 concrete, 0 vague) | 1.0000 (21 concrete, 0 vague) | Concrete statements over concrete plus vague ones |
| Dependency completeness (DC) | 0.15 | 1.0000 (1 of 1) | 1.0000 (no internal reference) | Bare `F<number>` references in the summary resolve to a finding of the same card; an empty set loses nothing |
| Section coverage (SC) | 0.15 | 1.0000 (2 of 2) | 1.0000 (2 of 2) | Level-2 sections over the maximum of both cards |
| **quant_score** | | **0.9000** | **0.9500** | 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC |

Limits of this layer: it measures presence and form, not whether a finding is true; RC rewards a card for naming more requirement ids.

## Qualitative Scoring (50% weight) and Position-Bias Mitigation

Two independent full evaluations of all 30 criteria for both cards: pass 1 in input order, pass 2 in reverse order. Both evaluators were given the same instruction: apply a criterion to a reviewer card by its nearest equivalent (risks are the risks of the reviewed plan the card names, mitigation is the fix or check it asks for), a criterion with no equivalent is NOT MET, and the facts the debate established count for CORR-1, CORR-2 and CORR-5.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| RISK-4 | reviewer-1-card | MET | NOT MET | disagree | MET |
| COMP-1 | reviewer-2-card | NOT MET | MET | disagree | MET |
| CORR-2 | reviewer-2-card | NOT MET | MET | disagree | MET |
| CORR-5 | reviewer-2-card | NOT MET | MET | disagree | MET |
| RISK-4 | reviewer-2-card | MET | NOT MET | disagree | NOT MET |
| all other 55 criterion and card pairs | both | same | same | agree | as passed |

- Disagreements found: 5 of 60 criterion and card pairs, each re-evaluated with both pieces of evidence by a third evaluation whose verdict is final.
- The re-evaluation confirmed pass 1 once (reviewer-1-card RISK-4) and pass 2 four times.
- The generated block below carries every one of the 30 criteria for both cards with the final claim, evidence and verdict; it is the only place where the scoring cells are written.

