# Calibration Report: tier2-root-cause-analyst-hypothesis.md

Persisted by the orchestrator from the confidence-calibrator agent's returned result. Notes condensed; scores, trace and verdict as returned.

**Card tier**: 2   **Timestamp**: 2026-12-03T15:06:30Z

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | 881 L1454, 881 L1824, 706 L5316 and L5304, `launch-prompt.md:46-53`, `WORKER-CONTRACT.md:301`, `remediation.md:84, 91` all re-read and match the card's quotes. |
| Runtime check | 0.5 | `mixed`, `log_evidence` plus `source_static`; min of static (inherits 1.0) and runtime (0.5); no reproducer. |
| Symptom coverage | 0.5 | Explains 1129 and 1137; 1132 rests on the order wording in a digest (raw lines not read). |
| Reproducibility fit | 0.5 | Two workers behaved alike; no reproducer; skill versions unrecovered. |
| Fix directness | 0.5 | One-sentence rule but three edit sites; not mechanically testable; order template location unknown. |
| Domain coherence | 1.0 | One domain: a missing rule in the instruction layer. |

Stage-2: mean 0.67; M1 1.30; M2 0.80; gated_min 0.67; verdict_cap none (card is `mixed`, not `runtime_behavior`; a 0.70 cap would not bind). **Calibrated 0.67** (self-reported 0.70, delta -0.03). structural_flags: locus_unknown (C3b, no score change).

Escalation: ESCALATE, reason `low_confidence` (rule: confidence < 0.85). No `multi_domain`, `source_only_dynamic_claim` or `split_pending` signal fired. Execution restriction: none.

Structural assertions: C3b fired; C1, C2, C3, C4, C5, C6, C7 did not fire; C8 skipped (behaviour_definitions_path null).

Notes: verified by the calibrator: 881 L1454, L1824; 706 L5304, L5316; `launch-prompt.md` 36-65; `WORKER-CONTRACT.md` 299-302; `remediation.md` 80-93. Not read by it: 706 L6695 and L7116, 881 L1544, 706 L5361-5390, 706 L5357, the full `sc-pr-submit-protocol/SKILL.md`, `tier1-observation.md`. 706 L5304 has an empty `thinking` string but `thinking_tokens` 972; 881 L1454 has `thinking_tokens` 0, which supports that the workers' reasoning is not recorded. The card's 0.65 cap is its own, not a rubric rule.
