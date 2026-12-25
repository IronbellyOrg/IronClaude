# Reviewer 1 card calibration (confidence-calibrator, served by claude-opus-5-6)

**Result: C = 0.83, ESCALATE.** I read only the card, so its citations are not checked against the plan, the spec or the code. I ignored its header lines, and it reports no confidence of its own.

| Dimension | Score | Reason |
|---|---|---|
| 1. Citation grounding | 0.86 | Every finding gives line numbers, and the byte counts I could recompute are right (16 x 5,000 + 19 = 80,019 and 16 x 3,000 + 19 = 48,019), but the test and hook lines behind F1 and F2 appear only in the prose, and F4 never names the document it cites lines from. |
| 2. Coverage completeness | 0.78 | It covers Tasks 1, 6 and 7 plus a "checked and sound" list, but it does not go through the plan task by task or requirement by requirement, and it says nothing was run. |
| 3. Deviation-classification clarity | 0.80 | Blocking and non-blocking findings are clearly separated, but the prose says "Medium" where the block says "MAJOR", F2's category is only "other", and F4 is labelled a contradiction although the card says the plan follows the spec. |
| 4. Risk surface coverage | 0.80 | It covers a check that cannot pass, a test that would miss a slow branch, task order, stale documentation and lost refusals, but the claims that both guards stay safe are brief, uncited in the block and hedged ("I could trace"). |
| 5. Recommendation actionability | 0.92 | Every finding has a concrete fix, such as 3,000 repeats or adding Task 5 as a dependency, though F4 leaves a choice between fixing and recording a follow-up. |

**Arithmetic:** (0.86 + 0.78 + 0.80 + 0.80 + 0.92) / 5 = 4.16 / 5 = 0.832, so **C = 0.83**.

**Recommendation: ESCALATE**, because 0.83 is below 0.85.

```yaml
calibration:
  per_finding:
    F1: 0.85
    F2: 0.86
    F3: 0.80
    F4: 0.74
```

**Main risk:** C is only 0.02 below the threshold. F1 and F2 rest on what the test file and the guard script actually say, so checking those lines could move the score either way.
