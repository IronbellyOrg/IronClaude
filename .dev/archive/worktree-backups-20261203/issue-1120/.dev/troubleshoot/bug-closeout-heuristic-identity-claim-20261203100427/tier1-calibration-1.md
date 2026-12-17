# Calibration Report (first pass, superseded by tier1-calibration.md after the parent added executed evidence E8)

**Card under calibration**: tier1-hypothesis.md as returned by the analyst (evidence class source_static)
**Card tier**: 1
**Timestamp**: 2026-12-03T10:08:14Z

## Per-dimension scores

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Evidence grounding | 1.0 | Every cited location read and matches: branch-landed.sh:171-173, 33-34, 164-166, 205-207; docs/designs/sc-closeout.md:282; same_sets names only (181-188, 199-202). |
| Runtime check | 0.5 | doc_contract x source_static = 0.5; no executed reproducer or test run; the card self-scored 1.0 and said "Runtime check performed?: no". |
| Symptom coverage | 1.0 | The cause explains the comment at line 173 and both never sentences; the two-parent half is kept exact. |
| Reproducibility fit | 0.5 | Deterministic text, no reproducer attempted. |
| Fix directness | 1.0 | Exact files and lines, wording specified, test constraints listed. |
| Domain coherence | 1.0 | One domain, comment and design wording. |

## Stage-2 trace

arithmetic_mean 0.83; gate_M1 1.30; gate_M2 (runtime_check + 0.30) 0.80 binds; gated_min 0.80; verdict_cap none (claim_class doc_contract); calibrated 0.80; structural_flags none (C1 to C5, C7 not fired; C6 and C8 skipped: tasklist_path and behaviour_definitions_path absent).

## Confidence

- Self-reported: 0.90 (not used). **Calibrated**: 0.80. Delta -0.10.

## Escalation recommendation

- **Verdict**: ESCALATE. **Reason**: low_confidence (rule 3, confidence < 0.85). Execution restriction: none.

## Notes

- The only open point was the Runtime check: "A scratch-repository run, which the card names as its falsification standard, would lift Runtime check to 1.0 and the calibrated score to about 0.92."
- E6 (a two-parent merge prints no line under `diff-tree -s --format`) was not executed by the analyst.
