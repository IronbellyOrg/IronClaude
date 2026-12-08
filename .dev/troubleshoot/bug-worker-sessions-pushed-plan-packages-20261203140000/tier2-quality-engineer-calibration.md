# Calibration Report: tier2-quality-engineer-hypothesis.md

Persisted by the orchestrator from the confidence-calibrator agent's returned result. Notes condensed; scores, trace and verdict as returned.

**Card tier**: 2   **Timestamp**: 2026-12-03T15:06:30Z

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | Nine cited locations re-read and matched (706 `reflect-pre` contract lines 5 and 73; nested adversarial contract line 12; 881 `121217` lines 16 and 20-22; 706 `133402` lines 4-6; 706 to-do `121217` lines 20-21; 881 `133034`; `remediate.py` `_key_idx`, `_set_key`, `mark`, `place`). Not spot-checked: `test_workflow_remediation.py:31-42`, `route()`, `tier1-observation.md` L1422, the "only one FAIL hit" sweep. |
| Runtime check | 0.0 | `mixed` with `source_static`: the worker-behaviour part is `runtime_behavior` with `source_static` = 0.0; no test or command was run. C3b cap (<= 0.5) does not change a 0.0. |
| Symptom coverage | 0.5 | Explains the gap and the parser false-positive and false-negative shapes; does not explain why workers pushed in-session; admits workers may reach `git push` by paths that bypass the prompt and `/sc:pr-submit`; rests on second-hand transcript facts. |
| Reproducibility fit | 0.5 | Contract shapes are real, but the gate was never run against them. |
| Fix directness | 0.5 | Right place (new `remediate.py gate` plus a route tweak) but it also touches prompt text, the pre-PR check and the route table; the route ordering contradicts the issue text and needs a decision. |
| Domain coherence | 0.5 | Spans script parsing, the route table, launch-prompt wording and the pr-submit pre-check. |

Stage-2: mean 0.50; M1 1.30; M2 0.30 (binds); gated_min 0.30; verdict_cap none. **Calibrated 0.30** (self-reported 0.60, delta -0.30). structural_flags: locus_unknown (C3b, no further effect).

Escalation: ESCALATE, reason `low_confidence` (rule 3). `multi_domain` and `source_only_dynamic_claim` signals also hold; first match recorded. Execution restriction: none.

Structural assertions: C3b fired; C1, C2, C3, C4, C5, C6, C7 did not fire; C8 skipped.

Notes: the calibrator accepted `mixed` as declared and did not accept the card's own Runtime check (0.5), Symptom coverage (1.0) and Domain coherence (1.0). The card's route-ordering choice (keeping `regenerated_already` ahead of the clamp) contradicts the issue text; the calibrator treated that as a design question, not a scoring error. Not verified in this pass: `route()` ordering, the test counts at lines 31-42, `tier1-observation.md` L1422, the "only one FAIL package" claim for 706. A discrepancy for Tier 1: the 881 `133034` contract is under `archive/` in the card but under `to-do/` in the observation file (the orchestrator's earlier directory listing placed it in the issue-881 `to-do/`).
