
**Scoring record validation**: `validate_scoring.py scoring-record.json --candidates candidate-inputs.json --report base-selection.md` exited 0; its output is `validated-scoring.json` in this folder.

## Position-Bias Mitigation

Pass 1 read the candidates in input order (file `scoring/pass-1.json`), pass 2 in reverse order (`scoring/pass-2.json`); both were independent scorer agents. A third independent agent re-evaluated every disagreeing criterion against both passes' evidence (`scoring/recon.json`); the final verdicts are in the validated block above.

Disagreeing criteria: variant-1 CORR-5 and RISK-2; variant-2 RISK-3; variant-3 COMP-4, COMP-5, CLR-1 and RISK-3.

Disagreements re-evaluated: 7

## Margin and tiebreaker

The two highest combined scores are variant-1 and variant-3, and they lie within the 5% band (margin about 1.2 points of 100), so the tiebreaker applies.

- Level 1, debate performance (diff points won, sole or shared, `debate-transcript.md`): variant-3 won 12, variant-1 won 8, variant-2 won 7. Variant-3 wins the tiebreak.
- Levels 2 and 3 were not needed.

**Tiebreaker applied**: Yes

### Selection Rationale

Variant 3 is the base. It has the highest qualitative score, the widest evidence (every task has its own evidence lines, the unmapped hunk is classified, nine findings with locations and consequences), and it won the most debate points. Variant 1 scores slightly higher overall only through the quantitative layer (it audited three tasks itself and has more section kinds); in the debate all three advocates named Variant 3 as the best base.

### Strengths to Preserve from Base
1. Findings F1 to F4 (pull request notes and technical reference accuracy), each with location and consequence.
2. The `checks_with_no_defect` list and the classification of the unmapped hunk DEV-1.
3. The hard-limit reading and the `[INFERRED]` tags.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2: finding F1 (the second-name escape test runs at one of four launch levels), regraded Medium; the T1 to T3 verdicts and the fail-first log counts; an explicit overall verdict.
2. From Variant 1: the T4 to T6 verdicts and acceptance evidence; T5 deviation class necessary with its two process departures; the hard-limit and time-limit reasoning; Notes F1 to F4.
3. From the debate: the label "not-audited" for tasks a card did not audit; F5 regraded Note; F9 withdrawn; the three MEDIUM invariant-probe warnings.
