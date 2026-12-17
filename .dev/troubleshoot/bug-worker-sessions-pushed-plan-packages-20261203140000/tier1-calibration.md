# Calibration Report (Tier 1 card, second run)

Persisted by the orchestrator from the confidence-calibrator agent's returned result (the agent had no Write tool). Notes are condensed; scores, trace and verdict are as returned. The first calibration (of the orchestrator-written draft card, 0.30) is in `tier1-calibration-orchestrator-draft.md`.

**Card under calibration**: tier1-hypothesis.md (written by the root-cause-analyst lens)
**Card tier**: 1
**Timestamp**: 2026-12-03T15:02:53Z

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | Every cited source line and each of nine cited transcript lines was read and matches. Two caveats: the card's "no text shows the worker weighing the FAIL" is contradicted at 881 L1570; the absence of a check in `sc-pr-submit-protocol` rests on the orchestrator's validator note. |
| Runtime check | 0.5 | `mixed` claim: static part inherits 1.0, runtime part (`runtime_behavior` with `log_evidence`) 0.5; no reproducer; `runs-in=unknown` caps at 0.5 (C3b). |
| Symptom coverage | 0.5 | Would be 1.0, but C3 caps it at 0.5 because E7 acts as a control arm with no `CONTROL-PROOF` line. |
| Reproducibility fit | 0.5 | Consistent across two workers, no reproducer attempted; skill versions at run time not recovered; SAME-ENV unknown. |
| Fix directness | 0.5 | One concept but six files; the card's own Risks says it blocks a legitimate "publish a FAIL plan" flow. |
| Domain coherence | 0.5 | One workflow gap, but the fix adds a second domain (a `route()` clamp); the card self-scored 1.0. |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.58 |
| gate_M1 (EG + 0.30) | 1.30, not binding |
| gate_M2 (RC + 0.30) | 0.80, not binding |
| gated_min | 0.58 |
| verdict_cap | none (M3a applies to `runtime_behavior` only) |
| calibrated | 0.58 |
| structural_flags | control_unproven, locus_unknown |

## Confidence

- Self-reported: 0.55
- Calibrated: 0.58 (delta +0.03)
- Sensitivity: if E7 is not treated as a control arm, Symptom coverage returns to 1.0 and calibrated is 0.67; same verdict.

## Escalation recommendation

ESCALATE, reason `low_confidence` (rule: confidence < 0.85). Domain coherence 0.5 also satisfies `multi_domain`; first match is recorded. Execution restriction: none.

## Structural assertions

C3 fired (`control_unproven`, Symptom coverage <= 0.5); C3b fired (`locus_unknown`, Runtime check <= 0.5, already 0.5). C1, C2, C4, C5, C6, C7 did not fire. C8 skipped (behaviour_definitions_path null).

## Notes

- Spot-checks that matched: `launch-prompt.md:46-53`; `WORKER-CONTRACT.md:23, 301`; `launch-level-pre-push.sh:17, 196-199` (the calibrator read only lines 10-21 and 190-204); `remediation.md:84, 91`; `remediate.py:73-74`; transcript lines 881 L1422, L1570, L1828 and 706 L2896, L5259, L5444, L6695, L7116.
- Card inaccuracy found: 881 L1570's PR body says "The package contract carries review_verdict FAIL, so /sc:implement refuses it until a person repairs them", and the 706 title says "review verdict FAIL" at L5444. Both workers knew the verdict and published knowingly; "no text weighs the FAIL" is contradicted. The calibrator notes that "gap in instruction" is better supported than the card admits and that the card does not discriminate mechanism from instruction. 0.58 is not raised for this.
- Not verified by the calibrator: 881 L2470 and L2530 (PR 1132), 706 L5361-5390 (push), `result-impl.md`, and the absence of any check in `sc-pr-submit-protocol/` (taken from the validator's 23-file zero-match).
- The card's line that the pre-push hook "cannot host it" is the analyst's own and the card says the orchestrator does not rely on it; nothing was scored from it.
