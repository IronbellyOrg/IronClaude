# Blind calibration of reviewer 2 card (confidence-calibrator, class opus; reviewer pinned haiku, so calibrator_diversity: full)

C = 0.70

| Dimension | Score |
|---|---|
| Citation grounding | 0.92 |
| Coverage completeness | 0.72 |
| Deviation-classification clarity | 0.60 |
| Risk surface coverage | 0.75 |
| Recommendation actionability | 0.50 |

```yaml
calibration:
  per_finding:
    F1: 0.88
    F2: 0.90
    F3: 0.45
    F4: 0.65
```

Notes (saved by the orchestrator from the calibrator's returned text):

- Every cited line re-Read; none fails on content. F1 holds (plan 196, 203; spec 349, 183; net.py:83-99 recreates a missing job with `create_args(workspace)` whose default is enabled). F2 holds (spec 347 versus plan 194, 201). F3's lines match (plan 73, 115, 123; spec 85). F4's counts hold. Small fault: F4 tags the coverage matrix with role `plan`.
- Missed by the card: the second unmapped row INF-031 (spec 177, contract test); the plan's "five commands" update only names G11 line 13 while spec 222 also names line 5; plan 187 limits the `--fresh-session` check to `net.py` and tests while spec 348 also names the contract text.
- Severity labels disagree between the card's table and findings block (F1 HIGH/CRITICAL, F2 MEDIUM/MAJOR, F3 HIGH/MAJOR, F4 MEDIUM/MAJOR); every table row is "Drift", including F4 which is about the matrix, not a plan departure. No fix section; no remedy for F3.
- F3 scored low (0.45): a real edge case, but the written record comes from a matched, identity-passing terminal and is the correct record anyway; the spec's no-write test names the terminal list, tab records and record file, not the state file; spec 350 itself requires the waiting times to be written in a separate step after the answer. Calling it a blocking HIGH contradiction overstates it.
- The reviewer's self-reported model "GPT-5.5" differs from the pin; it did not affect the scores. Not checked: the plan's other repo line references; no commands run.
