# Base Selection: two reviewer cards (pre-execution review of TASK-WF-designSpec-20261222-214430)

## Metadata

- Candidates (input order): `reviewer-1-card` (variant 1, analyzer on the sonnet class, file `variant-1-original.md`) and `reviewer-2-card` (variant 2, qa on the haiku class, file `variant-2-original.md`).
- Source: the plan under review and its spec, `.dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md`.
- Inputs to this step: both cards, `diff-analysis.md`, the Round 1 and Round 2 debate files, `invariant-probe.md`, `quant-scores.json`, `scoring-pass1.json`, `scoring-pass2.json`, `reconcile-output.json`, `candidate-inputs.json`, `scoring-record.json`.
- Debate result entering this step: 23 of 25 points agreed after Round 2 (92.0 percent; threshold 80 percent); every taxonomy level covered. Two points stayed split: S-001 (form of the cards) and C-008 (grade of the ledger-pin finding).
- Invariant gate: Round 2.5 found 3 HIGH unaddressed items (INV-010, INV-011, INV-016), all about how the blocking findings are repaired. They do not change the ranking below; they are carried into the refactor plan.
- Judges: the two qualitative passes and the reconciliation ran on the opus class; both advocates ran on the sonnet class, so the judge class differs from every debater.

## Quantitative Scoring (50% weight)

Computed by `/tmp/ic-1099-quant2.py` (stdlib only, deterministic; its full printout is in `quant-scores.log`, the numbers in `quant-scores.json`). The source requirements are the six acceptance ids of issue 1099 (REQ-1099001 to REQ-1099006).

| Metric | Weight | reviewer-1-card | reviewer-2-card | How it was computed |
|--------|--------|-----------------|-----------------|---------------------|
| Requirement coverage (RC) | 0.30 | 0.6667 (4 of 6) | 1.0000 (6 of 6) | A requirement id counts when it appears anywhere in the card. V1 names REQ-1099001, 002, 003, 006; V2 names all six, four of them only through the refs of its finding F8 |
| Internal consistency (IC) | 0.25 | 1.0000 (0 of 23) | 1.0000 (0 of 29) | 1 minus contradictions between claims inside the same card; the debate found no direct contradiction between two claims inside either card (V1 F7 and V2's two notes were graded under CORR-4 instead) |
| Specificity ratio (SR) | 0.15 | 1.0000 (21 concrete, 0 vague) | 1.0000 (14 concrete, 0 vague) | Concrete statements over concrete plus vague ones; no vague word of the protocol list occurs in either card |
| Dependency completeness (DC) | 0.15 | 1.0000 (17 of 17) | 1.0000 (no internal reference) | Bare `F<number>` references in the summary resolve to a finding of the same card; V2 has none, which scores 1.0 by the rule that an empty set loses nothing |
| Section coverage (SC) | 0.15 | 0.5000 (2 of 4) | 1.0000 (4 of 4) | Level-2 sections over the maximum of both cards |
| **quant_score** | | **0.8250** | **1.0000** | 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC |

Limits of this layer, stated so that nobody reads more into it than it holds: RC rewards V2 for listing all six requirement ids on its finding F8, which the debate found invalid (a verbatim acceptance block would fail the plan gate); SC rewards the number of headings, not their value. The layer does not measure whether a finding is true.

## Qualitative Scoring (50% weight) and Position-Bias Mitigation

Two independent full evaluations of all 30 criteria for both cards: pass 1 in input order (reviewer-1-card, then reviewer-2-card), pass 2 in reverse order. The criteria were applied to a reviewer card by their nearest equivalent (both evaluators were given the same instruction: risks are the risks of the reviewed plan the card names, mitigation is the fix or check it asks for, and a criterion with no equivalent in a card is NOT MET), with the facts that the debate established counting for CORR-1, CORR-2 and CORR-5.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| STR-4 | reviewer-2-card | NOT MET | MET | disagree | MET (re-evaluated with both pieces of evidence; the re-evaluation read the refs and citation ranges that pass 1 had missed) |
| all other 59 criterion and card pairs | both | same | same | agree | as passed |

- Disagreements found: 1 of 60 criterion and card pairs.
- Verdicts changed by the re-evaluation: 1 (the pass 1 verdict of STR-4 for reviewer-2-card).
- The generated block below carries every one of the 30 criteria for both cards with the final claim, evidence and verdict; it is the only place where the scoring cells are written.

